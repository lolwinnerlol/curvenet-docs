# Binding

Binding attaches the net to the face. After it, moving a knot moves the face.

## Bind with Ctrl+P

1. In Object Mode select the face (and any brows or lashes), then the rig **last**.
2. Press {kbd}`Ctrl-P` and choose **With Curvenet**. The same entry is in {menuselection}`Object --> Parent`.

The face is bound, then the other selected objects get their layer, in one undo step. A face with no parent is parented
to the rig, keeping its place.

**Bind** is also in {menuselection}`Armature --> Curvenet` (Edit Mode) and {menuselection}`Pose --> Curvenet` (Pose Mode).

## Before you bind

- The face has an **Armature** modifier pointing at the rig, or was started from the Curvenet tool.
- Nothing that changes the vertex count (Subdivision, Mirror) sits above the Armature modifier. Move it below, or apply
  it.
- The rig is in **Pose Position**, not Rest Position.
- The face is visible in viewports and its collection is not excluded.

## Quick and slow binds

A quick bind (the last one took under 3 seconds, or the net has 40 knots or fewer) runs at once. A slow bind started
from the Bind menu runs in the background: the status bar shows its progress, and {kbd}`Esc` cancels it. The old bind
keeps playing until the new one is written.

When you leave the rig's Edit Mode after changing a net that was bound before:

| Case | What happens |
| --- | --- |
| The net did not change, or was never bound | Nothing |
| The bind is quick | It binds at once |
| The bind is slow and the net has an error | The bind is held back and a popup names the problem |
| The bind is slow and the net has no error | It binds in the background |

## The net's state

{menuselection}`Armature --> Curvenet` and {menuselection}`Pose --> Curvenet` start with the active net's name and state:

| State | Meaning |
| --- | --- |
| Bound: N knots | Ready to pose |
| Changed since Bind | The net or the mesh changed. The face plays the old bind until you bind again |
| Not bound | Not bound yet |
| Linked (...) | A linked character: bind in the character's own file |

## Bind settings

The Curvenet tool's settings (the tool header in the rig's Edit Mode, or the sidebar's **Tool** tab) hold the active
net's bind settings: **Binder**, **Pockets**, **Outer Edge** (and its **Width** when Soft), and **Bind Shape** when the
face has shape keys. The next bind reads them. The defaults suit most faces.

## Corrective Smooth

A new bind puts the Curvenet layer right after the Armature modifier. A Corrective Smooth below it smooths the knots'
deformation too, and softens their poses. To smooth only the bones' deformation, drag the Corrective Smooth above the
Curvenet layer.

## Rebind

Edit the net and bind again. Each knot carries an id, so a knot you move keeps its bone, its name and its keys.
If a rebind turns a knot's rest frame, it lists the knots concerned: keys on those knots in shots move them a little
differently.

## Unbind

Select the face and press {kbd}`Alt-P` > **Clear Curvenet**, or use **Unbind** in the Curvenet menus. The net stays
drawn.

## After a model update

Replace the face mesh, then bind again. The knots land where they were, names and keys kept.
