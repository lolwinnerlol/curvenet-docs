# Binding

Binding attaches the net to the face. After it, moving a knot moves the face.

## Bind with Ctrl+P

1. In Object Mode select the face (and any brows or lashes), then the rig **last**.
2. Press {kbd}`Ctrl-P` and choose **With Curvenet**. The same entry is in {menuselection}`Object --> Parent`.

Each selected mesh that has knots is bound first. Every other selected object then gets a layer of its own and follows
the bound mesh nearest it ([Brows, lashes and other objects](other-objects.md)). It is all one undo step.

- A mesh with no parent is parented to the rig, keeping its place.
- A bind that takes long holds Blender until it is done, as With Automatic Weights does.
- {kbd}`Alt-P` > **Clear Curvenet** undoes it: the selected meshes are unbound (the net, its bones and keys stay) and the
  other objects lose their layer.

## Bind from the menus

**Bind** is also in {menuselection}`Armature --> Curvenet` (Edit Mode) and {menuselection}`Pose --> Curvenet` (Pose
Mode).

- **Each mesh binds its own part of the net:** the curves whose two knots are both on it.
- **Bind** binds every mesh that has curves and is not up to date. A mesh with knots but no curve of its own has nothing
  to bind; the report says so.
- A row of the **Meshes** menu (the first line of the Curvenet menus) binds that one mesh.
- **Unbind** unbinds every bound mesh. The net stays drawn.
- A quick bind (the mesh's last bind took under 3 seconds, or it has 40 knots or fewer) runs at once. A slow one runs
  [in the background](#in-the-background).
- A refused bind changes nothing and says what to fix.

## Leaving Edit Mode

Once a mesh has been bound, leaving the rig's Edit Mode ({kbd}`Tab`, or {kbd}`Ctrl-Tab` to Pose Mode) decides for you,
mesh by mesh:

| Case | What happens |
| --- | --- |
| The mesh's part of the net did not change, or the mesh was never bound | Nothing is bound for that mesh. A first bind is yours to press: Bind or {kbd}`Ctrl-P` |
| The bind is quick | It binds at once, as Bind does |
| The bind is slow and the net has an **error** | The bind is held back. A popup "Curvenet not bound" names the first problem, and the old bind keeps playing. Fix the net, or bind anyway with {menuselection}`Armature --> Curvenet --> Bind` |
| The bind is slow and the net has no error | It binds in the background: the status bar reads "Binding Mouth: <stage>, Esc to cancel", with a progress bar |

## In the background

Keep working while it binds. The old bind plays until the new one is written.

- {kbd}`Esc` cancels it. Nothing is written and the old bind stays.
- It writes only when nothing is in Edit Mode and no move or box, circle or lasso select is running. Until then the
  status bar reads "solved: leave Edit Mode to write it".
- If the net or the face changes while it solves, nothing is written and it says "bind again".
- One background bind runs at a time. A second one for another mesh is refused; Bind pressed again for the same mesh
  takes the running one over.
- **Unbind** while a bind of the same mesh runs cancels that bind first, then unbinds.
- The finished bind is one undo step, "Curvenet: Bind".

<!-- SCREENSHOT: the status bar reading "Binding ...: Esc to cancel" with its progress bar. images/binding-background.png -->

## Bind settings

The Curvenet tool's settings (the tool header in the rig's Edit Mode, or the sidebar's **Tool** tab) hold the bind
settings of the active knot's mesh, under **Bind Settings of <mesh>**. Each mesh has its own, so the face and the shirt
can differ. The next bind of that mesh reads them; the defaults suit most faces.

| Setting | What it does |
| --- | --- |
| **Binder** | How the bind is made: **Auto**, **Cut** or **Band** |
| **Pockets** | A deep pocket behind a closed curve (a mouth bag) is held, so only a few rings inside it move. **Patch** turns the rule off |
| **Outer Edge** | How the region the net moves ends at its edge: hard or soft |
| **Width** | How wide the soft edge is, when Outer Edge is Soft |
| **Bind Shape** | Which shape the bind reads, when the mesh has shape keys |
| **Distance** | How near a knot of another mesh, or another mesh, must be to count as on this one. 0 is automatic: half the mesh's mean edge |
| **Follow Smoothing** | How smoothly this mesh follows the mesh it lies on. 0 is automatic: its own mean edge |

<!-- OWNER: check the wording of Binder (Auto, Cut, Band), Pockets and Outer Edge. -->

## Corrective Smooth

A new bind puts the Curvenet layer right after the rig's Armature modifier, so a Corrective Smooth below the Armature
ends up below the layer and smooths the bones' and the knots' deformation together.

- To smooth only the bones' deformation, drag the Corrective Smooth above the **Curvenet** modifier. Either order stays
  through every bind.
- Below the layer, it also softens the knots' own poses (measured with the defaults on a test head: up to 62% of a lip
  corner knot's move), and the knot dots can hover above the face on a strong pose. Lower its Factor or Repeat if the
  poses read too soft.
- Test Poses measures the layer only, not the smoothing.

## Rebind

- {kbd}`Tab` in, edit, {kbd}`Tab` out. Each knot carries an id: a rebind matches knots by id first, then by position,
  so a knot you move, even far, keeps its bone, its name and its keys.
- A name given with {kbd}`F2` in Edit Mode is taken at the next bind.
- A rebind that turns a knot's rest frame lists the knots it turned: keys made in shots on those knots now move them a
  little differently. Check those shots.
- **Changed since Bind** is per mesh: a knot added on the shirt leaves the face Bound. A mesh not bound again keeps
  playing its old bind.

## When the bind refuses

Refused before anything is written:

- The rig is in **Rest Position**. Switch it to Pose Position.
- The face is disabled in viewports, or the rig's or the face's collection is excluded.
- A modifier that changes the vertex count sits above the Armature modifier.
- Knots are too close (the **Same spot** or **Spacing** error).

The bind's report adds a sentence when the mesh is not in a collection with the rig: a shot that links the rig's
collection would get the knots but not the mesh. Put both under one collection.
