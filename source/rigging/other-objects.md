# Brows, lashes and other objects

Objects that sit on the face (brows, lashes, a moustache, make-up cards) follow the knots through a **Curvenet Layer**
modifier of their own. Each keeps its own modifiers and weights; the knots' movement comes on top, as on the face.

## Add a layer

1. In Object Mode select the objects, then the rig **last**. If the face is not bound yet, select it too.
2. Press {kbd}`Ctrl-P` > **With Curvenet**.

Each object gets a **Curvenet Layer** modifier right after its Armature modifier. An object with no parent is parented to
the rig. The report says, per object, how many vertices follow the knots.

:::{figure} ../images/other-objects-brows.jpg
:alt: Pose Mode: the brow knots raised and selected, and the separate eyebrow objects raised with them.

The brows are separate objects with a Curvenet Layer. Raising the brow knots raises them with the face.
:::

## Remove a layer

Select the objects and press {kbd}`Alt-P` > **Clear Curvenet**.

## Good to know

- Every bind of the face rebuilds the layers of its objects. Unbind empties them.
- An object edited after the bind moves nothing until the next bind.
- A piece with no vertex near the face is reported and does not follow.
- Refused, each with what to do: a modifier before the layer that changes the vertex count; an object scaled unevenly;
  fewer than three vertices; a mesh shared with another object; a linked object.
- Small gaps between a brow and the face are possible where the brow is weighted differently from the face under it.
