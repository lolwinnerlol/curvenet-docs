# Your first face

In about 20 minutes you draw a net on a face, bind it, and pose the face by moving its knots.

<!-- VIDEO: this tutorial, start to finish.
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/VIDEO_ID" allowfullscreen></iframe></div>
-->

:::{note}
Keep the parts that must not move (eyeballs, teeth, tongue) as separate objects. A part inside the face object moves
when a knot sits on it, the same rule as Blender's automatic weights.
:::

## Step 1: Draw a mouth net

You draw in the **rig's** Edit Mode, not the face's. The face does not need to be parented to the rig first.

1. Select the rig and press {kbd}`Tab` to enter its Edit Mode.
2. Turn on **X-Axis Mirror** in the header, so each knot gets a twin on the other side.
3. Pick the **Curvenet** tool in the toolbar.
4. {kbd}`Ctrl-LMB` on the face. The net is made, with its first knot.
5. Keep Ctrl-clicking along the lip line. Each click adds a knot and a curve to it.
6. Click the first knot to close the loop. {kbd}`Return`, {kbd}`Esc` or a right click ends an open chain.
7. Draw a second, larger loop round the whole mouth area.
8. Join the two loops with short curves (spokes) at the corners and the middles: click a knot, then Ctrl-click toward
   the other loop.

The face now has a mouth net: a lip loop, an outer loop, and spokes between them. Draw loops round the eyes and brows
the same way.

:::{figure} ../images/first-face-net.jpg
:alt: The rig's Edit Mode with the Curvenet tool: a net of yellow curves and grey knots on the mouth, lids and brows, and the light blue centre line.

A finished net in the rig's Edit Mode. The light blue line is the centre line, where X-Axis Mirror meets.
:::

:::{tip}
A green disc marks the knot under the cursor. A click within 20 pixels of a knot joins that knot instead of adding a new
one beside it.
:::

## Step 2: Read the marks

The net is checked after every edit, and a problem is named in the status bar.

- **Red** ring or line: an error. The bind refuses it. Two knots sit on one spot, or too close: merge them
  ({kbd}`M`), or move one at least 2 mesh edges away.
- **Orange** ring or line: a warning. The net binds, but worse there. The status bar says what to do.

Every mark is listed in [Checking](../rigging/checking.md).

## Step 3: Bind

You bind the way you parent a mesh with Automatic Weights.

1. Press {kbd}`Tab` to go back to Object Mode.
2. Select the face. Also select any brows or lashes that sit on it.
3. {kbd}`Shift-LMB` the rig **last**, so it is the active object.
4. Press {kbd}`Ctrl-P` and choose **With Curvenet**.

:::{figure} ../images/first-face-ctrl-p.jpg
:alt: The Set Parent To menu opened with Ctrl+P, with With Curvenet as its last entry.

{kbd}`Ctrl-P` with the face selected and the rig active. **With Curvenet** is the last entry.
:::

The face is bound first. Each other selected object then gets a **Curvenet Layer** modifier and follows the knots too.
It is one undo step. A large net can hold Blender for a few seconds, as With Automatic Weights does.

To check, open {menuselection}`Pose --> Curvenet`. Its first line gives the number of knots and the state of each mesh.

## Step 4: Pose and key

1. With the rig selected, press {kbd}`Ctrl-Tab` to enter Pose Mode. The knots show as dots on the face.
2. Click a knot on the lip corner.
3. Press {kbd}`G` and move the mouse. The face follows. Click to confirm.
4. Press {kbd}`I` to key it.

:::{figure} ../images/first-face-pose.jpg
:alt: Pose Mode: both mouth corner knots raised into a smile, one of them selected with its transform gizmo and tangent handles.

Both mouth corners raised. The selected knots show their tangent handles in yellow.
:::

The key is an ordinary pose-bone key in the rig's action. It shows in the Dope Sheet and the Graph Editor.

## Step 5: Check the bind

In Pose Mode choose {menuselection}`Pose --> Curvenet --> Test Poses`. It tries the face on a set of knot poses and
reports in one sentence. "Within the bars" means no gross failure was found. Nothing in the scene changes.

## Step 6: Change the net and bind again

1. Select the rig, press {kbd}`Tab`, and move or add knots.
2. Press {kbd}`Tab` to leave. Curvenet binds again for you: a small net at once, a large one in the background with a
   progress bar in the status bar ([Binding](../rigging/binding.md#leaving-edit-mode)).

Each knot keeps its bone, its name and its keys through a rebind, even when you moved it far.

## Undo it all

Select the face and press {kbd}`Alt-P` > **Clear Curvenet**. The face is unbound and the net stays drawn, ready for the
next bind.

## Next steps

- [Drawing](../rigging/drawing.md): every key of the Curvenet tool, lids, mirror.
- [Posing](../animation/posing.md): what an animator can do with knots.
- [Export](../pipeline/export.md): sending the face to Houdini or Unreal.
