# Linked characters

In a shot, the character is linked and overridden. Its meshes read **Linked (...)**, and the knots key there like
bones.

| Works in a shot | Belongs to the character's own file |
| --- | --- |
| Selecting, posing and keying knots | Drawing the net |
| Mirror, copy and paste, the pose library | Bind and Unbind |
| Hide ({kbd}`H`) and Knot Color, kept by the shot's override | Renaming knots |
| The Curvenet overlay checkbox | Recording driven poses |

- **Renaming knots is refused** ({kbd}`F2`, Batch Rename, Rename by Position), with the reason: a name belongs to the
  rig's file, and a rename in a shot would orphan the shot's keys after a reload.
- Bind, Unbind, Fix Order and drawing are greyed or refused, with the reason.
- Moving knots to a bone collection lasts for the session only (Blender keeps no change to linked bones).
- The Curvenet Knot box in the Bone tab is disabled and says so.
- **Keys on a linked action** are skipped, with a warning that says what to do: make the action local in the Action
  editor, or start a new action.
- **Knot Paths** works for the session but is not saved with the shot.
- A file opened on a machine without the add-on (a render farm) plays the face the same; the knots cannot be clicked
  there.

## When the rigger updates the rig

A rebind that turns a knot's rest frame changes what keys made before on that knot mean: it moves a little differently.
The rig file's own keys are rewritten; a shot's keys are not. The rigger's bind lists the knots concerned: check the shots
that key them.

When the rigger renames knots, {menuselection}`Pose --> Curvenet --> Repair Curvenet Keys` (shown on a linked rig only)
moves the shot's keys onto the new names.

## A shot that links only the armature

Linking only the rig object ({menuselection}`File --> Link --> Object`), not the character's collection, still brings the
knots, because they are bones. They are drawn, posed and keyed from the bones and deform nothing, as a linked bare
armature does.

- The net line reads "Curvenet: N knots, no face in this scene".
- **Test Poses** and **Bake to Shape Keys** are greyed and say why.
- To get the face too, link the character's collection (the rig and its face). The knots then sit on the face, and
  nothing jumps.

## Knots without the face

With the face hidden (the monitor icon off) or in an excluded collection, the knots are still drawn and can be picked in
Pose Mode, at their bones. A bone follows one parent while the face follows a blend, so with the face hidden the knots
sit close to, not exactly at, their place on the face. Keys and poses act as always, and objects with a Curvenet Layer
still follow.
