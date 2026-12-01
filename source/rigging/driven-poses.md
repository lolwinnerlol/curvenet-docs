# Driven poses

A bone or a knot (the **control**) can pose other knots (the **driven knots**): push the eye knot down and the lids
close.

It is Blender's own **Action constraint** on each driven knot, so it plays in a shot, on a render farm and in a file with
no add-on.

## Record a pose

1. In the rig's Pose Mode, move the control away from rest ({kbd}`G` {kbd}`Z` on the eye knot, or rotate a brow bone).
2. Select the knots to drive and pose them ({kbd}`G`, {kbd}`R`, {kbd}`S`, their tangent handles too), then
   {kbd}`Shift-LMB` the **control last**, so it is active, as with Blender's Add Constraint (with Targets). A
   Shift-click on a bone keeps the knots selected.
3. Choose {menuselection}`Pose --> Curvenet --> Record Driven Pose` (also in {menuselection}`Pose --> Constraints` and the
   knot menu). Nothing moves: the pose is stored at the control's value and the knots' own channels go back to rest.
4. Move the control: the knots follow in a straight line from rest to the stored pose, and hold past it. The other
   direction does nothing until you store a pose there.

<!-- SCREENSHOT: Pose Mode, the eye knot pushed down, the lid knots selected and posed closed, and Pose > Curvenet with Record Driven Pose. images/driven-record.png -->

## In-betweens and options

- **In-betweens:** put the control at any value, pose the knots (they show the stored line there; your move goes on
  top), and Record again. The pose at that value is replaced or added. Recording twice at one value is recording once.
- **{kbd}`F9`:** **Channel** is Auto (the channel the control moved most since rest) or any of the nine. The control's
  value is always read, never typed.
- **X-Mirror** (Pose Options) on: Record writes both sides at once. It refuses a knot or a control with no twin, by name:
  turn X-Mirror off to record one side.
- **Several controls** on one knot add up (locations add, rotations turn, scales multiply). An animator's keys on a
  driven knot go on top; {kbd}`Alt-G` / {kbd}`Alt-R` / {kbd}`Alt-S` put it back on the driven pose.
- Each driven knot shows its constraint, "CN <control> <Channel>", in {menuselection}`Properties --> Bone Constraints`,
  editable as any.

## Clear a pose

**Clear Driven Pose:** select the driven knots, then the control. Its constraints and keys go ({kbd}`F9` **Only This
Value**: just the pose at the control's current value). With only knots selected, every driver of those knots goes.

## Refused

Nothing selected, no control, the control at rest, a knot that drives its own control, or a linked rig (record in the
rig's own file).

- A knot deleted in Edit Mode leaves every driver. A knot control deleted in Edit Mode takes its constraints with it.
- An ordinary control bone deleted in Edit Mode leaves its knots reading nothing.
  {menuselection}`Armature --> Curvenet --> Problems` lists them, and Clear Driven Pose is the fix.

Limits that are known are in [Known issues](../help/known-issues.md#driven-poses).
