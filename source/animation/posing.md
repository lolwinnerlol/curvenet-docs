# Posing

A knot behaves like a bone in Pose Mode. Its keys are ordinary pose-bone keys in the rig's action.

## Show and hide

- The net shows wherever the rig's bones show: in Object Mode for every visible character, in Pose Mode on the rig you
  pose.
- {menuselection}`Overlays --> Bones --> Curvenet` shows or hides one character's knots. It is saved with the file.
- The knots also hide with the rig: {kbd}`H` on the rig, its collection hidden, or Overlays off.

## Object Mode

Click a knot or a curve to select the character's rig, as a click on a bone selects its armature.

## Select

- {kbd}`LMB` a knot ({kbd}`Shift` adds). Clicking a bone deselects the knots, and the other way round.
- {kbd}`B` box, {kbd}`C` circle, {kbd}`Ctrl-RMB` drag lasso.
- {kbd}`A` all, {kbd}`Alt-A` none, {kbd}`L` linked along the curves, {kbd}`Ctrl-I` invert, {kbd}`Shift-Ctrl-M` mirror,
  {kbd}`Ctrl-NumpadPlus` / {kbd}`Ctrl-NumpadMinus` more and less.
- The selected knots' channels show in the Dope Sheet, the Graph Editor and the Timeline.

## Move

- Drag a knot, or {kbd}`G` / {kbd}`R` / {kbd}`S`. Press {kbd}`X`, {kbd}`Y` or {kbd}`Z` once for the rig's axes, twice
  for the knot's own: X runs along the curve, Z points out of the face.
- **Tangent handles:** drag the yellow handle of a selected knot to shape the curve there.
- Proportional editing ({kbd}`O`) spreads a move along the curves. Snap and Pivot Point work as for bones.
- {kbd}`Alt-G` / {kbd}`Alt-R` / {kbd}`Alt-S` clear; {kbd}`Shift-E` breakdown, {kbd}`Ctrl-E` push, {kbd}`Alt-E` relax.

:::{figure} ../images/posing-handles.jpg
:alt: Pose Mode, front view of the mouth: the upper lip's middle knot selected, with its transform gizmo and four yellow tangent handles.

A selected knot shows its tangent handles: the yellow dots. Drag one to shape the curve there.
:::

## Mirror

- The rig's **X-Mirror** (the butterfly in the header) moves the twin knot, mirrored.
- {kbd}`Ctrl-C`, {kbd}`Ctrl-V`, {kbd}`Shift-Ctrl-V` copy, paste, and paste flipped.

## Knots and bones together

Select knots and a control (the jaw) together, and {kbd}`G` / {kbd}`R` / {kbd}`S`, {kbd}`I`, {kbd}`H` and copy-paste
act on both. One {kbd}`Ctrl-Z` takes back both.

## Key

- {kbd}`I` keys the selected knots with your keying settings. {kbd}`Alt-I` deletes this frame's keys. Auto Keying works.
- {kbd}`Ctrl-Z` takes back a drag, a key or a paste, one step each.

## Pose library

Blender's pose library works with knots. Select knots, then {menuselection}`Pose --> Create Pose Asset`. Click a pose in
the Asset Shelf to apply it; drag to blend. **Modify Pose Asset** skips knots: make the pose again instead.

## Knot colour

With a knot as the active bone, {menuselection}`Properties --> Bone --> Curvenet Knot` sets the colour, wire width and
name. A change applies to every selected knot.

## Knot Paths

{menuselection}`Pose --> Curvenet --> Knot Paths` draws each selected knot's path over the frame range, like a bone's
motion path.
