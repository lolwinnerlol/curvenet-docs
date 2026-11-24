# Installation

## Requirements

- **Blender 5.1 or later.** Curvenet is tested on Blender 5.1 and 5.2.
- **A character with an armature.** Auto-Rig Pro, Rigify or your own rig all work.
- **A face mesh** deformed by that armature, or any mesh you want to rig.

## Install

Riggers and animators install the same zip.

1. Open {menuselection}`Edit --> Preferences --> Get Extensions`.
2. Open the drop-down menu at the top right and choose **Install from Disk...**.
3. Pick the Curvenet zip you downloaded. Leave it zipped.
4. Make sure Curvenet is ticked in the list.

<!-- SCREENSHOT: Preferences > Get Extensions with Curvenet installed and ticked. images/install-prefs.png -->

## Where to find it

Curvenet adds no panel of its own. It lives in Blender's own places:

| Place | What is there |
| --- | --- |
| The Edit Mode toolbar of the rig | The **Curvenet** tool, to draw knots and curves |
| {menuselection}`Armature --> Curvenet` (Edit Mode) | New Net, Snap to Hole Edge, Symmetrize, Merge Knots, Bind, Unbind |
| {menuselection}`Pose --> Curvenet` (Pose Mode) | Test Poses, Knot Paths, Rename by Position, Knot Color, Bake to Shape Keys |
| {kbd}`Ctrl-P` and {kbd}`Alt-P` in Object Mode | **With Curvenet** binds; **Clear Curvenet** unbinds |
| {menuselection}`Overlays --> Bones --> Curvenet` | Show or hide one character's knots |
| {menuselection}`File --> Export` | Alembic and USD for Curvenet |

## Update

Install the new zip the same way. Your bound characters keep their nets, knots and keys.

## Uninstall

Untick or remove Curvenet in {menuselection}`Edit --> Preferences --> Get Extensions`. Files keep playing: the face's
deformation is saved in the file and needs no add-on.
