# Grain and noise

## Reduce unwanted noise without erasing texture

Both `denoise` and `neural_denoise` operate on rendered RGB. For a RAW project,
first settle and inspect development, then choose noise reduction for the
resulting image. Neither operation is a sensor-domain RAW denoiser; none is
currently exposed. JPEG/TIFF projects use these RGB operations directly.

Noise reduction is a separate editable operation, disabled on import. Consider
it for an explicit noise request, or when visibly
distracting noise obstructs a requested general improvement. RAW format, high ISO
or a portrait alone do not require cleanup. Preserve intentional grain and the
user's texture constraints.

Read the focused capabilities for `denoise` or `neural_denoise` before adding it:

- `denoise` is a local filter with separate `luminance` and `chroma` strength,
  `noiseLevel` and `radius`. Predominantly colored speckles may justify chroma
  reduction with little or no luminance smoothing.
- `neural_denoise` uses the bundled local SCUNet model with adjustable `amount`.
  It can remove fine hair and fabric texture as well as noise. Native CPU
  inference can take minutes; changing amount can reuse cached inference.

Choose one approach initially; do not stack both by default. Place cleanup before
strong contrast, sharpening and added grain. Use stable edit IDs to adjust it,
and masks/opacity when different areas need different treatment. Lower strength
or restrict coverage if texture suffers; sharpening cannot restore erased detail.
For an uncertain strength, compare at most two meaningful candidates from the
same base rather than accumulating successive denoise passes.

Judge the whole image at its intended output size, then inspect matching native
before/after crops of a smooth noisy field and protected texture: eyelashes,
fine hair, pores, fabric weave or small lettering. A smaller preview can hide
both noise and damaged texture. RAW development probes and resized contact
sheets do not certify native detail.

Use `facade_diagnose` with explicit candidate and pre-denoise `base_revision`,
ordinary mode, and the same crop coordinates. For example, substituting actual
saved revisions and boxes chosen from this photograph:

```json
{"project":"/absolute/project/path","revision":3,"base_revision":2,"crops":[[32,32,288,288],[400,400,656,656]],"modes":["ordinary"],"overview":false}
```

Boxes are output pixels, at most 320px per side; omit `delivery` for native
review. If fine structure remains ambiguous, repeat the same boxes and revisions
with `modes=["highpass"]`. Check suspected damage in ordinary mode too. When
reviewing final-size output, use the export's identical `delivery` on both sides.
See [artifact review](artifact-review.md) for coordinates and revision semantics.

High-pass contains noise **and** real detail; less high-frequency energy is not
proof of a better photograph. Existing diagnostic scores are not a texture-loss
or blur meter, and no nominated artifacts is not a denoise pass. Prefer some
remaining noise to waxy skin or dissolved texture when that matches the brief.
Review the final export as well; compression and resizing can change the result.

## Add or preserve grain

Use grain when the requested appearance benefits from it; preserve deliberate
source grain. Read `grain_texture` capabilities. Legacy `grain` retains its old
rendering, so do not silently substitute a new renderer in an existing edit.

`kind` chooses Gaussian, bounded uniform innovations or sparse film-like grains.
`size` is sigma in current pixels. `sizeVariation` mixes smaller/larger grains;
`clumping` varies local strength. Both zero gives a stationary single scale.
Film is an artistic approximation without measured stock or ISO profiles.
Gaussian/uniform may look similar on a photograph; shape and spatial structure
often matter more than the distribution name.

`color:0` adds mono grain to a color image, not monochrome conversion.
`shadows/midtones/highlights` control strength at encoded luminance 0/.5/1;
all 100 is flat. `protectExtremes` fades near black/white. Strong coarse/clumped
noise can look like blotches or damaged skin. Judge at the requested output
size and use weaker/local application when that is not the intended look.

For global grain at a final size, prefer `delivery.grain`: it runs after resize
and output sharpening, with size in output pixels. Reuse identical delivery in
view/diagnose/export/finish. Settings live in the export sidecar; reopening the
native project alone does not apply output grain. Use the saved sidecar's
revision and delivery settings to reproduce a delivered file.

For masks or grain that subsequent edits should process, use a native
`grain_texture` edit. It persists in revisions and follows the common mask and
opacity contracts. Native and output grain accumulate; avoid adding both by
accident. Existing noise remains unless deliberately reduced beforehand.

Inspect clean versus grain-on exports at matching size, including a smooth
field and skin/edge at 1:1. Small previews/JPEG can hide or reshape grain.
`diagnose` applies identical delivery to both frames and cannot isolate a
delivery-only grain change; supplement it with this clean/on comparison.
Native grain revisions can be diagnosed against their parent. Deliberate noise
may trigger artifact candidates; scores are not automatic reasons to denoise.
