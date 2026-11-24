# Drawing

You draw a net in the rig's Edit Mode with the **Curvenet** tool.

## Start a net

**The first net:** select the rig, press {kbd}`Tab`, pick the Curvenet tool and {kbd}`Ctrl-LMB` on the face. Any mesh
the viewport shows will do. The face gets a "Curvenet Rig" Armature modifier that ties it to the rig and moves nothing.

**A second net,** or one with another name: {menuselection}`Armature --> Curvenet --> New Net`. Give it a **Name**
("Mouth" by default). Knots are named from it, such as "CN Mouth Upper 2.L". A rig can hold several nets; the
**Active Net** menu picks the one you draw and bind.

## Keys of the Curvenet tool

| Key | What it does |
| --- | --- |
| {kbd}`LMB` on a knot | Select it ({kbd}`Shift` adds) |
| {kbd}`Ctrl-LMB` on the face | Start a chain; each click adds the next knot. Click a knot to join it and end the chain |
| {kbd}`Ctrl-LMB` on a knot | Select every knot on the shortest way from the active knot |
| {kbd}`Shift-LMB` (chain open) | Start a new curve |
| {kbd}`Return`, {kbd}`Esc`, {kbd}`RMB` | End the chain |
| Drag from a knot | Draw a curve to where you let go |
| {kbd}`E` | Extrude a new knot from the active one |
| {kbd}`F` | Join two selected knots with a curve |
| {kbd}`G` | Move the selected knots along the face |
| {kbd}`X` | Delete the selected knots |
| {kbd}`M` | Merge the selected knots (At Center, At Last) |
| {kbd}`V` | Knot type: Auto, Smooth, Sharp |
| {kbd}`F2` | Name the active knot |
| {kbd}`B`, {kbd}`C`, {kbd}`L` | Box, circle and linked select |
| {kbd}`A`, {kbd}`Alt-A` | Select all, select none |
| {kbd}`NumpadPeriod` | Frame the selected knots |
| {kbd}`Ctrl-Z`, {kbd}`Shift-Ctrl-Z` | Undo and redo, one edit per step |

With a **select tool** active (Select Box, Tweak, Circle, Lasso, or a transform tool), the mouse selects and drags knots
as it does bones. Only the Curvenet tool draws. Under every tool, {kbd}`G` {kbd}`X` {kbd}`E` {kbd}`F` {kbd}`M`
{kbd}`V` {kbd}`F2` act on selected knots.

## Snap and Auto Merge

- **Snap:** with a chain open, a click within 20 pixels of a knot joins it. A green disc marks the knot under the cursor.
- **Auto Merge** is Blender's own toggle, shown in the tool's settings. With it on, a knot you drop within 12 pixels of
  another merges into it. Its curves are kept.

## Mirror

- The armature's **X-Axis Mirror** draws both sides at once.
- {menuselection}`Armature --> Curvenet --> Symmetrize Curvenet` copies the selected knots and their curves to the other
  side.
- The mirror plane is the rig's centre (its local X = 0), the plane Blender mirrors the bones across. A face that is not
  exactly symmetric still pairs its twins.
- With X-Axis Mirror on, the centre line is drawn in light blue. A knot within 10 pixels of it lands exactly on it and is
  its own twin.

## Lids

Draw a loop round the eye, select its knots and run {menuselection}`Armature --> Curvenet --> Snap to Hole Edge`. The
knots move one ring of polygons out from the socket, so the lid curve has mesh on both sides. Press {kbd}`F9` to change
**Rings** (0 puts them on the rim itself). 8 to 16 knots per lid work well.

:::{figure} ../images/drawing-lids.jpg
:alt: Close-up of an eye in the rig's Edit Mode: a lid loop of knots one ring out from the socket, inside a larger loop round the eye.

A lid loop one ring out from the socket, inside an outer loop round the eye.
:::

## Change what an action did

**Snap to Hole Edge**, **Merge Knots**, **Knot Type** and **Symmetrize Curvenet** can be adjusted after the fact with
Adjust Last Operation ({kbd}`F9`).

## The checks

The net is checked after every edit. Red is an error (the bind refuses it); orange is a warning.

| Check | Severity | What it means | What to do |
| --- | --- | --- | --- |
| Same spot | error | Two knots on one spot | Merge them ({kbd}`M`), or move one at least 2 mesh edges away |
| Spacing | error or warning | Knots too close for the mesh | Move them at least 2 mesh edges apart, or merge them |
| Island | warning | A knot sits on a separate part of the face object (an eyeball inside it), so that part moves | Move the knot onto the face, or keep that part in its own object |
| Off face | warning | A curve crosses a hole | Draw it round the hole, or add a knot so it stays on the face |
| Crossing | warning | Two curves cross with no knot | Add a knot where they cross |
| Close | warning | Two curves run closer than a mesh edge | Move them apart, or join them at a knot |
| Open loop | warning | No closed loop encloses the net | Close an outer loop round the region |
| No twin | warning | A knot has no mirror twin | Symmetrize, or move it onto the mirror place |
| Detached | warning | The knots were drawn on another version of the mesh | Check where they land, or redraw them |

## What makes a good net

- **A closed outer loop** round the region the net moves. The face outside it stays still.
- **Lip loops and spokes:** a loop on the lip line, one on the edge of the mouth area, spokes between them.
- **Room:** knots at least 2 mesh edges apart, curves at least 1 edge apart.
- **Curves meet at knots.** Put a knot wherever two curves cross.
- **Lid loops one ring out** from the socket's rim.
- **Symmetric** where the face is.
