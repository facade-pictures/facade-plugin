# Reading the picture and testing possible faults

Use this during the existing review. Start with the unmarked picture.
Keep the first impression independent of the recipe and diagnostic overlays.
Work from scene to detail and back to the intended viewing size.

## What belongs in this picture?

1. **Scene.** Name the action, the objects that explain it, the space between
   them and the direction of light. Trace meaningful contacts, overlaps,
   reflections and shadows. For an abstract photograph, use shapes, planes
   and intervals. Identify what the request changes and what must survive.
   Compare the same elements after editing. Notice accidental additions,
   losses and broken relationships, including at the frame edges.
2. **Composition and visual weight.** At thumbnail size, group the picture
   into large light, middle and dark shapes. Where does attention land and
   travel? A small isolated highlight, face, word or sharp saturated patch
   can outweigh a broad quiet field. Check counterweights, negative space,
   edge tangencies and the gesture. Asymmetry can create useful tension.
   Ask whether the nearest competitor supports the story or steals it.
3. **Light and form.** Follow one surface from highlight through a turning
   midtone into shadow. Compare it with an adjacent surface under that
   light. Look for contact, reflected fill, falloff and separation of planes.
   Follow smaller steps inside the lit side and inside the shade. If
   almost all the change now falls at one border, the form can look flat
   even with more texture and a wider tonal range.
4. **Color.** Separate lightness, hue and chroma. Compare two materials in
   one light, then one material across two lights. Name the dominant field,
   accent and a useful reference such as a cloth lit by the same window.
   Judge the accent beside its surround, then in a matched crop. A lift
   can improve visibility yet dilute the color, even at similar chroma.
   A warmer wall can make unchanged skin read cooler. Check the relationship
   at normal size before changing either surface.

## Find problems the examples miss

On the starting frame predict what should change, what must stay intact
and what depends on the changed area. Removing a lamp affects its
reflection. Shifting a wall's hue can change the perceived color of a hand.
After the unaided reading, trace those relationships beyond the edit.
Sweep the frame in both directions. Look for unexplained changes outside
the target and for places **inside** it where the expected change is absent.
Follow lines, gradients and repeated textures through the edit. Compare
similar details elsewhere. Return to the ordinary picture to judge the impact.
If framing changed, match landmarks instead of assuming identical coordinates.

## A test for any suspected defect

Pick the highest-risk **location and failure** for this edit, including any
concern the author named. Check other credible problems as they arise. The
examples below suggest tests, never a fixed list of defects to find.

1. **Risk.** State a specific prediction. If the dark arc is a brush edge,
   it may cross two differently lit materials at the same distance from the
   subject. A clean frame still has a vulnerable place worth checking.
2. **Alternative.** Give the strongest plausible scene or intentional cause.
   What would you expect to see there instead? A real cast shadow may continue
   beyond the edited area and meet a visible object. A deliberate graphic
   edge might follow the requested reference. Ground this in actual evidence.
3. **Test.** Locate the first appearance with the fixed before, candidate
   and a matched control when available. Compare the same point, a neighbor
   expected to stay unchanged and the continuity across the boundary. Inspect
   native details for texture and the whole picture for atmosphere. For RAW,
   distinguish capture preview, development and grade. For masks, use the
   masked-edits-off control and overlays after the unaided reading. A new
   effect can be intentional. A source fault can still spoil an overall finish.
4. **Finding.** Record the discriminating observation and its effect on the
   brief. Choose `clean` for a risk checked without a defect, `intentional`
   for a supported choice, or `outside_scope` for a pre-existing, unaffected
   issue unrelated to a narrow request. A harmful in-scope problem is
   `defect`. If a material doubt survives the comparison, use `uncertain`.
   Both block approval. Never excuse a new side effect as outside scope.
   An atypical color, score, or diagnostic box alone settles nothing.

Give each credible risk its own finding. A requested effect and an unwanted
side effect can coexist. For example, preserve the blue stage smoke while
flagging the newly blue shirt if the grade also swallowed its folds. If harm
is clear, record it even when the exact cause remains unknown. If harm is
unclear, name the missing comparison and get it when possible.

## Choose the test that separates the explanations

| What catches the eye | Compare and decide |
|---|---|
| Yellow, slate or gray veil | Compare a near dark contact, an illuminated midtone and a distant plane before and after. Haze may separate distances. Flare can follow a bright source. Check whether a shared cast has also erased separation in protected foreground materials. Test hue and depth separately. Preserve requested diffusion. |
| Sickly skin or muddy neutrals | Compare hand, face, neighboring fabric and reflected light in their own illumination. Does the tint follow the light, a newly graded surface, or the boundary of the correction? A changed surround may explain an unchanged sample. |
| Floating, cut-out or flattened subject | Trace light on both sides, under the chin or feet and behind the subject. Look for shadow discontinuities, lifted dark anchors, a glow following the silhouette, or equal local contrast at every depth. Preserve intentional high key and silhouettes. |
| Object removed, trace left behind | Inspect a wider area than the removed object. Follow cast and contact shadows, reflections, color spill, supports and occlusions. Which still have a cause? Check lines, repeated donors, perspective, focus and grain across the fill. Keep shadows belonging to other objects. |
| Mask misses, leaks or disappears | Check intended interior, deepest notch or gap, both sides of the feather and a protected neighbor. Look for inversion, gaps between fingers, isolated islands, or a shift after crop, warp or development. Compare actual effect with coverage. An enabled edit with a disabled mask can act globally. |
| Harsh edges or plastic texture | Compare hair, weave or grain at the same depth and scale. Look for doubled edges, repeated strands, smeared texture, pasted sharpness, color fringes and sharpening halos. Check whether the edge or optical effect already existed. |
| Bands, blocks, speckles or crushed values | Inspect an ordinary smooth area and a high-contrast edge. Compare before, output-size preview and, if encoding is suspect, the exported file. Distinguish intentional grain or deep blacks from newly lost gradients, color steps or compression. |
| Geometry or continuity looks wrong | Follow repeated lines and proportions across the correction. Look at borders, reflections, partial objects, changed anatomy and stretching. Perspective and motion may explain an apparent distortion. Verify against the source. |

When `visualReview.bypassedMasks` names a disabled mask on an enabled edit,
inspect the protected area as well as the target. That mask no longer
limits the edit. Check the effect against the brief even if no local
overlay is available.

For each active adjustment mask, inspect `emptyInFrame`, `peakCoverage`,
`meanCoverage` and `halfPeakBoxNormalized` when available. The normalized
box encloses the core of the framed mask, including possible gaps. A low
peak can explain a missing effect. A tiny mask may be perfect for a catchlight.
An inherited mask can be entirely outside a deliberate crop. Explain that
case in its mask note. If the intended target was missed, correct the
coverage before increasing strength. Recheck the effect after the repair.

## Black and white, including toned prints

- Identify which shapes were distinct because of color. Inspect critical
  pairs after conversion, such as a red coat against green leaves. Compare
  silhouette, spacing and edge contrast. Preserve an intentional merger
  when it strengthens the shape. For a grayscale source start from values.
- Place the largest black and white areas and the brightest small accent.
  Compare interior midtone changes with the edge of the shadow. A
  detailed print can still lose the sense of volume. Judge where solid
  black or paper white serves the picture. Do not demand both endpoints.
- Check channel mixing for glowing skin, dark lips, seams, sky noise and
  tonal reversals. Check grain against texture at delivery size. For neutral
  output inspect shadows, midtones and highlights for residual color. For
  toned work check whether the tint follows the intended tonal structure.
  A local B&W mixer can leave the rest of the picture in color.

If a problem is confirmed, name the smallest change that addresses its cause.
Revisit the same location and its protected neighbor at the same size, then
look at the whole frame. Keep the existing review limit.
