# RAW development and photographic edits

Use the same create/edit/variants/view/finish workflow. A RAW project retains the immutable original, decoder version and development settings per revision. `original` is the initial development, not the camera's embedded JPEG. `state(revision=...)` returns `selectedDevelop` beside `selectedPlan`.

Use this module only for projects whose source is RAW. A standalone JPEG/TIFF
export from a RAW file has no sensor-development stage.

## Develop, inspect, then edit the image

1. Inspect the current development and saved settings. Briefly separate what the
   RAW foundation needs (WB, exposure, highlights) from what belongs afterward
   (local light, palette, noise cleanup, texture, retouch). Keep settings that
   already serve the photograph; opening a RAW does not mandate a correction.
2. When the foundation needs changing, save a development candidate through
   `patch.develop`. Do not batch new dependent masks, retouch or RGB compensation
   into that first development patch. On a resumed project, preserve existing
   edits rather than deleting its history to manufacture a clean stage.
3. View that candidate and relevant native details. Re-evaluate color, highlight
   detail, shadow noise and texture against the brief: the initial plan for later
   edits may no longer be appropriate. Inspect its actual photographic result,
   not just the development settings or fit statistics.
4. Continue ordinary edits from that explicit candidate revision and returned
   version. Development review is not `finish`, user approval, or an export and
   reimport. Keep the original RAW and editable development in the same project.

Return to development if later evidence warrants it. Changing development
rerenders subsequent edits and source-dependent masks; then recheck the complete
photo, affected native details, mask coverage and retouch before proceeding.

| Intent | Stage and control |
| --- | --- |
| Correct foundational RAW white balance | `patch.develop.whiteBalance`: sensor-channel adjustment before color rendering |
| Correct local mixed light or deliberately shift a developed image's palette | Ordinary RGB `white_balance` or other masked color operations; not a replacement for sensor WB |
| Adjust RAW exposure or recover clipped sensor channels where possible | `patch.develop.exposure`, `preserveHighlights`, `highlightRecovery` |
| Shape brightness, local light or photographic contrast after development | Ordinary exposure, tonal and curves edits |
| Reduce noise with currently available tools | `denoise` and `neural_denoise` both process RGB after development; no sensor-domain RAW denoiser is currently exposed |

Similar names do not imply equivalent mathematics or interchangeable values.
RAW exposure and RGB exposure can overlap; do not apply both automatically.
Do not use a global RGB WB edit to hide a foundational RAW WB error. RGB color
adjustments remain valid on developed RAW for their intentional later-stage role.

The same RAW project also exposes the following tools; development controls are
not the complete editing toolkit. Discover only the groups/topics needed for the
photograph through `facade_capabilities(project=..., path=...)` when supported:

| Task | Capability path and existing tools |
| --- | --- |
| Tone and color | `operations/tone`, `operations/color`, `operations/looks`: curves, shadows/highlights/whites/blacks, HSL, selective color, color grading |
| Detail and noise | `operations/detail`: texture, clarity, sharpening, separate local or neural denoise; read [noise and texture review](grain.md) |
| Local light, skin or eyes | `topics/masks` for masked ordinary edits; `topics/retouch` for heal, clone and red-eye repair; read [local retouch](retouch-and-geometry.md) |
| Framing and lens defects | `topics/geometry`, `topics/optics`: crop, perspective, distortion, channel alignment and vignette |

These are available choices, not mandatory passes. Inspect the actual defect:
a temporary blemish can call for heal, intact skin texture with uneven light for
masked curves, and a dark eye for local light rather than red-eye removal.
Denoising stays opt-in and independently adjustable. This is not full Lightroom
or Photoshop parity: RAW WB is relative rather than Kelvin, optics has no lens
profile database, and PSD export does not reproduce native adjustment layers.

Example development patch, followed by viewing and re-evaluating its candidate:

```json
{"develop":{"whiteBalance":{"mode":"camera","warmth":-8,"tint":2},"exposure":-0.3,"highlightRecovery":"blend"}}
```

- `whiteBalance.mode`: `camera` or `daylight`. `warmth` and `tint` are relative sensor-channel shifts from -100 to 100, not calibrated Kelvin. Positive warmth increases red relative to blue; positive tint reduces green. The whole whiteBalance object is replaced, so carry forward values you want to keep. Default is camera with zero shifts.
- `exposure`: -2 to +3 EV. Default 0. Unspecified top-level develop fields survive; set default values explicitly to reset. Rendered inputs reject these controls.
- `preserveHighlights`: 0 to 1, default 0. Protects bright tones when raising RAW exposure. This is separate from reconstructing clipped sensor channels; compare clouds/white fabric and watch for dull highlights.
- `highlightRecovery`: `blend` (default), `clip`, or `reconstruct`. Reconstruction estimates missing color information and can create false color; inspect the result. It cannot guarantee recovery where all sensor channels were saturated.

New RAW imports use pipeline v2: camera calibration, a saved photographic baseline, then linear sRGB for editing. A suitable embedded JPEG supplies a smooth tone curve and bounded colour adjustments; it is a reference, not the rendered source. Without a usable reference, the pipeline records the reason and uses a defined neutral baseline. Adobe applications are not required. An exact camera-matched DCP is copied into the project and hash-checked. Auto selection includes 52 bundled spectral matrix calibrations; coverage is exact-model, not all cameras of a brand. New baseline version 2 preserves values above one through the tone curve and a soft highlight shoulder. Existing baseline version 1 keeps its previous rendering. Baseline version and pipelineVersion are separate fields; check saved state and connected runtime capabilities rather than assuming an installed release has new behavior.

Existing v1 revisions keep their original pixels. To compare the new development, create a candidate with `patch.develop={"pipelineVersion":2}` and inspect it. `rendering="neutral"` bypasses camera-JPEG fitting; `rendering="camera"` requests it. `profile={"mode":"matrix"}` uses the decoder calibration, `{"mode":"auto"}` checks the local `~/.local/share/facade-editor/camera-profiles/<camera model>.dcp` catalogue first, then bundled calibrations, and `{"mode":"dcp","path":"/path/to/camera.dcp"}` selects an explicit profile. Bundled profiles do not override embedded camera calibration. Internal camera identity must match; never substitute a neighbouring camera model. Ordinary exposure/WB edits retain the saved baseline and do not refit it.

V1 uses bounded uint16 linear sRGB; v2 uses bounded uint16 camera RGB, float ProPhoto D50 for calibration/tone, then linear sRGB. Neither is an unlimited scene-linear pipeline; float conversion does not restore already clipped color or highlights. Retaining the RAW allows redevelopment. A bright preview alone does not establish sensor clipping. Do not promise camera JPEG/Lightroom color parity or infer camera coverage from a filename extension. Review `develop.baseline.reference` and `fit` for fallback/rejection; fit statistics are not photographic approval.

The tool reports decoder versions and any missing-camera-WB fallback in renderStats.sourceInfo. Decoder mismatch fails explicitly to protect old revisions. Never silently change versions or substitute the embedded JPEG. Algorithm, orientation and camera crop are backend responsibilities, not aesthetic controls.

Use `facade_raw(project)` when RAW layout/clipping diagnostics would change the next decision. It reports mosaic versus decoded stack; mRAW/sRAW/linear stacks cannot provide original photosite clipping. Mosaic clipping is an estimate against declared levels, not proof of recoverability. `sourceInfo.rgbClipping` (v1) or `cameraRGBClipping` (v2) measures the decoder's separate RGB output boundary.

For uncertain WB/exposure choices, `facade_raw(project, revision="current", previews=[{"exposure":1}, {"exposure":1,"preserveHighlights":0.8}])` returns base plus independent, approximate **development-only** previews. Existing photographic edits and masks are excluded; this is not the accepted finished photo. Safe Bayer geometry uses half-size decoding; stacks and other layouts use native decoding then resizing. These probes save no candidates and cannot be accepted or exported. Apply chosen fields through `facade_edit(patch={"develop":...}, base_revision=...)` using the same base and returned project version, inspect the native result with its photographic edits, then finish normally. Never use a reduced preview to certify fine detail, mask boundaries or highlight recovery.
