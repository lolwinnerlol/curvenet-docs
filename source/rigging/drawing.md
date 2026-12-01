# Drawing

You draw a net in the rig's Edit Mode with the **Curvenet** tool.

## Start a net

1. Select the rig and press {kbd}`Tab`. ({menuselection}`Armature --> Curvenet --> Draw Curvenet` enters the rig's Edit
   Mode and picks the tool for you.)
2. Pick the **Curvenet** tool in the toolbar.
3. {kbd}`Ctrl-LMB` on the face. The net is made there with its first knot.

The face does not need to be parented to the rig first: any mesh the viewport shows will do. It gets a "Curvenet Rig"
Armature modifier that ties it to the rig and moves nothing.

<!-- SCREENSHOT: the Curvenet tool picked in the toolbar of the rig's Edit Mode, with the first knot on the face. images/drawing-tool.png -->

## More meshes: draw on them

In the rig's Edit Mode, with the Curvenet tool, {kbd}`Ctrl-LMB` on another mesh of the character (the shirt, the
brows). A mesh the net is not on yet joins it with its first knot. It needs no setup.

- There is no New Net or Delete Net: the rig has one net. To empty it, press {kbd}`A` then {kbd}`X` in the rig's Edit
  Mode.
- A mesh bound to another rig is refused, naming that rig.
- **A knot belongs to the mesh you clicked,** never to the nearest mesh: a curve that passes near an eye or a hair card
  does not join it.
- Knots are named from their mesh, such as "CN Shirt Knot 03" or "CN Head Upper 2.L".

The first line of {menuselection}`Armature --> Curvenet` sums the net up, for example "Curvenet: 12 knots on 2 meshes".
Click it to open the **Meshes** menu, one row per mesh with its state.

## Keys of the Curvenet tool

With the Curvenet tool active, every knot of the net is drawn and can be picked, on whatever mesh it is. One selection
spans meshes: a box over the collar takes the head's and the shirt's knots, {kbd}`G` moves both (each on its own mesh)
and one {kbd}`Ctrl-Z` puts both back.

| Key | What it does |
| --- | --- |
| {kbd}`LMB` on a knot | Select it ({kbd}`Shift` adds) |
| {kbd}`Ctrl-LMB` on a mesh | Start a chain on that mesh; each click adds the next knot. Click a knot to join it and end the chain. To continue from a knot, click it first, then Ctrl-click the face |
| {kbd}`Ctrl-LMB` on a knot | Select every knot on the shortest way over the curves from the active knot (also in Pose Mode) |
| {kbd}`Shift-LMB` (chain open) | Start a new curve |
| {kbd}`Return`, {kbd}`Esc`, {kbd}`RMB` | End the chain |
| {kbd}`RMB` or {kbd}`W` (knots selected, no bone) | The **Curvenet Knots** menu (below). With a bone selected, Blender's armature menu |
| Drag from a knot | Draw a curve to where you let go; let go within 20 pixels of a knot to join it |
| {kbd}`E` | Extrude a new knot from the active one |
| {kbd}`F` | Join two selected knots with a curve |
| {kbd}`G` | Move the selected knots along their own mesh. A knot never changes mesh: to move one onto another mesh, delete it and draw it there |
| {kbd}`X` | Delete the selected knots |
| {kbd}`M` | Merge the selected knots (At Center, At Last) |
| {kbd}`V` | Knot type: **Auto**, **Smooth**, **Sharp** |
| {kbd}`F2` | Name the active knot (it takes the name when you leave Edit Mode) |
| {kbd}`B`, {kbd}`C`, {kbd}`L` | Box, circle and linked select |
| {kbd}`A`, {kbd}`Alt-A` | Select all, select none (knots and bones together) |
| {kbd}`Ctrl-I`, {kbd}`Ctrl-L`, {kbd}`Ctrl-NumpadPlus` / {kbd}`Ctrl-NumpadMinus`, {kbd}`Shift-Ctrl-M` | Invert, select linked, more and less, select mirror |
| {kbd}`NumpadPeriod` | Frame the selected knots |
| {kbd}`Ctrl-Z`, {kbd}`Shift-Ctrl-Z` | Blender's undo and redo; each edit is one step named "Curvenet: ..." |

The status bar shows the keys of what you are doing, the number of knots selected and, when the net has a problem, the
problem in one sentence.

### The Curvenet Knots menu

Select knots and press {kbd}`RMB` (or {kbd}`W`) with the Curvenet tool: **Subdivide**, **Duplicate**, **Extrude**,
**Join**, **Merge**, **Knot Type**, **Reset Tangent Handles**, **Break Knots**, **Symmetrize**, **Snap to Hole Edge**,
**Bone Collections**, **Delete**.

- **Subdivide** adds a knot in the middle of each selected curve (a curve whose two knots are selected). {kbd}`F9` sets
  the **Number of Cuts**.
- **Duplicate** copies the selected knots and the curves between them. The copies follow the mouse: click to place them,
  {kbd}`Esc` to take them back.

## With a select tool

With a **select tool** active (Select Box, Tweak, Select Circle, Select Lasso, or a transform tool), the mouse selects
and moves knots as it does bones. Only the Curvenet tool draws.

| With a select tool | What it does |
| --- | --- |
| {kbd}`LMB` on a knot | Select it and let go of the bones ({kbd}`Shift` toggles it and leaves the bones) |
| {kbd}`Ctrl-LMB` on a knot | Select the shortest way over the curves, as with the Curvenet tool |
| Drag from a knot | Move it along the face (the knots selected with it move too); {kbd}`Esc` or a right click cancels |
| Drag from empty space | The tool's own gesture picks knots **and** bones: a box, a lasso or a circle ({kbd}`Shift` adds, {kbd}`Ctrl` takes away) |
| {kbd}`Ctrl-RMB` drag | A lasso that picks knots and bones, with any select tool |
| {kbd}`LMB` on empty space | Lets go of the knots and is Blender's click on the bones. A click on the face never adds a knot |

With **Annotate**, **Measure**, the **3D Cursor** or any other tool that keeps its click, the mouse is Blender's.

Under every tool, {kbd}`G` {kbd}`X` {kbd}`E` {kbd}`F` {kbd}`M` {kbd}`V` {kbd}`F2` {kbd}`NumpadPeriod` act on selected
knots. When an edit bone is selected, the keys Blender also uses on bones ({kbd}`G`, {kbd}`X`, {kbd}`Delete`, {kbd}`E`,
{kbd}`M`, {kbd}`F`, {kbd}`V`, {kbd}`F2`) go to the bones, so {kbd}`A` then {kbd}`X` deletes bones and never the net.

## Snap and Auto Merge

- **Snap:** with a chain open, a click within 20 pixels of a knot joins it instead of adding one beside it. The active
  knot is left out, so the next knot can still be placed near it. A green disc marks the knot under the cursor.
- **Auto Merge** is Blender's own toggle (the one in mesh Edit Mode, off by default). It is in the Curvenet tool's
  settings in the header and in {menuselection}`Armature --> Curvenet`. With it on, a knot you drop within 12 pixels of
  another merges into the one that did not move. Its curves are kept. The move and the merge are one undo step.
- Two knots moved too close for the bind are named in the status bar, with Auto Merge on or off.

## Mirror

- The armature's **X-Axis Mirror** draws both sides at once.
- {menuselection}`Armature --> Curvenet --> Symmetrize Curvenet` copies the selected knots and their curves to the other
  side. An existing twin is reused. Blender's own Symmetrize keeps doing the bones.
- The mirror plane is the **rig's local X = 0**, the plane Blender mirrors the bones across. A face modelled off the
  rig's centre mirrors where the bones would, not about its own shape.
- **Twins are recorded.** When X-Axis Mirror, extrude or Symmetrize makes a twin, the pair is saved with the net and
  survives undo and reload. A knot moved a little off its mirror place keeps its twin; the pair is dropped when a knot
  moves more than 2 mesh edges from its mirror place, or is deleted.
- A knot with no recorded twin finds one by position, so a sculpted face that is not exactly symmetric keeps its twins.
  If two knots are equally near, nothing is guessed: the status bar reads "Knot N has two possible twins on the other
  side: move one of them apart, then try again."

### The centre line

With X-Axis Mirror on, the tool draws the centre line (the rig's X = 0) in light blue and treats it like a Mirror
modifier with Clipping and Merge on:

- A knot added, moved or welded within 10 pixels of the centre line lands exactly on it and is its own twin. You do not
  need to place a centre knot carefully by hand.
- A centre knot stays on the line while you move it. A side knot stops at the line and cannot cross it.
- A knot and its twin that both land on the line become one knot, in the same undo step.
- With X-Axis Mirror off, nothing snaps to the line.

## Lids

Draw a loop round the eye, select its knots and run {menuselection}`Armature --> Curvenet --> Snap to Hole Edge`. The
knots move one ring of polygons out from the socket, so the lid curve has mesh on both sides.

- Press {kbd}`F9` to change **Rings**: 1 is the default; 0 puts them on the rim itself.
- The snap stays on the knots' own part of the mesh: it never lands on an eyeball inside the face object.
- 8 to 16 knots per lid, one ring out, bind well.

:::{figure} ../images/drawing-lids.jpg
:alt: Close-up of an eye in the rig's Edit Mode: a lid loop of knots one ring out from the socket, inside a larger loop round the eye.

A lid loop one ring out from the socket, inside an outer loop round the eye.
:::

## Change what an action did

**Snap to Hole Edge** (Rings), **Merge Knots** (At Center, At Last), **Knot Type** (Auto, Smooth, Sharp),
**Subdivide** (Number of Cuts) and **Symmetrize Curvenet** can be adjusted after the fact with Adjust Last Operation
({kbd}`F9`, or the panel at the bottom left of the view).

## What makes a good net

- **A closed outer loop** round the region the net moves. The face outside it stays still. Without one, the bind moves
  only about 4 rings of the face round the curves.
- **Lip loops and spokes:** a loop on the lip line, one on the edge of the mouth area, spokes between them at the
  corners and the middles.
- **Room:** knots at least 2 mesh edges apart, curves at least 1 edge apart. A curve finer than the mesh cannot work.
- **Curves meet at knots.** Put a knot wherever two curves cross.
- **Lid loops one ring out** from the socket's rim (Snap to Hole Edge, Rings 1).
- **Corners that are not too narrow.** A narrow corner can pop on a big pose (see
  [Known issues](../help/known-issues.md#the-face-as-it-moves)).
- **Symmetric** where the face is: draw with X-Axis Mirror on, or Symmetrize.

The marks the net shows while you draw are explained in [Checking](checking.md).
