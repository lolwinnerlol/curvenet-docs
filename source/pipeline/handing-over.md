# Handing over the rig

## Tidy the knots

- **Names:** {menuselection}`Pose --> Names --> Rename Knots by Position` names the knots by where they are, such as
  "Upper 2.L" or "Corner.R", counted from the centre outwards, after the mesh's name.
- **The Curvenet Knot box** ({menuselection}`Properties --> Bone`, when the active bone is a knot's bone): **Bone Color**
  (Blender's palette row, and the three custom colours when Custom), **Wire Width**, the knot's name and **Hide**.
  - A change applies to every selected knot; the name applies to the active knot only.
  - Each change is one undo step.
  - Blender's own Alt-edit and Copy to Selected on other panels skip knots (their bones are in the hidden "CN Data"
    collection), so use this box.
  - The knot type is not in it: it belongs to the net, set in Edit Mode with {kbd}`V`.

## Before the rig goes out

- **Look at Meshes:** every mesh reads **Bound**, none **Changed since Bind**, and
  {menuselection}`Armature --> Curvenet --> Problems` is empty.
- **Save, reopen, scrub:** the face plays the same on every frame. The layer is in the file; no add-on is needed to play
  it.
- **Keep the rig and its meshes under one collection,** so a shot that links the character's collection gets the knots
  and the face.
- **After a model update:** the replaced mesh reads **Changed since Bind**. Bind again: the knots land where they were,
  names and keys kept.

See [Linked characters](linked-characters.md) for what works in a shot, and [Export](export.md) for Houdini and Unreal.
