# Checking

## The marks on the net

The net is checked after every edit. A problem is marked on the net and named in the status bar.

- A **red** ring round a knot, or a thick red line along a curve, is an **error**. The bind refuses it. Only two kinds
  are errors: Same spot and Spacing.
- An **orange** ring or line is a **warning**. The net binds, but binds worse there, or does something you may not have
  meant.

| Check | Severity | What it means | What to do |
| --- | --- | --- | --- |
| Same spot | error | Two knots on one spot | Merge them ({kbd}`M`), or move one at least 2 mesh edges away |
| Spacing | error when very close, warning under 1 mesh edge | Knots too close: their drags do not reach the face | Move them at least 2 mesh edges apart, or merge them |
| Island | warning | A knot sits on a separate part of the face object (an eyeball inside it), so that part will move with the net; or a curve joins two parts | To keep that part still, move the knot onto the face, or keep the part in its own object |
| Off face | warning | A curve leaves the face across a hole (straight across an eye socket); the face cannot follow it there | Draw it round the hole, or add a knot so it stays on the face |
| Crossing | warning | Two curves cross with no knot where they cross | Add a knot at the crossing, or move one curve off the other |
| Close | warning | Two curves that share no knot run closer than a mesh edge | Move them a mesh edge apart, or join them at a knot |
| Open loop | warning | No closed loop encloses the net, or an open curve lies outside every closed loop | Close an outer loop round the region |
| No twin | warning | A knot has no mirror twin in a part of the net that is meant to be symmetric | Symmetrize, or move the knot or its twin onto the mirror place |
| Detached | warning | The knots were drawn on another version of the mesh (the mesh was edited after drawing) | The bind puts each back on the nearest place of the mesh: check where they land, or redraw them |
| Cross mesh | warning | A curve joins knots on two different meshes and moves neither | Draw a knot on each side of the seam, move a knot nearer, or join the meshes |

"Mesh edges" are measured on the mesh where the knots are, so a dense lip and a coarse cheek are each judged by their own
edges.

<!-- SCREENSHOT: a net on the stand-in head with a red ring (two knots too close) and an orange line (a crossing with no knot), and the status bar's sentence. images/checking-marks.png -->

:::{note}
If one check of a net takes longer than 0.2 seconds (1 second for the first), the check is turned off for that net
while you draw, and the console says so. Leaving Edit Mode and the bind still judge the net.
:::

## Problems

{menuselection}`Armature --> Curvenet --> Problems` lists every problem the check found, with its knots. Click a row to
frame it in the view.

## The net's state

{menuselection}`Armature --> Curvenet` and {menuselection}`Pose --> Curvenet` start with the net line, for example
"Curvenet: 110 knots on 3 meshes", and, for each mesh that is not up to date, a line such as "Shirt: Changed since Bind".

| State | Meaning |
| --- | --- |
| **Bound: N knots** | Bound and up to date |
| **Changed since Bind** | The mesh's part of the net, or the mesh, changed since the bind. It plays the old bind until you bind it again |
| **Not bound** | Not bound yet |
| **Linked (...)** | A linked character: bind in the character's own file |

Click the net line to open **Meshes**: one row per mesh with its state. A row binds that mesh.

A rig whose knots have no face in the scene (a shot that links only the armature) reads "Curvenet: N knots, no face in
this scene".

## The diagnostic report

The bind's issues are marked on the net, not listed in the interface. **Copy Diagnostic Report** copies a report of the
net, its binds and every issue, to paste into a bug report with the file.

<!-- OWNER: where Copy Diagnostic Report lives in the beta build. -->

| Line in the report | What to do |
| --- | --- |
| "<knot> reaches only N% of its drag" | Space the knots there at least 2 mesh edges apart |
| "Curve N is not cut at N% along it" | The cut could not follow the curve there: often a knot on another part of the mesh, or a split seam |
| "Curves N and M are only N of an edge apart: a knot move there is amplified Nx" | Move the curves apart, or join them at a knot |
| "The band binder was used: ..." | The Cut binder refused the net (the reason follows) and the Band binder made this bind |
| "<modifier> is above the Curvenet layer" | {menuselection}`Pose --> Curvenet --> Fix Order` |
| "N knot bone(s) are missing: bind again" | Bind again |
| "A deep pocket behind a closed curve is held: only N rings inside it move" | Expected for a mouth bag. Set **Pockets** to **Patch** to turn the rule off |
| "Bound by a newer add-on (vX)" | Update the add-on before you bind or edit this face |
