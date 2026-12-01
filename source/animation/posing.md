# Posing

A face with a curvenet has **knots** on it: small dots on the lips, cheeks or lids, joined by curves. Move a knot and
the face follows smoothly.

The net is part of the rig, as its bones are: each knot is a bone of the rig (hidden in the "CN Data" collection), so its
keys are ordinary pose-bone keys in the rig's action, and your habits with bones work on knots. A character has one net;
the rigger may have drawn it on more than one mesh (the face, a shirt), and every knot of the rig shows.

## Show and hide

- The net shows wherever the rig's bones show: in Object Mode for every visible character, selected or not; in Pose Mode
  on the rig you pose; in Weight Paint on the face while the rig is in Pose Mode. It does not show over a mesh in Edit
  Mode or Sculpt Mode.
- {menuselection}`Overlays --> Bones --> Curvenet` shows or hides one character's knots. It is a checkbox on that
  character's armature, saved with the file; the row appears only for a rig that has a net. The same checkbox is in the
  armature's **Viewport Display** panel.
- The knots also hide with the rig: {kbd}`H` on the rig, its collection hidden or excluded, Overlays off,
  {menuselection}`Overlays --> Bones` off, the view's filter hiding armatures, or a Local View without the rig.
- Hiding the face does not hide the knots.

<!-- SCREENSHOT: the Overlays popover open, with the Curvenet checkbox under Bones. images/posing-overlay.png -->

## Object Mode

- Click a knot or a curve to select the character's rig and make it active, as a click on a bone selects its armature.
  {kbd}`Shift-LMB` adds or toggles, as for objects.
- A box, circle or lasso over knots selects the rig too.
- Ctrl and Alt clicks, and clicks on the bare face, are Blender's.

## Select

- {kbd}`LMB` a knot ({kbd}`Shift` adds). Clicking a bone deselects the knots, and the other way round: one kind at a
  time.
- **Knots of another mesh** (a shirt knot after the face's) can be selected too: {kbd}`Shift-LMB`, {kbd}`Ctrl-LMB`,
  {kbd}`A`, box, circle and lasso all reach across meshes.
- Drag on empty space follows the active tool (Select Box, Circle, Lasso; {kbd}`Shift` adds, {kbd}`Ctrl` removes).
  {kbd}`B` box, {kbd}`C` circle, {kbd}`Ctrl-RMB` drag lasso. A box that catches no knot selects bones, as usual.
- {kbd}`A` all (every knot and every bone), {kbd}`Alt-A` none, {kbd}`L` linked along the curves, {kbd}`Ctrl-L`,
  {kbd}`Ctrl-I` invert, {kbd}`Shift-Ctrl-M` mirror, {kbd}`Ctrl-NumpadPlus` / {kbd}`Ctrl-NumpadMinus` more and less along
  the curves.
- {kbd}`Ctrl-LMB` on a knot selects the shortest way over the curves from the active knot.
- The selected knots' channels show in the Dope Sheet, the Graph Editor and the Timeline. Click a knot's channel there to
  select the knot.
- {kbd}`NumpadPeriod` frames the selected knots. {kbd}`H` / {kbd}`Shift-H` / {kbd}`Alt-H` hide, hide the others,
  reveal.
- The header's {menuselection}`Select` menu has a **Curvenet Knots** section: All, None, Invert, Select Loop, Active
  Selection Set.
- The sidebar's **Item** tab shows the active knot's channels in a **Curvenet Knot** panel, with its padlocks.

<!-- OWNER: confirm that G, R, S and I act on a selection that spans two meshes in Pose Mode. -->

## Move

- Drag a knot, or {kbd}`G` / {kbd}`R` / {kbd}`S`. Press {kbd}`X`, {kbd}`Y` or {kbd}`Z` once for the rig's axes, twice
  for the knot's own: X runs along the curve, Z points out of the face. {kbd}`Shift-X` / {kbd}`Shift-Y` /
  {kbd}`Shift-Z` lock a plane; type a number; {kbd}`Shift` slows down; {kbd}`Esc` or a right click cancels.
- Proportional editing ({kbd}`O`, the wheel sizes it, measured along the curves), Snap and {kbd}`Shift-S` (the snap pie)
  work as for bones. {kbd}`R` and {kbd}`S` follow Blender's Pivot Point.
- Proportional editing keys only the knots it visibly moved: a knot at the edge of the circle that barely moved goes back
  and gets no key.
- {kbd}`Alt-G` / {kbd}`Alt-R` / {kbd}`Alt-S` clear; {kbd}`Shift-E` breakdown, {kbd}`Ctrl-E` push, {kbd}`Alt-E` relax,
  {kbd}`Shift-Alt-E` blend to neighbour, like Blender's pose sliders.
- A knot's padlocks (in the Curvenet Knot panel) hold that channel still.

### Tangent handles

- Drag the **tangent handle** of a selected knot to shape the curve there. Its tip is a yellow dot with a black rim, the
  same size whatever the knot's size, drawn over the move and rotate gizmo.
- Press anywhere on the handle's **line**, not only on the dot. Inside the knot's own pick circle the press stays the
  knot's. Handles win over the gizmo.
- **Handles follow a moved knot:** while you drag, the knot's handles and those of the posed knots beside it turn with
  the curve (a Sharp knot's handles each follow their own neighbour).
- **Smooth Tangents** ({kbd}`RMB` or {kbd}`W` with knots selected) lines the selected knots' handles up along the curve
  again. {kbd}`F9` gives it a **Factor**.

:::{figure} ../images/posing-handles.jpg
:alt: Pose Mode, front view of the mouth: the upper lip's middle knot selected, with its transform gizmo and four yellow tangent handles.

A selected knot shows its tangent handles: the yellow dots. Drag one to shape the curve there.
:::

## Mirror

- The rig's **X-Mirror** (the butterfly in the Pose Mode header) is Symmetry: the twin knot follows, mirrored, and so
  does a tangent on a knot on the centre line.
- **On a turned head** the twin is mirrored in the posed frame: a move, turn, scale or tangent handle, Paste Flipped and
  Mirror all land on the posed mirror of the knot, with the head yawed, tilted or both.
- {kbd}`Ctrl-C`, {kbd}`Ctrl-V`, {kbd}`Shift-Ctrl-V` copy, paste, and paste flipped onto the twins.
- The mirror is across the rig's centre (its local X = 0), as for its bones. Twins are the pairs recorded when the net
  was drawn, so they pair on a face that is not exactly symmetric.

## Knots and bones together

When you select knots **and** a real bone (a control, the jaw), the keys act on both. With knots alone nothing changes.

- {kbd}`Alt-G` / {kbd}`Alt-R` / {kbd}`Alt-S`, {kbd}`I`, {kbd}`Alt-I`, {kbd}`H`, {kbd}`Alt-H`, {kbd}`Ctrl-C`,
  {kbd}`Ctrl-V`, {kbd}`Shift-Ctrl-V`: the knots get the action first, then Blender acts on the selected bones. One
  {kbd}`Ctrl-Z` takes back both.
- {kbd}`G` / {kbd}`R` / {kbd}`S`: Blender moves the bones and the knots follow the same transform at every step. With
  Symmetry on, the twins follow mirrored; padlocks are respected. {kbd}`Esc` or a right click puts both back.
- Scale is followed exactly for a uniform scale and approximately for any other.
- {kbd}`K` is Blender's keying set menu. {kbd}`W` or a right click opens Blender's pose menu, whose **Curvenet** submenu
  starts with the knot items when knots are selected.

## Key

- {kbd}`I` keys the selected knots with your keying settings (the scene's active keying set when there is one).
  {kbd}`Alt-I` deletes this frame's keys. {kbd}`K` opens a keying menu.
- **Auto Keying** keys what you move, under Whole Character and the other built-in keying sets too.
- Undo is Blender's: {kbd}`Ctrl-Z` takes back a drag, a key or a paste, one step each.

## The knot menu

{kbd}`RMB` or {kbd}`W` with knots selected opens Blender's pose menu with one **Curvenet** submenu. With knots selected it
starts with the same rows as Blender's Pose right-click, acting on the knots:

**Insert Keyframe**, **Insert Keyframe with Keying Set**; **Copy Pose**, **Paste Pose**, **Paste X-Flipped Pose**;
**Rename Active Knot...**; **Push**, **Relax**, **Breakdown**, **Blend to Neighbour**; **Calculate Knot Paths**,
**Clear Knot Paths**; **Hide Selected**, **Reveal Hidden**; **Clear Transform**; then **Smooth Tangents**, **Record
Driven Pose** and **Clear Driven Pose**.

The rest is where a bone's is: Delete Keyframe ({kbd}`Alt-I`), Batch Rename ({kbd}`Ctrl-F2`), Hide Unselected
({kbd}`Shift-H`), Select Loop and Selection Sets in {menuselection}`Select`, and {kbd}`F3` finds every one.

## Pose library

Blender's pose library works with knots. Select knots, then {menuselection}`Pose --> Create Pose Asset` (or the Asset
Shelf's **+**): the pose asset holds the knots and their tangent handles, in the open file or a team library.

- Click a pose in the **Asset Shelf** to put it on the selected knots (nothing selected: on every knot it holds).
- Drag it to blend; the knots land when you let go of the mouse. One {kbd}`Ctrl-Z` undoes it.
- Knots and bones are selected one kind at a time, so make a pose that holds both with nothing selected.
- **Modify Pose Asset** skips knots: make the pose again instead.

## Colour and wire width of many knots

Select the knots and open {menuselection}`Properties --> Bone`. With a knot as the active bone, a **Curvenet Knot** box
appears: **Bone Color**, **Wire Width**, the knot's name and **Hide**. A change applies to every selected knot; the name
applies to the active knot only. (Blender's own Alt-edit and Copy to Selected skip knots: use this box.)

## Knot Paths

{menuselection}`Pose --> Motion Paths` (**Calculate**, **Update** and **Clear Knot Paths**, under Blender's own), or
Calculate and Clear Knot Paths in the knot menu, work like a bone's motion paths. Each selected knot (every knot when
none is selected) is sampled over the preview range or the scene's frame range, and drawn with a dot per frame and its
key frames marked. The paths are saved with the file.

## Good to know

- {menuselection}`Armature --> Rest Position` shows the face without any knot moved, as for bones.
- Bones that drive the face (the jaw, a lip control) still work: the curvenet works on top of them.
- Brows, lashes and other objects with a Curvenet Layer move with the knots and need nothing from the animator.
