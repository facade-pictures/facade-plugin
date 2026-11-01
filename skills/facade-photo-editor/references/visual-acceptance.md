# Visual acceptance checkpoint

This is a host-agent instruction, not a backend evaluator or human approval.
Run it after the first finished visual candidate, before finish/accept. Do not run
it after each slider, export-only request, archive or other service operation.

## Freeze the inputs

Before editing, record the exact project and numeric revision being worked on as
`before`, the verbatim user request and applicable constraints. Resolve `current`
once; before is the state before this request, not necessarily original/RAW.
Keep before fixed through both reviews. Record the first finished candidate's
numeric revision as `first_candidate`; never overwrite, reject or delete it during
this checkpoint. Corrections create a new revision based explicitly on that candidate.
Retain these IDs, request, review count and verdict in the handoff after compaction.
If the baseline cannot be recovered, stop as uncertain; do not substitute original.

Also retain relevant explicit owner feedback and its exact image/revision. An
owner-rejected result stays rejected even if another agent calls it natural.
Supply actual approved/rejected examples when available for this request, with
their recorded scope; do not turn one scene's preference into a universal preset.
Do not confuse a rendered RAW export with a camera JPEG, or a deliberately damaged
test fixture with normal input. Preserve and report actual source provenance.

## Use measurements for supported questions

For substantial tone/color changes, inspect the fixed before and choose a small
representative target plus a relevant protected area. Assign their roles from
the request/image, not from material stereotypes. An already satisfactory dark
background can be a protected anchor when lifting a face; a deliberately hazy,
matte or shadow-recovery request may instead intend to lift it. Do not impose
black preservation on every photograph.

When measurements can resolve an uncertainty, use `inspect(measurements=true)`
on these same regions. Record fixed boxes and mask_revision when applicable.
Use numerical expectations only for a constraint supported by the request,
an applicable reference or a justified diagnostic hypothesis; identify that basis.
Do not manufacture minimum brightness changes or absolute skin/chroma intervals
just to make a review pass. If no defensible bound exists, keep the measurements
descriptive. `lightnessMean`/`lightnessP10` can expose an unwanted lift or closure;
`chromaMean` can expose color loss, but neither establishes photographic quality.

Consider the primary COLOR intent as well as tone when both are requested. Chroma
magnitude cannot distinguish a yellow cast from an equally strong blue cast.
Use `oklabAMean`/`oklabBMean` from regional `OklabMean[1:3]` for signed direction;
`min_after`/`max_after` optionally specify an allowed resulting interval instead
of, or alongside, delta bounds. These are Oklab units, not CIELAB. Base bounds on
the viewed material, lighting and request; do not impose universal skin values
or neutralize every surface. For preserving warm light, include a representative
warm region so a tonal pass cannot hide a reversal toward cool light.

When the first correction leaves a cast, do not extrapolate slider distances as
linear. RGB WB is nonlinear, especially toward negative extremes, and strength
also multiplies it. Use existing variants for a meaningful uncertain color
choice, with moderate alternatives from the same base, then view/measure them.
Do this during candidate construction; it does not add reviews or reset the
finished-candidate review budget. A huge simultaneous control/strength jump is
not evidence-based compensation for an insufficient first attempt.

`inspect` accepts `baseline_revision` and `expectations`, each with `region`,
`metric`, `min_delta`/`max_delta` and/or `min_after`/`max_after`, and `reason`.
All supplied bounds must hold. Deltas are in the reported
metric's units, candidate OUTPUT minus fixed before OUTPUT. Include both revisions
in `revisions`; compare outputs, not each revision's separately developed source.
Example shape (the bounds are illustrative, not a preset):

```json
{"baseline_revision":4,"revisions":[4,5],"measurements":true,
 "regions":[{"id":"protected-wall","box":[100,100,300,300]}],
 "expectations":[{"region":"protected-wall","metric":"lightnessMean",
 "min_delta":-0.02,"max_delta":0.02,"reason":"Keep the already suitable wall brightness"}]}
```

The result `expectationCheck.candidates[].checks` reports before, after, delta,
declared bounds and `met`, `violated` or `unmeasured`. These checks are deterministic
and do not declare photographic quality. Carry the SAME expectations into both
reviews. A violated preservation/target requirement needs correction within the
existing review budget; unmeasured needs evidence and cannot pass. Do not silently
loosen bounds or move boxes to pass a candidate. If an original assumption was
wrong, explain the image/intent evidence and retain the original failed check;
unresolved intent or failed requirements mean no acceptance. On older runtimes
without expectations, compute and report the same deltas from inspect manually
and disclose the missing automatic check.

A wider whole-frame L p90-p10 is not proof of better contrast: global exposure can
increase that spread while lifting deep background tones into a veil. Review
absolute dark-tone placement, midtone separation and subject/background balance
on the ordinary full image as well as these anchored measurements. Native detail
checks for noise/halos do not test global tonal construction.

Use existing `facade_view` comparison images and matching `crops` for local work.
Show before and candidate with the same scale, delivery and rendering settings;
no independent brightness/color normalization. Geometry changes are not registered
automatically: use comparable views and mark an unresolvable comparison uncertain.
Open returned files if necessary. Paths, operation descriptions and successful tool
responses are not visual input. Reuse already visible exact-revision images.

## Reviewer input and instruction

Use an existing clean host context with image viewing/delegation if available;
otherwise explicitly perform **self-review**, never call it independent review.
No new harness, provider integration or backend model call is required. Give a
separate reviewer only this instruction, actual before/candidate images, the
verbatim request and constraints, relevant explicit owner feedback and actual
examples supplied for this request. Do not send the editor's rationale, recipe,
success claims or measurement pass flags before the visual comparison. On review 2,
also show the saved first_candidate with an unambiguous label. The reviewer must
actually view every required image; missing images or reviewer errors mean uncertain.

### Observe losses before giving a verdict

First compare the actual images and record brief paired observations, before
consulting measurements or deciding which is better. For each applicable aspect
mark improved, preserved, regressed or uncertain and identify visible evidence:

- Subject midtones and modeling: eyes, cheeks, mouth and neck retain readable
  form and separation; darkness is not automatically depth, and brightness is
  not automatically improvement.
- Color relationships: skin, lips, hair, clothing and illuminated surroundings
  retain meaningful differences. Removing a cast must not turn these into a
  uniformly gray/brown palette. Lower chroma or neutrality alone is not fidelity.
- Light character: preserve requested warm/cool illumination and separation of
  key light, fill and shadows. A dim frame with a small warm highlight is not
  sufficient evidence that the original evening illumination survived.
- Relevant texture, edges and protected content, at an appropriate viewing scale.

Assess these relative to the source and applicable owner examples, not fixed skin
colors or a universal amount of contrast/saturation. A requested monochrome,
muted palette or silhouette can justify those changes; an ordinary natural-color
correction does not implicitly authorize them. Do not invent a style rationale
after observing a regression. For natural-color work, newly muddy/gray skin,
collapsed warm color differences or closed subject midtones are regressions to
resolve, not qualities to praise as restrained, cinematic or moody.

Then compare the observations with the requested result. Improvement in one
aspect cannot cancel substantial regression in another. If the evidence says
the face is gray/muddy or has lost readable form, an accept verdict cannot ignore
that observation; correct it or explain an explicit user intent that requires it.
When no candidate is an improvement, prefer the preserved before and report the
gap. Do not force a winner or call a merely less-bad candidate a finished photo.
Measurements may subsequently test a specific observation, never replace it.

Judge the requested visible outcome, not a universal beautiful photograph.
For each substantial requirement distinguish met, too_weak, excessive,
wrong_direction or uncertain. A visible change is not necessarily sufficient:
respect slightly, noticeably and radically. Do not demand changes in areas that
already meet the request. Intentional grain, blur, darkness, crushed shadows or
unusual color are not defects by themselves. Check obvious unwanted consequences,
including important subject readability, faces, halos and local boundaries.
Every issue needs observable evidence identifying what and where. Invent no
mandatory improvement; accept a ready result. Measurements are supporting evidence,
not proof of artistic success. Do not use quality_score or Apple aesthetic scores.
Describe the visual problem and desired correction; the editor chooses tools and
parameters. Return at most TWO substantial issues across unmet and regressions:

```json
{"decision":"revise","preferred_revision":null,"observations":[{"aspect":"subject midtones","change":"preserved","evidence":"Face remains readable"},{"aspect":"color relationships","change":"regressed","evidence":"Warm cheek, lips and cream fabric now share a dull gray-brown cast"}],"unmet":[],"regressions":[{"issue":"Lost natural color differentiation","evidence":"Cheek, lips and fabric look muddy compared with before"}],"next_change":"Restore those color differences while retaining the intended tone change"}
```

`decision` is accept, revise or uncertain. `unmet[].status` is too_weak, excessive,
wrong_direction or uncertain; met requirements need no entry. Regressions contain
an issue and observable evidence. For accept use empty lists and null next_change.
For uncertain describe the missing evidence, not invented visual defects. No
confidence numbers or long critique. On EVERY review return `preferred_revision`:
one of the supplied numeric revision IDs, including the fixed before, or null if
none can be selected. Accept requires a reviewed, explicitly selected revision;
missing/null/out-of-set selection is uncertain. Accept means the selected image
meets the request, not that the newest edit improved it. When before already meets
the request and no candidate offers a visible benefit, prefer before. On review 2
the first and corrected candidates also remain eligible; newer is not automatically better.
An accept with unresolved issues or an invalid/missing verdict is uncertain.
An accept that contradicts its own paired observations is also invalid. Several
agreeing model reviewers are not independent evidence of photographic correctness;
explicit owner rejection takes precedence over model votes and numerical passes.

## Bounded transitions

Follow this table; review count is per user request, never reset after a correction.

| Review | Verdict | Action |
| --- | --- | --- |
| 1 | accept | Stop editing; deliver preferred_revision using the selection rules below; finish only a pending candidate. |
| 1 | revise | Make ONE targeted correction, save a new candidate, then review 2. |
| 1 | uncertain/error/missing images | Preserve candidates; stop automatic edits; disclose uncertainty; no acceptance. |
| 2 | accept | Stop editing; deliver preferred_revision using the selection rules below; finish only a pending candidate. |
| 2 | revise | Preserve both; stop; report the remaining gap; no acceptance. |
| 2 | uncertain/error/missing images | Preserve both; stop; disclose uncertainty; no acceptance. |

For too_weak make a clearly visible change in the identified aspect, not a symbolic
step or indiscriminate strengthening of the entire treatment. At most ONE corrective
iteration and TWO reviews. Never restart this budget under a new candidate name.
Review 2 compares before, first_candidate and corrected candidate: retain the first
if correction is worse. It may be accepted only if review now finds it meets the
request; otherwise leave it saved without declaring success. uncertain/error is
never accept. Existing saved revisions preserve incomplete work without finish.

### Deliver the selected revision

Resolve the selected revision's status from current state; do not silently replace
it with first_candidate, the latest candidate or original. This also applies when
the selected revision is the fixed before:

- Pending candidate: `finish(revision=preferred_revision)` accepts and exports it.
- Already accepted: export that exact revision; do not call finish or create a
  no-op candidate to manufacture a change. Record the review in the handoff and,
  if persistence is needed, an existing brief audit comment.
- Historical, neither pending nor accepted: `decide(action="restore",
  revision=preferred_revision)` preserves history and returns a new accepted copy;
  export that returned revision. Do not call finish on a non-candidate.

Keep all evaluated alternatives. If before wins, say that no beneficial edit was
established and deliver the preserved rendering; do not describe it as an improvement.

Persist a concise verdict and IDs in the existing finish/decide comment when
accepting. When stopping without acceptance, keep the report and saved IDs in the
chat/handoff and, when persisting, an existing brief audit comment as described below; do not call reject merely to record a report. Tell the user any
remaining gap or uncertainty and which saved result is preferred. Agent acceptance
is not user approval. Existing exact-revision artifact inspection still applies;
combine it with this checkpoint rather than launching another improvement loop.

## Concrete collection through existing tools

1. `facade_state(project)` resolves acceptedRevision/version; freeze the numeric
   revision actually being edited (use the explicit candidate ID for a follow-up
   on a candidate). Keep the verbatim request in brief.goal and the handoff.
2. `facade_view(project, revisions=[before, candidate], long_edge=1536)` returns
   actual image blocks in MCP. Consume those images, not just the JSON labels.
   For review 2 use `[before, first_candidate, corrected]`. For CLI, invoke
   `facade-editor call view --images NEW_DIRECTORY` with the same request JSON,
   then OPEN every returned previewPath using the host image viewer. A path-only
   context must stop as uncertain. `layout="comparison"` is useful for adjacent
   comparison but bounds the entire sheet; separate frames retain more detail.
3. `facade_inspect(project, revisions=[before, candidate], measurements=true,
   regions=[{"id":"frame","box":[0,0,WIDTH,HEIGHT]}])` measures the same whole
   source frame. For tone/color work include useful target/protected regions;
   include expectations only when justified above. Keep boxes/mask_revision fixed. WIDTH/HEIGHT are
   oriented-source dimensions, not preview dimensions.
   Read `images[].regions[].measurement.output.summary` for each revision:
   lightnessMean (Oklab L), tonalContrastP90P10 (L distribution spread), chromaMean
   (mean OKLCh C), nearBlackPct/nearWhitePct (all display RGB channels <=.01 or
   >=.99). Report before, candidate and their differences; no pass/fail threshold.
   These use shared bounded weighted samples; approximateColorStats reports
   sampling. `limits` separately retains native pre-display channel endpoints.
   Older runtimes without summary supply OklabMean[0], L[2]-L[0], C percentiles
   and limits; label these accurately, never invent missing near-range statistics.
4. Inspect ignores output geometry and delivery. Use `view` for their actual
   appearance and disclose that statistics are pre-geometry/pre-delivery; they
   cannot establish a crop or output-size requirement. Missing/empty measurements
   are not zero change. Never replace visual input with inspect's tiny thumbnails.
5. Record the concise JSON verdict, fixed before/first/corrected IDs and request
   in the existing decision comment on acceptance. For a stop without acceptance,
   `facade_brief` can save the unchanged brief plus a review comment in existing
   history (use its current expected_version); it does not accept/reject candidates.
   No separate review database or evaluator is involved.
