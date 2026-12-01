# Installation

## Requirements

- **Blender 5.1.** This beta is tested on Blender 5.1.
- **A character with an armature.** Auto-Rig Pro, Rigify or your own rig all work.
- **A face mesh** deformed by that armature, or any mesh you want to rig.

Riggers and animators install the same zip.

## Install

1. Open {menuselection}`Edit --> Preferences --> Get Extensions`.
2. Open the drop-down menu at the top right and choose **Install from Disk...**.
3. Pick the Curvenet zip you were sent. Leave it zipped.
4. Make sure Curvenet is ticked in the list.

You can also drag the zip onto Blender's window and confirm.

<!-- SCREENSHOT: Preferences > Get Extensions with Curvenet installed and ticked. images/install-prefs.png -->

## Where to find it

Curvenet adds no panel of its own. It lives in Blender's own places:

| Place | What is there |
| --- | --- |
| The toolbar in the rig's Edit Mode | The **Curvenet** tool, to draw knots and curves |
| {menuselection}`Armature --> Curvenet` (the rig's Edit Mode) | Draw Curvenet, Knot Type, Merge Knots, Symmetrize Curvenet, Snap to Hole Edge, Bind, Unbind, Problems |
| {menuselection}`Pose --> Curvenet` (Pose Mode) | Test Poses, Bake to Shape Keys, Record and Clear Driven Pose, Bind, Unbind |
| {kbd}`Ctrl-P` and {kbd}`Alt-P` in Object Mode | **With Curvenet** binds; **Clear Curvenet** unbinds |
| {menuselection}`Overlays --> Bones --> Curvenet` | Show or hide one character's knots |
| {menuselection}`Properties --> Bone` | The **Curvenet Knot** box: colour, wire width, name and Hide of the selected knots |
| {menuselection}`File --> Export` | **Alembic for Curvenet** and **Universal Scene Description for Curvenet** |

Every menu entry is listed in [Menus](../reference/menus.md).

## Update

Install the new zip the same way. Your bound characters keep their nets, knots and keys.

:::{tip}
If a new version changes how the bind is made, each bound mesh reads **Changed since Bind** once. It keeps playing as
before until you bind it again, and a rebind keeps every knot's name and keys.
:::

## Uninstall

Untick or remove Curvenet in {menuselection}`Edit --> Preferences --> Get Extensions`. Files keep playing: the face's
deformation is saved in the file and needs no add-on. Without the add-on you cannot click knots, draw or bind.
