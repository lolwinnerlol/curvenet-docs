# FAQ

## Does the render farm need Curvenet installed?

No. The face's deformation is a Geometry Nodes modifier saved in the file. A machine without the add-on plays and renders
the face the same.

## Do animators need it installed?

Yes, to click knots. Without the add-on the face still plays, but knots cannot be selected. Riggers and animators install
the same zip.

## Does it work with Auto-Rig Pro or Rigify?

Yes. Curvenet works on any rig with an armature, and a face with an Armature modifier. Bones that already move the face
(the jaw, lip controls) keep working: the curvenet works on top of them.

## Can I use it for arms, legs or fine wrinkles?

It is not made for them. Curvenet is for broad face shapes: lips, cheeks, lids and brows.

## How many nets can a rig have?

One, as it has one skeleton. You can draw it on several meshes (the face, a shirt, the brows), and each mesh binds its
own part. In a scene with several characters, each rig has its own net.

## How do I delete a whole net?

In the rig's Edit Mode, with the Curvenet tool, press {kbd}`A` then {kbd}`X`. To unbind but keep the net, use
{kbd}`Alt-P` > **Clear Curvenet** or **Unbind**.

## Why does the eyeball move with the lid?

The eyeball is in the same object as the face, and a knot sits on it. Move the knot onto the face (Snap to Hole Edge,
Rings 1), or keep the eyeball in its own object, then bind again. See [Before you start](../rigging/overview.md#before-you-start).

## Do I lose my keys when I edit the net?

No. Each knot carries an id, so a rebind keeps its bone, name and keys, even when you move it far. If a rebind turns a
knot's rest frame, keys in shots on that knot move it a little differently; the bind lists those knots.

## Why can I not see the knots?

Check that the rig is visible, that Overlays and {menuselection}`Overlays --> Bones` are on, that
{menuselection}`Overlays --> Bones --> Curvenet` is ticked, and that the view does not filter out armatures. Knots do not
show over a face in Edit Mode or Sculpt Mode.

## Can I send the face to Unreal or Houdini?

Yes, with {menuselection}`File --> Export --> Alembic for Curvenet` (Unreal as a Geometry Cache) or
**Universal Scene Description for Curvenet** (Houdini). FBX does not work: see [Export](../pipeline/export.md).

## How long does a bind take?

A small net (40 knots or fewer) takes a few seconds. A full face can take half a minute to a minute. A slow bind runs in
the background when you leave Edit Mode: keep working, and {kbd}`Esc` cancels it
([In the background](../rigging/binding.md#in-the-background)).

## Can I use Corrective Smooth with it?

Yes. Put it above the **Curvenet** modifier to smooth only the bones' deformation, or below to smooth everything
([Corrective Smooth](../rigging/binding.md#corrective-smooth)).

## Why is the interface in English?

The menu names match Blender's English interface, so {kbd}`F3` search, this manual and English forums all use the same
words. The Thai manual writes every menu as Blender shows it.

## How do I report a problem?

See [Reporting a bug](troubleshooting.md#reporting-a-bug).
