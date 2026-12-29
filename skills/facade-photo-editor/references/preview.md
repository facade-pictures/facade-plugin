# One continuous control on a photograph

Follow the packaged host instructions. Where the host supports standalone local
HTML, use the [viewer](../assets/preview.html) through `facade_preview`. If a
host supplies its own comparison generator, follow that guide. If the editor
lacks this tool or the host cannot display HTML, show the reviewed images with
their values and accept a text reply.

## Prepare the comparison

1. Use one photograph, a fixed numeric base and three distinct, reviewed
   revisions ordered by increasing strength. Make the middle one your
   recommendation. Show the real recommendation first and identify its saved
   revision. Prepare alternatives only when permitted by the request.
2. Choose a continuous tone or color adjustment. Keep the framing, orientation,
   geometry, subject position, scale and delivery identical across all four
   images. Inspect them for alignment and check the edges and protected areas.
   Record how a value between two stops maps to the actual settings from the
   fixed base. If the appearance changes abruptly, use discrete renders.
3. Use separate rendered choices for a crop, warp, retouch, blur, grain,
   sharpening, nonlinear alternatives, or an incompatible set. Two controls
   need actual renders for every combination. This viewer has only one axis.
4. Read the current project version after the last write. Use an unused private
   HTML path outside the project. Replace the sample path, IDs, values and
   label with the details for this photograph. Use the user's language.

```json
{
  "project": "/absolute/photo-project",
  "expected_version": 7,
  "base_revision": 0,
  "revisions": [1, 2, 3],
  "values": [-10, 0, 10],
  "label": "Sky density",
  "output": "/absolute/private/sky.html",
  "lang": "en",
  "long_edge": 1024
}
```

Use the same request with `facade-editor call preview --request FILE` where
the CLI provides this operation. Keep the finished HTML under 1,000,000 bytes.
If necessary, lower `long_edge`, regenerate and check all positions again.
Keep the file private. It contains embedded JPEGs and comparison metadata.
Never upload it to an external preview service.

## Check the viewer and transfer the choice

Check the center recommendation, both ends, an intermediate position on
each side, the fixed original, zoom, hiding controls and reset. The original
and three numbered stops display the actual JPEGs. At intermediate positions
the viewer marks the estimate and mixes adjacent display RGB values locally
using WebGL2 or a CPU fallback. Zoom magnifies the preview. Use Façade for
native detail checks.

Moving the control only updates the display. **Choose this** reveals a text
choice for the user to paste into chat. An embedded host can use the optional
explicit-choice callback on `window.FacadePreview.mount(root, payload, onChoose)`.
Never treat an event or preview state alone as permission to edit.

Keep the comparison ID (`session`), project, frame, version, base revision, area,
displayed revision IDs and numeric mapping together. For an explicit user choice,
check those details against the comparison, request and current `facade_state`.
The original carries the base revision and no treatment values. A rendered stop
carries its own revision. An estimate carries `approximate: true`, `revision: null`
and the selected numeric value. Reuse an exact selection or apply the mapped
settings once from the agreed base. Review the real result and explain any
visible departure from the estimate. Clarify only missing or stale details.
