# Known issues

These are known and not fixed in the 0.9.0 beta, with what you see and what to do. If you meet a problem that is not
here, see [Reporting a bug](troubleshooting.md#reporting-a-bug).

## The face as it moves

The face's deformation in this version is approved as it is. A fix to any of these would change every bind, so they are
kept for now. If a shot shows one, tell the rigger which shot and frame.

**A pop when a key leaves rest beside a posed knot.**
: With one knot posed, its neighbour leaving exact rest by any amount (the first frame of a key, an NLA blend, a pasted
  pose with rounding noise) jumps the face by 10 to 36% of the posed knot's move.

**A pop on a big pose near a narrow corner.**
: Where two curves meet at a narrow angle, a large move can flip the corner and jump the face. It can happen on a short
  curve too (an inner eye corner), from a knot move of about 40% of the curve's length. Keep corners wide when you draw.

**A short falloff beside an open curve.**
: A brow or cheek line that is not inside a closed loop falls off over 1 to 2 mesh edges once another region (the mouth)
  has a closed loop. A crease can show there. The check names such a curve (Open loop): draw it inside a closed loop.

## The bind

**A face that a body rig deforms before a face rig.**
: Before the first bind, the net belongs to the rig whose Armature modifier is first on the face. With the body rig first,
  the net lists under the body rig. Keep the face rig's Armature first while you draw and bind, or draw in the body rig's
  Edit Mode. Once bound, the order no longer matters.

**A failed rebind is not rolled back.**
: The common causes (Rest Position, a hidden face, an excluded collection) are refused before anything is written. If a
  rebind fails after it started writing, press {kbd}`Ctrl-Z` to get the previous bind back.

**Test Poses' bars were set on a test head.**
: A healthy production face may cross a bar, or a bad one pass. Always look at the face too.

**What the checks do not catch.**
: A crossing without a knot binds and passes Test Poses (only the Crossing warning names it). A shallow corner, under about
  25 degrees, is not flagged. A spoke missing on one side is not flagged: compare both sides by eye.

**Soft Outer Edge on a very dense face.**
: It needs a lot of memory: 8.7 GB was measured on a 60,000-vertex face.

## Several meshes in one net

**A curve between two meshes deforms nothing.**
: A curve whose two knots are on two meshes (a jaw line from the head onto a separate neck) is drawn and its knots are
  posable, but it moves neither mesh (the Cross mesh warning). Draw a knot on each side of the seam, or join the meshes.

**A knot does not move from one mesh to another.**
: {kbd}`G` keeps a knot on its own mesh, and a knot whose mesh was deleted stays where it was drawn (Detached) until you
  delete it. To move a knot to another mesh, delete it and draw it there; its keys go with its bone.

**Bone collections in the rig's Edit Mode.**
: {kbd}`M` / {kbd}`Shift-M` on knots, hiding a bone collection, and a new knot taking the active collection do not work in
  the rig's Edit Mode. Do it in Pose Mode.

**A mesh edited after drawing.**
: Its knots read Detached. The bind puts each back on the nearest place of the mesh: check where they land.

**A proposal does not load onto a mesh that already has knots.**
: Load it in a copy of the file, or delete those knots first.

## Brows, lashes and other objects

- Small gaps are possible between a brow and the face where the brow is weighted differently from the face under it.
- Two objects at the same place do not move identically to the last decimal.
- A piece farther than 2 face edges from the face does not follow; {kbd}`Ctrl-P` reports it.
- An object whose mesh is edited after the bind moves nothing until the next Bind or {kbd}`Ctrl-P`.

## Driven poses

- {kbd}`R` or {kbd}`S` on a knot that a driver turns reads its frame at rest, so the turn is a little off when the driven
  pose turns the knot a lot. {kbd}`G` is exact.
- A renamed control keeps its old name in the Action's name. The constraint, its target and the keys follow; only the name
  is cosmetic.
- Clear Driven Pose does not mirror: with X-Mirror on it clears the selected knots only.
- A knot added to a control's poses later has keys only at rest and at the value it was recorded at, so between other
  stored poses it follows a straight line.

## Posing and shots

**Auto Keying with knots and bones together.**
: The keys Auto Keying puts on knots that followed a bone transform are made after Blender's undo step, so an undo
  followed by a redo can lose them. Key with {kbd}`I` after the move, or check the keys after an undo and redo.

**Non-uniform scale with bones.**
: Knots that follow a bone's scale are exact for a uniform scale and approximate for any other. Scale the knots on their
  own when it must be exact.

**Alt-edit and Copy to Selected skip knots.**
: On Blender's own panels they change the bones and not the knots. Use the **Curvenet Knot** box in
  {menuselection}`Properties --> Bone`.

**Rotate with X-Mirror and a shared pivot.**
: With any Pivot Point but Individual Origins, the mirrored side was reported to turn about the wrong pivot. Whether this
  version cures it is not confirmed yet.

**Keys after a rig update.**
: A rebind that turns a knot's rest frame rewrites the rig file's own keys, not keys in shots or in NLA strips. Re-key
  those knots in the shots the bind names.

**Keys that no longer drive anything.**
: A shot whose rig lost a keyed knot names those keys when it opens, in the system console only.

**Knot Paths on a linked character** work for the session but are not saved with the shot.

**A second window** shows the knots but cannot use them.

**The pose library.**
: Applying a pose shows Blender's own result for a moment first; a blend drag moves the knots only when you let go;
  **Modify Pose Asset** skips knots; and a pose asset made before a knot was renamed skips that knot.

**Tiny moves read as rest.**
: A knot channel within about 2e-5 (rig units) of rest reads as rest. Baking with Visual Keying can write rounding noise
  into knots nobody touched, which then pops their neighbours (the first issue above). Bake with Visual Keying off for the
  knot bones (the "CN Data" collection).

**Constraints on knots.**
: Constrain knots in Local Space. A constraint in World or Pose space means something else once the knot bone has its
  rest place and parent.

## Speed

- **Binding a full face takes time.** Measured: a full face of 86 knots took about 46 seconds; 216 knots on 14,641
  vertices took 56 seconds and 3 GB. A slow bind runs in the background but is not shorter.
- **Every frame:** the layer of a full face (216 knots) costs about 11 milliseconds per frame.
- A mesh that carries several groups of curves binds slower, by about the square of its curves.

## Platforms

Tested on Windows with Blender 5.1. macOS and Linux have not been tested in a window yet.
