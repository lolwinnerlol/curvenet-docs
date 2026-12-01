# Export

The face leaves Blender as its final points on every frame. Alembic and USD carry that; FBX does not.

| Entry | Settings it fills in | For |
| --- | --- | --- |
| {menuselection}`File --> Export --> Alembic for Curvenet (.abc)` | Render evaluation; the scene's frame range | Houdini; Unreal as a Geometry Cache |
| {menuselection}`File --> Export --> Universal Scene Description for Curvenet (.usd*)` | Render evaluation; animation on; Armatures off; Shape Keys off | Houdini (Solaris) |

Each opens Blender's own export dialog with those settings filled in. Change anything else you like. Before the dialog,
a message lists any face whose bind changed, whose knot bones are missing or whose layer is in the wrong place, with
**Export Anyway**.

:::{warning}
With Blender's plain USD export, keep **Armatures** and **Shape Keys** off. With Armatures on, the face is written as a
skin on a skeleton and the Curvenet layer is lost. With Shape Keys on, blend shapes are written instead of the final
points.
:::

## FBX

FBX cannot carry the layer. {menuselection}`Pose --> Curvenet --> Bake to Shape Keys` makes a copy of the face, and of
every object with a Curvenet Layer, with one shape key per frame (each named `<object>_baked`) for tools that need it.
With Blender's FBX defaults the baked animation is lost, so FBX is not a supported route.

## Render farms

The layer is Geometry Nodes, saved in the file. A machine without the add-on plays and renders the face the same.
