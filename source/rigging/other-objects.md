# Brows, lashes and other objects

Objects that sit on the face (brows, lashes, a moustache, make-up cards) follow the knots through a **Curvenet Layer**
modifier of their own. Each keeps its own modifiers and weights; the knots' movement comes on top, as on the face.

While playing, an object reads no other object: it plays with the face hidden or deleted.

## Add a layer

1. In Object Mode select the objects, then the rig **last** (the rig must be the active object). If the net is not bound
   yet, select the meshes it is drawn on too: With Curvenet binds them first.
2. Press {kbd}`Ctrl-P` > **With Curvenet**. The same entry is in {menuselection}`Object --> Parent`. On a rig with no
   net, or with no object selected besides it, {kbd}`Ctrl-P` is Blender's own.
3. Each object gets a **Curvenet Layer** modifier right after its last modifier that moves vertices (its Armature), or
   first when it has none. An object with no parent is parented to the rig, keeping its place.
4. Read the report. Per object it says how many vertices follow the knots, and names any piece with no vertex near the
   face.

An object copies its numbers from the bound mesh nearest it, so a shirt's buttons follow the shirt and a head's brows
follow the head.

:::{figure} ../images/other-objects-brows.jpg
:alt: Pose Mode: the brow knots raised and selected, and the separate eyebrow objects raised with them.

The brows are separate objects with a Curvenet Layer. Raising the brow knots raises them with the face.
:::

## A mesh that lies on another

Brows on a head, lashes on a lid: bind them with {kbd}`Ctrl-P` > **With Curvenet** and they move with the mesh
underneath, and still follow knots of their own where they have them.

- A curve moves every bound mesh it lies on: a brow knot moves the brow and the skin under it; a forehead knot carries
  the brow.
- **Distance** and **Follow Smoothing** in the mesh's [bind settings](binding.md#bind-settings) set what counts as on
  this mesh, and how smoothly it follows.
- A mesh with nothing near it binds exactly as before.

## Remove a layer

Select the objects and press {kbd}`Alt-P` > **Clear Curvenet**, or choose
{menuselection}`Object --> Parent --> Clear Curvenet Layer`. Nothing else on the objects changes.

There is no list of the objects with a layer: an object's layer is its "Curvenet Layer" modifier.

## Good to know

- Every bind rebuilds the layers of the objects in the same step. Unbind empties them. A knot renamed carries into the
  layers.
- An object whose mesh is edited after the bind moves nothing until the next Bind or {kbd}`Ctrl-P`.
- A piece farther than 2 face edges from the face does not follow; the report names it.
- Refused, each with what to do: a modifier before the layer that changes the vertex count (apply it); an object scaled
  unevenly (apply its scale); fewer than three vertices; a mesh shared with another object
  ({menuselection}`Object --> Relations --> Make Single User`); a linked object (open its own file).
- Small gaps between a brow and the face are possible where the brow is weighted differently from the face under it.
- Binding still needs the face. With the face not in the scene, the objects play their keys and the knots are drawn from
  the rig's bones.
