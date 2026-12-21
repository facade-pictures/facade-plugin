# Visual acceptance checkpoint

This is a host-agent instruction, not a backend evaluator or human approval.
Run it after the first finished visual candidate, before finish/accept. Do not run
it after each slider, export-only request, archive or other service operation.
For creative work prepare an [alternative treatment](treatment-comparison.md)
before the first review. Keep it alongside the task-start before and the candidate.

## Freeze the inputs

Before editing, record the exact project and numeric revision being worked on as
`before`, the verbatim user request and applicable constraints. Resolve `current`
once; before is the state before this request, not necessarily original/RAW.
Keep before fixed through both reviews. Record the first finished candidate's
numeric revision as `first_candidate`; never overwrite, reject or delete it during
this checkpoint. Corrections create a new revision based explicitly on that candidate.
Retain these IDs, request, review count and verdict in the handoff after compaction.
If the baseline cannot be recovered, stop as uncertain; do not substitute original.

Before viewing any treatment, use the unmarked starting frame to predict
how light and color should relate across the picture. Name the accent,
a transition and a quieter place beyond it. What should change and what
should resist the change, given the surfaces, direction of light and brief?
In a simple or abstract frame use the available gradients or intervals.
Retain this short prediction for both reviews. Revisit the same places
by content if framing changes.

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
Give a separate reviewer the [blind reading](treatment-comparison.md#blind-reading)
through the end of that guide, the verbatim request, constraints and relevant
owner decisions. Show the fixed before first for their own prediction. Then
show the treatments one at a time with neutral labels. On review 2,
also show the saved first_candidate. Keep the revision mapping, recipe,
editor's prediction, rationale and diagnostics out of the first reads.
Check each frame against before and test for shared losses before ranking.
Resolve labels to numeric revisions in the final record. The reviewer must
actually view every required image; missing images or reviewer errors mean uncertain.

### First read without overlays

Give the reviewer the ordinary image before any mask names, overlays, difference
maps, recipe, edit rationale or diagnostic results. At thumbnail size (roughly
320–400 px long edge, via `view` or the displayed image at that size), name
what draws the eye first and where it goes next. Look at normal size too.
Ask **"Can you trace a brush stroke or guess a mask shape from this photograph?"**
Record a location and visual cue, or explicitly record none. Keep that observation
before revealing any coverage. Look for an oval glow around a figure, a dark
swath ignoring depth, a stripe across a continuous surface, or a subject that
seems pasted into differently lit surroundings. A source shadow, stage beam or
deliberate graphic treatment may have a real edge. Check the original.

### Judge the photograph as a whole

Judge readiness independently of which version wins. Ask whether this frame
can stand on its own at the intended viewing size, and give concrete evidence.
Look at the candidate by itself, without a comparison divider or explanation.
What visual choice makes the picture work? What, if anything, would you send
back for another pass, where, and why would a viewer notice it?

- Does the crop serve the gesture, moment or intended subject? Look at the
  margins and any bright or saturated distraction pulling attention away.
- Trace a light source through highlights, reflections, occlusion and shadow
  across adjacent surfaces. Check both sides of the subject. Can the light and
  color changes be explained by that scene or the requested stylization?
- Do the materials still look different where they should? Check the important
  texture at native scale and its effect on the whole. Look for a common cast,
  excessive smoothing, sharpened outlines and tonal steps.
- Name the strongest remaining objection and its location if one is visible.
  Separate a genuine defect from a taste preference. A more polished image
  can still miss the brief. If every choice falls short, say so. Do not rank
  by processing strength, technical cleanliness or a generic aesthetic score.

Use owner judgments tied to the same image, intent and stage. A preference
between two rejected versions is not approval. Never choose a rejected before
as a fallback. Preserve it as evidence. Never convert an incidental property
of a successful photograph into a rule for another scene.

Apply the [scene and defect checks](visual-diagnosis.md) within this review.
Record the initial read before showing the reviewer diagnostic hints. Select
tests from the actual image, request and risks. An objection with competing
explanations needs a distinguishing observation before the verdict.

### Check RAW light and color

Only for RAW projects, after the unaided reading and before overlays or a
verdict, run `facade_raw_review(project=..., revision=N, delivery=...)` on the
exact finished candidate. Use the same delivery as `finish`, omitting it for
native output or `decide`. On CLI use
`facade-editor call raw_review --request REVIEW.json --images NEW_DIRECTORY`.
Open every image. Reuse an existing review only for that revision and delivery.
A correction needs its own review. Never reuse the starting revision's
`evidenceId` for another revision.

Show the reviewer the labeled stages before discussing statistics or the
recipe. Compare the camera preview when available, the selected development
alone and the result at matching scale. Keep comparing with the fixed `before`.
The camera and development views are diagnostic only and cannot win selection.

Judge each distinct development first. If they differ, inspect the other
treatment's `raw_review` too at matching delivery. Compare each finished
treatment directly to the available camera rendering, even if both use
the same foundation. Match actual features on two separated surfaces,
one away from the main accent when possible. If the edges shift, compare
by content and limit claims about small details. A shared loss can survive
both treatments. Judge these effects independently.

- **Tone.** Trace a surface from light into shade. Do highlights describe
  its shape? Do the midtones separate? Where is the deepest meaningful dark?
  Look for lifted shadows and subdued highlights that flatten the scene even
  when fine detail is sharp.
- **Color.** Compare hues on specific materials in the scene. Do they remain
  distinct? Did brightness weaken their apparent color density? Compare one
  strongly colored material with a nearby neutral, then a different hue in
  the same light. Check skin and reflected light separately when present.
- **Intent.** Identify where a change first appears and whether the brief
  calls for it. Exposure recovery can improve on the camera. Soft light, fog
  or a requested matte grade can justify low contrast. Never force a match.
  Mention any baseline fallback or missing camera preview in `intent`.

After visual inspection read `measurements.relativeToAnchor`. Compare each
stage with the same anchor. If dark areas are lifted and both the midtone
spread and local contrast have contracted, revisit the shaded side of the
subject and a continuous background. Name the residual difference in
`tone` and explain it against the brief. Partial recovery from a poor
development does not establish that the loss is resolved. Soft evening
light can still have deep contact shadows. Check signed hue-group changes
in `measurements.medianDeltaLabByHue` against actual materials. Use
`measurements.hueComparison` when available to distinguish a hue change from
lost chroma. Missing angles can mean that the color became too gray to measure.
A small average error can hide a strong shift in a minority color. Use the
actual anchor label if the camera is absent.

Record whether any unwanted veil, flattened HDR look or color shift remains
**before the verdict**, even if it started in development. A visible problem
means revise. Unresolved uncertainty means uncertain. Neither permits acceptance.
The reviewer may prefer this candidate and still find it unready.

Send `raw_review` on `finish` or `decide` for the first approval of every RAW
candidate, including global edits and first approval via restore. For masked
adjustments supply both `raw_review` and `local_review`. Use the returned ID
and actual observations. Set `unresolved` to false only after resolving concerns.

On 0.8.9 and later (`stageReview` in the response), include `foundation`
for the pre-grade assessment, `residual` for direct comparison of the same
places in the final image against the anchor, and `impact`. Use `preserved`
for intact form and color, `recovered` for a resolved loss, `intentional`
for a departure supported by the brief, `harmful` for an unwanted residual
or `uncertain` for a consequential doubt. The last two block approval even
when the picture wins on style. For different developments in a pair, copy
the other RAW report's `evidenceId` into `alternativeEvidenceId`. This is
separate from its ordinary full-frame ID. Omit for fixed work.

On 0.8.10 and later (`stageImpacts`), use those same outcomes separately for
`toneImpact` and `colorImpact`. Put the direct evidence in `tone` and `color`.
Judge each residual in the selected result even if the other treatment has
it too. Either `harmful` or `uncertain` blocks approval regardless of overall
`impact`. For an intended conversion to B&W, check the original colors as
they map to values. On older runtimes keep the findings in supported fields
and omit unsupported keys.

```json
{"raw_review":{"evidenceId":"COPY_RETURNED_ID","foundation":"The sill regains highlight texture but the door panels lose depth.","residual":"The sill retains texture and panel relief returns at viewing size.","impact":"recovered","tone":"As in the camera view, the recess stays dark and the sill turns into shade.","toneImpact":"recovered","color":"The lifted plaster keeps its warm color against cool stone as in the camera preview.","colorImpact":"preserved","intent":"Development recovers a highlight lost in the camera preview. The final edit opens the doorway as requested.","unresolved":false}}
```

If the tool reports no usable camera preview, note the reason and base the
review on the available stages, fixed before and brief. Use the real returned
ID. If the missing comparison matters to the verdict, stop as uncertain. On
older runtimes without this tool, follow the [RAW fallback](raw-development.md#check-the-starting-light-and-color)
and record the limitation and findings in the decision comment. Omit the
unsupported field. Never invent camera evidence or treat a failed call as a pass.

### Compare the effect and check coverage

Within the same review, after recording the unaided reading, inspect
`facade_local_review(project=..., revision=N, delivery=...)` for every candidate
under consideration with active masked adjustments. Start at offset 0. Use
the exact numeric revision, including inherited masks, and the same optional
delivery as export. Omit delivery for native output. Follow every `next` and
merge `evidenceIds` by mask ID. On CLI supply `--images NEW_DIRECTORY` for each
page and open the actual files. Compare `coveredMaskIds` across all pages against
`activeMaskIds`. Never replace viewing an image with its identifier.

1. Inspect the thumbnail and large comparison. The control keeps the same RAW
   development, global operations, geometry, retouch and delivery, with masked
   adjustments off. A parent may already contain the defect. The control is
   diagnostic and has no selectable revision. What did local work contribute,
   what did it cost, and does it improve the simpler frame?
2. Inspect the signed difference and every applied mask overlay. Check the
   actual photograph again at the suspected locations, including spill onto
   neighboring surfaces, missed pockets and the entire feather. Open matched
   native crops for sensitive edges or details too small to see. A visible
   outline on an overlay alone is expected. Evidence of a defect must be
   visible in the ordinary photograph. Named defects from the owner must be
   resolved at the same scale. In a separate review, show these images only
   after the reviewer has recorded the first read.
3. Trace a continuous surface beyond the subject on both sides. Does any
   change in tone or hue follow the subject across that surface without a
   lighting explanation? Recheck suspect locations on the ordinary photograph
   and the matching control. Report `brushVisible` **before the verdict**.
   Even a faint unintended trace visible only after comparison counts as
   true. If true, revise. Unresolved uncertainty means uncertain. A reviewer
   who identifies a visible unintended trace and calls the image ready has
   given a contradictory verdict. Keep the finding and block acceptance.
4. For the selected masked candidate send the following `local_review` field
   on `finish` or `decide` acceptance. Replace all example text and IDs with
   actual observations and returned IDs. Include one note per active mask.

```json
{"local_review":{"thumbnail":"The hand attracts attention first, then the window.","comparison":"The reflection is clearer. The wall retains continuous shading.","brushVisible":false,"maskNotes":{"light":"No oval or tint spill along the sleeve against the wall."},"evidenceIds":{"light":"COPY_RETURNED_ID"}}}
```

A visible unintended brush shape means revise within the existing limit.
Missing views, unresolved uncertainty or an incomplete set of overlays means
uncertain. Never submit invented notes to unblock a call. A review identifier
binds evidence to the candidate and output settings. It cannot certify vision.
When a selected candidate has no active adjustment masks, omit this field and
retain the ordinary small and full-frame review. For older tools lacking
`local_review`, inspect every active `view(mask_id=...)` overlay and an actual
matching saved or separately rendered control with just those adjustments
disabled. Keep a control pending and outside the selection set. Put findings
in the existing decision comment and omit the unsupported request field.

### Observe losses before giving a verdict

Compare the actual images and record brief paired observations, before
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
When no candidate is an improvement, prefer the preserved before only if it
meets the brief and remains eligible. Otherwise report the gap. Do not force a winner or call a merely less-bad candidate a finished photo.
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
Describe the visual problem and desired correction. The editor chooses the
tools and parameters. Lead with at most TWO substantial issues in the summary.
Keep every material finding in the review. An unresolved risk still blocks
acceptance even when it did not make the short summary.

### Brief and craft

Report both findings on the **same numeric revision** in the existing review.
Each needs a concrete visual observation. A preference between versions,
passing measurements or absence of seams cannot answer either question alone.

1. **Brief.** Did the requested change read at the requested strength, with
   explicit constraints preserved? Record `met`, `too_weak`, `excessive`,
   `wrong_direction` or `uncertain`. Keep individual misses in `unmet`.
2. **Craft.** Would you deliver the work for this use on its own? Record
   `ready`, `revise` or `uncertain`. Name the relationship that makes it
   work or the strongest visible reason to send it back. Check hierarchy,
   light across adjacent surfaces and material separation at viewing size,
   then verify the relevant texture and transitions in detail. A matter of
   personal taste between convincing choices can be offered as a refinement.

For an overall finish, include a distracting problem left from the source
when it defeats the intended picture. Describe it in craft even if there is
no new regression. For a narrow repair, assess the repair and its consequences
throughout the frame. Leave unrelated source limitations alone. A bright sign
pulling the eye off a portrait can spoil a commissioned portrait finish.
That same unchanged sign is outside a request to remove dust from a jacket.
Check the restored weave, grain and seam in the latter case.

| What the reviewer actually sees | Brief | Craft | Decision |
|---|---|---|---|
| Requested warmth is visible, but skin, linen and wood have merged into one yellow surface | met | revise | revise |
| The portrait holds together in daylight, but the request was for blue dusk | wrong_direction | ready | revise |
| The requested gritty monochrome holds the gesture in a dark silhouette and keeps highlight texture | met | ready | accept if all other checks pass |
| The repair looks plausible at fit size but the disputed edge cannot be inspected | met | uncertain | uncertain |

Only `brief=met` and `craft=ready` together permit accept, subject to all
other checks. Missing findings or evidence and unresolved doubt mean uncertain.
A confirmed shortfall with sufficient evidence means revise. Follow the
existing review limit. An unrepairable source limitation within scope must be
reported honestly. Never invent an issue to justify another pass.

The following is a reviewer record. On accept, `revision` must equal
`preferred_revision`. If a different version wins, evaluate both findings
on that version with its own evidence before accepting it.

```json
{"revision":7,"brief":{"status":"met","evidence":"The requested warmer light reaches the table and hands."},"craft":{"status":"revise","evidence":"The linen has the same yellow cast as the skin and wood, even in the folds."},"decision":"revise","preferred_revision":null,"observations":[{"aspect":"subject midtones","change":"preserved","evidence":"Knuckles still turn into shadow."},{"aspect":"color relationships","change":"regressed","evidence":"The cool folds in the linen have disappeared."}],"unmet":[],"regressions":[{"issue":"Lost material separation","evidence":"Skin and cloth share one yellow cast."}],"next_change":"Recover the cool shadows in the linen while keeping warm light on the hands."}
```

`decision` is accept, revise or uncertain. `unmet[].status` is too_weak, excessive,
wrong_direction or uncertain; met requirements need no entry. Regressions contain
an issue and observable evidence. For accept use empty lists and null next_change.
For uncertain describe the missing evidence, not invented visual defects. No
confidence numbers or long critique. On EVERY review return `preferred_revision`:
one of the supplied numeric revision IDs, including the fixed before, or null if
none can be selected. Null is valid for revise or uncertain. Only for a
proposed accept, require a reviewed, explicitly selected revision. A
missing/null/out-of-set selection is uncertain. Accept means the selected image
meets the request, not that the newest edit improved it. When before already meets
the request and no candidate offers a visible benefit, prefer before. On review 2
the first and corrected candidates also remain eligible; newer is not automatically better.
Record the unaided reading, comparison and any mask observations in the review
alongside the paired evidence. Separate “preferred” from “ready”. A detectable
unintended brush shape, a failed requirement, or an owner veto precludes accept.
An accept with unresolved issues or an invalid/missing verdict is uncertain.
An accept that contradicts its own paired observations is also invalid. Several
agreeing model reviewers are not independent evidence of photographic correctness;
explicit owner rejection takes precedence over model votes and numerical passes.

### First approval checklist

On Façade 0.8.7 and later, send `visual_review` on first approval of
**any** revision via `finish` or `decide`, including first approval through
restore. It accompanies the existing RAW and mask reports when those apply.
No new report is needed for export, rejection or restoring an original or
previously accepted revision. Check the actual tool schema for support.

- Use the numeric task-start `before`. Copy `beforeId` and `evidenceId`
  from `visualEvidenceIds` keyed by that revision and by the proposed winner
  respectively. If the task started on a pending version and that same
  version wins, use the actual previously accepted reference for first
  approval and record both roles explicitly. An accepted winner needs only export.
- Ordinary separate whole frames from `facade_view` and the nested `view`
  of create, edit or variants carry the IDs. Use matching `delivery` for
  both frames, omit it for decide. For CLI use `--images NEW_DIRECTORY`
  and open the images. If missing, request the frames in one ordinary view.
  Crop-only images, overlays and comparison sheets have no IDs. Inspect the
  relevant detail as well. These IDs associate the observations with the
  correct pictures. Only the reviewer can judge the evidence.
- Fill the following fields with short, distinct observations in the
  user's language. Use the [visual checklist](visual-diagnosis.md).

| Field | Observation |
|---|---|
| `intent` | Requested change and protected qualities compared with before |
| `scene` | Subject, supporting objects and spatial or narrative relationships |
| `composition` | Weight, attention path, frame edges and strongest competitor |
| `light` | Placement of main light, fill and shadows |
| `palette` | Relationships between neighboring colors or gray values |
| `atmosphere` | Whether a veil or cast follows light, depth and intent or obscures useful distinctions |
| `detail` | Specific edge or texture inspected in matched detail and its effect at normal size |
| `retouch` | For active repairs including inherited retouch or wire removal, inspect the surroundings and traces |
| `monochrome` | For B&W, toned output or an active B&W mixer, inspect value mergers, extremes, grain and tint |

Set `mode` to `color`, `monochrome` or `toned` by intended output. Include
the operation-specific checks indicated by `visualReview.extraChecks` when
present. Supply at least one entry in `probes`, and cover every other credible
concern. Each records `risk` including a location, `alternative` explaining
the signal, `evidence` from an actual comparison, and `finding`. For example,
a dark patch beyond a removed bin could belong to the remaining railing.
Trace the railing's other shadows and compare the old footprint. Decide only
after looking. An absent fault at a risky location is a valid observation.

Use the two findings above as flat `brief` and `craft` statuses. Approval
requires `met`, `ready`, an explicitly empty `unresolved` list and only
supported `clean`, `intentional` or `outside_scope` probe findings.
`defect` or `uncertain` blocks acceptance. Keep the candidate pending and
follow the review limit. Never clear a finding merely to satisfy the API.
For older servers without this field, keep these checks, summarize the
findings in the decision comment and omit the unsupported argument.

### Light and color relationships

On 0.8.10 and later (`visualRelationships` on unmarked views), include
`visual_review.relationships` for every first approval. One concrete
observation per field is enough. On older versions retain these findings
in the existing fields. For fixed work check the prescribed effect and
preservation. In a simple scene use the available shapes and gradients.

| Field | Observation |
|---|---|
| `prediction` | The linked places and expected change or preservation recorded from before |
| `outside` | Actual light and color through those places beyond the accent. Account for continuity or a break using visible evidence or the brief |
| `modeling` | How the form turns within the light and shade compared with the edge, including in B&W |
| `density` | Apparent color strength relative to brightness in context. For monochrome check gray separation and any tint |
| `strength` | What a viewer sees at normal size without a comparison, and whether that meets the requested degree |

Use `impact` of `preserved` or `intentional` for intact relationships or
a supported departure. A `harmful` or `uncertain` effect blocks approval.
A weak result still fails the brief even with no visible regression.

### Physical appearance

On 0.8.9 and later (`visualMaterial` on unmarked views), include
`visual_review.material` for both creative and fixed approvals. On older
versions keep the observation in the comment. Use the actual subject, even
when there is only one useful surface or the scene is abstract.

- `appearance` records the apparent physical state in everyday terms from
  the separate first reads. Include a second surface for context if available.
- `evidence` tests this against the source, grouping, reflections, shaded
  gaps and edges. Mention counterevidence where present. Return to ordinary
  size and describe what changes for the viewer. For technical work check
  that protected surfaces survive the requested operation.
- `origin` is `source`, `development`, `edit`, `mixed` or `unknown`.
  An uncertain cause can coexist with a clear judgment of the visible effect.
  Do not infer sensor development from a standalone JPEG.
- `impact` is `preserved`, `intentional`, `harmful` or `uncertain`.
  The last two block approval. An avoidable loss still visible at delivery
  size and contrary to intent requires revision, even if the preferred
  treatment improved the light. Name what to preserve in any correction.
  A shared flaw can affect both candidates. Never demand a second affected
  surface to recognize one damaging local change.

### Treatment comparison at approval

On 0.8.8 and later `visual_review.comparison` is required. Check for
`visualComparison` on ordinary views or the current finish schema. On
0.8.7 keep the comparison in the comment and omit this nested field.
The `alternative` inside a defect probe describes a possible explanation,
which is a separate question from comparing two edited images.

- **Creative work.** Set `kind="pair"`. Include `revision` and `evidenceId`
  for the other treatment from the same project and delivery. It must differ
  from the original, task-start before and selected treatment. Preserve
  `selectedRead` and `otherRead` from the separate first views. Add each
  frame's own gain or loss against before and reason for its verdict.
  Use `difference` for a matched location and `tradeoff` for the cost or
  benefit against the brief. Say if no meaningful difference survives.
- **Before ranking a pair.** With `visualRelationships`, supply `otherReadiness`
  (`ready`, `revise` or `uncertain`) for the alternative. The selected frame
  has its own `brief` and `craft`. Report in `shared` what both lost or left
  unfinished against before and any camera reference. If clear, describe
  what demonstrably survived in both. Set `sharedImpact` to `clear`,
  `intentional`, `harmful` or `uncertain`. The latter two block both.
  A concern confined to the other frame need not veto the selected one.
  On older versions record these findings in the existing notes.
- **Decision.** `preference` is `selected`, `alternative`, `tie`, `neither`
  or `uncertain`. `impact` is `clear`, `defect` or `uncertain` for the proposed
  selection. Only selected or a genuine tie with clear impact can proceed
  to the other checks. For a tie favor the simpler eligible result. When the
  other treatment wins, review that exact revision and map all fields to
  it. A preference cannot override a defect or an owner veto. Do not mark
  a photograph ready just because the other looks worse.
- **Prescribed result.** Use `kind="fixed"` only when an exact user choice
  (`reason="exact_request"`) or a purely technical job (`reason="technical"`)
  removes creative discretion. State the actual `constraint` and the observed
  `control` against the requested result. Do not use fixed for speed, weak
  alternatives, missing views or an ordinary creative request. A read-only
  assessment needs no acceptance and creates no new treatments.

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
Review 2 retains before, both original treatments and the correction. Reuse
available matching frames, with extra views only for missing images. Retain the first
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
  revision=preferred_revision)` preserves history and returns a new accepted copy.
  Supply the visual review and applicable RAW and local reviews on first approval, even if the
  revision has left the pending list. Respect owner rejection. Export the returned
  revision. Do not call finish on a non-candidate.

Keep all evaluated alternatives. If before wins, say that no beneficial edit was
established and deliver the preserved rendering; do not describe it as an improvement.

When accepting, put the concise reviewer record and IDs in the existing
`comment` string of finish/decide. Include both findings with evidence,
the request, before, first_candidate, any corrected ID, review number,
decision and preferred_revision. These are review notes inside the comment.
Keep the project's `brief` object for the user's goal and constraints.
The backend appends the supplied `visual_review`, RAW and local reports.
Keep the comment concise and avoid duplicating those reports. Never send
the reviewer record itself as top-level arguments.
When stopping without acceptance, keep the report and saved IDs in the
chat/handoff and, when persisting, an existing brief audit comment as described below; do not call reject merely to record a report. Tell the user any
remaining gap or uncertainty and which saved result is preferred. Agent acceptance
is not user approval. Existing exact-revision artifact inspection still applies;
combine it with this checkpoint rather than launching another improvement loop.

## Concrete collection through existing tools

1. `facade_state(project)` resolves acceptedRevision/version; freeze the numeric
   revision actually being edited (use the explicit candidate ID for a follow-up
   on a candidate). Keep the verbatim request in brief.goal and the handoff.
2. `facade_view(project, revisions=[before, candidate, alternative], long_edge=1536)` returns
   actual image blocks in MCP. Consume those images, not just the JSON labels.
   For review 2 use `[before, strongest_earlier, corrected]` and retain the other
   first-pass frame. For prescribed work omit the alternative. For CLI, invoke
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
