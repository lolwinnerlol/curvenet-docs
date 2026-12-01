# Overview for riggers

The curvenet is a **layer of the rig**, and a rig has **one net**, as it has one skeleton. You draw it on any mesh of the
character (the face, a shirt, the brows), and each mesh that has curves of its own gets its own bind.

Each knot becomes a hidden bone of the rig, in the "CN Data" bone collection. The face follows the curves through a
Geometry Nodes modifier named **Curvenet**, right after the Armature modifier.

## The workflow

1. [Draw](drawing.md) the net in the rig's Edit Mode with the Curvenet tool.
2. [Bind](binding.md) with {kbd}`Ctrl-P` > **With Curvenet**.
3. [Check](checking.md) the marks on the net, each mesh's state, and [Test Poses](test-poses.md).
4. Edit the net and bind again. Knots keep their names and keys.
5. Add [brows, lashes and other objects](other-objects.md) and [driven poses](driven-poses.md) if you need them.
6. [Hand the rig over](../pipeline/handing-over.md) and [export](../pipeline/export.md).

When something goes wrong, see [Troubleshooting](../help/troubleshooting.md).

## Before you start

- **The face has an Armature modifier** pointing at the rig (Auto-Rig Pro or your own). If it has none, that is fine:
  the first knot you draw gives it a "Curvenet Rig" Armature modifier that ties it to the rig and moves nothing.
- **Nothing that changes the vertex count sits above the Armature modifier** (Subdivision, Mirror, a Geometry Nodes
  modifier that generates geometry). The bind refuses such a stack and names the modifier: move it below the Armature,
  or apply it.
- **What a net may move is decided by the objects,** as with Automatic Weights. Keep the parts that must stay still
  (eyes, teeth, tongue) in objects of their own. Inside one object, a part moves only when a knot sits on it.
- **A face deformed by two rigs** (a body rig and a face rig): the net belongs to the rig whose Armature modifier is
  first on the face. Keep the face rig's Armature first while you draw and bind (see
  [Known issues](../help/known-issues.md#the-bind)).

## Where things are

| What | Where |
| --- | --- |
| Draw | The rig's Edit Mode, the **Curvenet** tool in the toolbar |
| What acts on the whole net | {menuselection}`Armature --> Curvenet` (Edit Mode) and {menuselection}`Pose --> Curvenet` (Pose Mode), and their right-click menus |
| The net's state, mesh by mesh | The first line of those two menus; it opens the **Meshes** menu |
| Each mesh's bind settings | The Curvenet tool's settings in the viewport header, or the sidebar's **Tool** tab |
| Bind and unbind | {kbd}`Ctrl-P` > **With Curvenet** and {kbd}`Alt-P` > **Clear Curvenet** in Object Mode |
| Colour, wire width, name and Hide of knots | {menuselection}`Properties --> Bone --> Curvenet Knot` |
| Export | {menuselection}`File --> Export --> Alembic for Curvenet` and **Universal Scene Description for Curvenet** |

Every command acts on the **active rig's net**: select the rig first.
