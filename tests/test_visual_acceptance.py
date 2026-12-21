"""Instruction-contract regressions, not model behavior or photographic quality tests."""
import json
import tempfile
from pathlib import Path
import unittest

from facade_plugin import asset_root, generate_plugins


class VisualAcceptanceTests(unittest.TestCase):
    def test_material_and_stage_judgments_are_part_of_the_review(self):
        skill = asset_root() / 'skills/facade-photo-editor'
        guide = (skill / 'references/treatment-comparison.md').read_text()
        self.assertLess(guide.index('return criterion'), guide.index('Read separately'))
        self.assertLess(guide.index('feel to the'), guide.index('Compare in both directions'))
        self.assertLess(guide.index('foundation finding'), guide.index('check measurements'))
        entry = (skill / 'SKILL.md').read_text()
        self.assertIn('references/visual-acceptance.md#physical-appearance', entry)
        contract = (skill / 'references/visual-acceptance.md').read_text()
        for field in ('visual_review.material', 'appearance', 'evidence', 'origin', 'impact',
                      'foundation', 'residual', 'alternativeEvidenceId', 'stageReview', 'visualMaterial'):
            self.assertIn(f'`{field}`', contract)
        example = next(line for line in contract.splitlines() if line.startswith('{"raw_review"'))
        self.assertTrue({'foundation', 'residual', 'impact'} <= json.loads(example)['raw_review'].keys())

    def test_brief_and_craft_can_fail_independently_on_the_same_revision(self):
        skill = asset_root() / 'skills/facade-photo-editor'
        entry = (skill / 'SKILL.md').read_text()
        guide = (skill / 'references/photographic-finish.md').read_text()
        acceptance = (skill / 'references/visual-acceptance.md').read_text()
        self.assertIn('(references/photographic-finish.md#choose-a-direction)', entry)
        self.assertIn('## Choose a direction', guide)
        self.assertIn('(references/visual-acceptance.md#brief-and-craft)', entry)
        section = acceptance.split('### Brief and craft')[1].split('### First approval checklist')[0]
        rows = [[field.strip() for field in line.split('|')[1:-1]]
                for line in section.splitlines() if line.startswith('| ')]
        outcomes = {(brief, craft): decision.split()[0] for _, brief, craft, decision in rows[1:]}
        self.assertEqual(outcomes, {('met', 'revise'): 'revise',
                                    ('wrong_direction', 'ready'): 'revise',
                                    ('met', 'ready'): 'accept',
                                    ('met', 'uncertain'): 'uncertain'})
        record = json.loads(section.split('```json')[1].split('```')[0])
        self.assertIsInstance(record['revision'], int)
        for field in ('brief', 'craft'):
            self.assertTrue(record[field]['evidence'].strip())
        self.assertEqual(record['decision'], outcomes[record['brief']['status'], record['craft']['status']])
        self.assertIn('unrelated source limitations', section)
        self.assertIn('inside the comment', acceptance)

    def test_context_and_approval_contract(self):
        refs = asset_root() / 'skills/facade-photo-editor/references'
        guide = (refs / 'visual-diagnosis.md').read_text()
        checklist = (refs / 'visual-acceptance.md').read_text().split('### First approval checklist')[1]
        for field in ('visual_review', 'beforeId', 'evidenceId', 'probes', 'risk', 'alternative',
                      'evidence', 'finding', 'monochrome', 'retouch', 'unresolved'):
            self.assertIn(f'`{field}`', checklist)
        for verdict in ('clean', 'intentional', 'outside_scope', 'defect', 'uncertain'):
            self.assertIn(f'`{verdict}`', guide)
        for term in ('Black and white', 'cast and contact shadows', 'emptyInFrame', 'halfPeakBoxNormalized'):
            self.assertIn(term, guide)

    def test_creative_comparison_preserves_separate_readings_and_fixed_scope(self):
        refs = asset_root() / 'skills/facade-photo-editor/references'
        guide = (refs / 'treatment-comparison.md').read_text()
        self.assertLess(guide.index('Read separately'), guide.index('Compare in both directions'))
        self.assertLess(guide.index('## Return to the source'), guide.index('Separate preference and readiness'))
        self.assertIn('fixed task-start before', guide)
        contract = (refs / 'visual-acceptance.md').read_text().split('### Treatment comparison at approval')[1]
        for field in ('visual_review.comparison', 'revision', 'evidenceId', 'selectedRead', 'otherRead',
                      'otherReadiness', 'shared', 'sharedImpact', 'difference', 'tradeoff',
                      'preference', 'impact', 'constraint', 'control'):
            self.assertIn(f'`{field}`', contract)
        self.assertIn('kind="pair"', contract)
        self.assertIn('kind="fixed"', contract)

    def test_blind_review_requires_a_source_prediction_and_shared_check_before_ranking(self):
        skill = asset_root() / 'skills/facade-photo-editor'
        refs = skill / 'references'
        blind = (refs / 'treatment-comparison.md').read_text().split('## Blind reading')[1]
        stages = ['Predict from before', 'Read separately', 'Compare in both directions',
                  'Test for shared failures', 'Separate preference and readiness']
        self.assertEqual(stages, sorted(stages, key=blind.index))
        for rule in ('away from the accent', 'including in B&W', 'color strength',
                     'provisional brief and craft verdict', 'difference disappears',
                     'each finished frame directly', 'shared weak foundation',
                     'both treatments needing work'):
            self.assertIn(rule, ' '.join(blind.split()))
        entry = (skill / 'SKILL.md').read_text()
        self.assertIn('(references/visual-acceptance.md#light-and-color-relationships)', entry)
        contract = (refs / 'visual-acceptance.md').read_text()
        section = contract.split('### Light and color relationships')[1].split('### Physical appearance')[0]
        for field in ('visualRelationships', 'visual_review.relationships', 'prediction', 'outside',
                      'modeling', 'density', 'strength', 'impact', 'harmful', 'uncertain'):
            self.assertIn(f'`{field}`', section)

    def test_checkpoint_reaches_every_host_with_bounded_transitions(self):
        root = asset_root()
        relative = Path('skills/facade-photo-editor/references/visual-acceptance.md')
        raw = relative.with_name('raw-development.md')
        diagnosis = relative.with_name('visual-diagnosis.md')
        comparison = relative.with_name('treatment-comparison.md')
        canonical = (root / relative).read_text()
        rows = [line.split('|')[1:-1] for line in canonical.splitlines()
                if line.startswith('| 1 |') or line.startswith('| 2 |')]
        transitions = {(r[0].strip(), r[1].strip()): r[2].strip() for r in rows}
        self.assertEqual(len(transitions), 6)
        self.assertIn('ONE targeted correction', transitions['1', 'revise'])
        self.assertIn('no acceptance', transitions['2', 'revise'])
        for count in ('1', '2'):
            self.assertIn('finish', transitions[count, 'accept'])
            self.assertIn('no acceptance', transitions[count, 'uncertain/error/missing images'])
        with tempfile.TemporaryDirectory() as directory:
            directory = Path(directory)
            executable = directory / 'runtime'
            executable.write_text('#!/bin/sh\nexit 0\n')
            executable.chmod(0o755)
            generate_plugins(executable, directory / 'packages', version='test')
            for host in ('codex', 'cursor', 'claude'):
                package = directory / 'packages' / host
                self.assertEqual((package / relative).read_text(), canonical)
                self.assertEqual((package / raw).read_bytes(), (root / raw).read_bytes())
                self.assertEqual((package / diagnosis).read_bytes(), (root / diagnosis).read_bytes())
                self.assertEqual((package / comparison).read_bytes(), (root / comparison).read_bytes())
                skill = (package / 'skills/facade-photo-editor/SKILL.md').read_text()
                self.assertIn('(references/visual-diagnosis.md)', skill)
                self.assertIn('(references/treatment-comparison.md#blind-reading)', skill)
                self.assertIn('Only after an accept verdict', skill)
                self.assertIn('(references/visual-acceptance.md)', skill)
                self.assertIn('facade_raw_review', skill)
                self.assertNotIn('After two unhelpful revisions', skill)

    def test_fixed_baseline_preservation_and_fail_closed_instructions(self):
        text = (asset_root() / 'skills/facade-photo-editor/references/visual-acceptance.md').read_text()
        for rule in ('Keep before fixed through both reviews',
                     'never overwrite, reject or delete it',
                     'also show the saved first_candidate',
                     'newer is not automatically better',
                     'missing images or reviewer errors mean uncertain',
                     'at most TWO substantial issues',
                     'At most ONE corrective',
                     'An accept with unresolved issues or an invalid/missing verdict is uncertain'):
            self.assertIn(rule, text)

    def test_detailed_edge_is_a_region_before_the_first_mask(self):
        root = asset_root()
        text = (root / 'skills/facade-photo-editor/references/local-edits.md').read_text()
        self.assertIn('connected component on the known side', text)
        self.assertIn('Use a color range, polygon or per-column edge only when that shape is the region you intend.', text)
        skill = (root / 'skills/facade-photo-editor/SKILL.md').read_text()
        self.assertIn('follow the region-mask rule there before the first mask', skill)
        self.assertIn("Do not place a rendered file beside the source.", skill)
        self.assertIn("facade.exports/", skill)
        self.assertNotIn("`~/Pictures/Facade/projects` and `~/Pictures/Facade/exports`", skill)

    def test_review_observations_cannot_be_overruled_by_neutrality_or_model_votes(self):
        text = (asset_root() / 'skills/facade-photo-editor/references/visual-acceptance.md').read_text()
        for rule in ('Observe losses before giving a verdict',
                     'Lower chroma or neutrality alone is not fidelity',
                     'Do not invent a style rationale',
                     'An accept that contradicts its own paired observations is also invalid',
                     'explicit owner rejection takes precedence',
                     'Do not manufacture minimum brightness changes'):
            self.assertIn(rule, text)

    def test_local_review_requires_unaided_read_then_control_and_every_overlay(self):
        root = asset_root() / 'skills/facade-photo-editor'
        skill = (root / 'SKILL.md').read_text()
        text = (root / 'references/visual-acceptance.md').read_text()
        self.assertIn('facade_local_review', skill)
        self.assertLess(text.index('First read without overlays'), text.index('Compare the effect and check coverage'))
        for requirement in ('Can you trace a brush stroke', 'A parent may already contain the defect',
                            'every applied mask overlay', 'including inherited masks', 'follow every',
                            'Judge readiness independently', 'Never choose a rejected before',
                            'Missing views', 'brushVisible', 'maskNotes', 'evidenceIds',
                            'the ordinary photograph', 'older tools', 'Trace a continuous surface',
                            'before the verdict', 'Even a faint unintended trace',
                            'Keep the finding and block acceptance'):
            self.assertIn(requirement.lower(), ' '.join(text.split()).lower())

    def test_raw_start_distinguishes_camera_development_and_result(self):
        root = asset_root() / 'skills/facade-photo-editor'
        skill = (root / 'SKILL.md').read_text()
        start, review = skill.split('## Visual acceptance before finishing')
        self.assertIn('facade_raw_review', start)
        self.assertLess(review.index('first read'), review.index('facade_raw_review'))
        self.assertIn('facade_local_review', review)
        raw = (root / 'references/raw-development.md').read_text()
        start = ' '.join(raw.split('## Develop, inspect')[0].split())
        for rule in ('only for projects whose source is RAW', 'Before creative work',
                     'facade_raw_review(project=..., revision=N)', 'Camera preview, when available',
                     'Selected RAW development alone', 'Current result', 'neutral fallback',
                     'patch.develop.rendering="camera"', 'separate candidate',
                     'baselineVersion', 'refinement', 'two ungraded versions',
                     'never reset old work automatically', 'older runtimes',
                     'Never label `original` as a camera JPEG'):
            self.assertIn(rule, start)

    def test_raw_approval_checks_tone_color_and_intent_before_selection(self):
        root = asset_root() / 'skills/facade-photo-editor'
        text = (root / 'references/visual-acceptance.md').read_text()
        prior, rest = text.split('### Check RAW light and color')
        section, after = rest.split('### Compare the effect and check coverage')
        self.assertIn('First read without overlays', prior)
        self.assertIn('Observe losses before giving a verdict', after)
        for rule in ('Only for RAW projects', 'facade_raw_review(project=..., revision=N, delivery=...)',
                     'call raw_review --request REVIEW.json --images NEW_DIRECTORY',
                     'diagnostic only', 'flattened HDR look', 'before the verdict',
                     'measurements.medianDeltaLabByHue', 'measurements.hueComparison', 'minority color', 'nearby neutral',
                     'Neither permits acceptance', 'global edits', 'approval via restore',
                     'both `raw_review` and `local_review`', 'no usable camera preview',
                     'stop as uncertain', 'Omit the unsupported field'):
            self.assertIn(rule, ' '.join(section.split()))
        example = json.loads(section.split('```json')[1].split('```')[0])
        notes = example['raw_review']
        self.assertIn('`stageImpacts`', section)
        self.assertEqual(set(notes), {'evidenceId', 'foundation', 'residual', 'impact',
                                      'tone', 'toneImpact', 'color', 'colorImpact', 'intent', 'unresolved'})
        self.assertEqual(notes['toneImpact'], 'recovered')
        self.assertEqual(notes['colorImpact'], 'preserved')
        self.assertIs(notes['unresolved'], False)
        self.assertEqual(notes['evidenceId'], 'COPY_RETURNED_ID')
        for field in ('tone', 'color', 'intent', 'foundation', 'residual', 'impact'):
            self.assertTrue(notes[field].strip())

    def test_accept_delivers_explicit_selection_including_before(self):
        root = asset_root() / 'skills/facade-photo-editor'
        text = (root / 'references/visual-acceptance.md').read_text()
        rows = [line.split('|')[1:-1] for line in text.splitlines()
                if line.startswith('| 1 | accept |') or line.startswith('| 2 | accept |')]
        self.assertEqual(len(rows), 2)
        for row in rows:
            self.assertIn('deliver preferred_revision', row[2])
            self.assertIn('finish only a pending candidate', row[2])
        for rule in ('On EVERY review return `preferred_revision`',
                     'missing/null/out-of-set selection is uncertain',
                     'no candidate offers a visible benefit, prefer before',
                     'Already accepted: export that exact revision',
                     'Do not call finish on a non-candidate',
                     'Keep all evaluated alternatives'):
            self.assertIn(rule, text)
        self.assertIn('Do not finish the newest candidate when the reviewer selected before',
                      (root / 'SKILL.md').read_text())
