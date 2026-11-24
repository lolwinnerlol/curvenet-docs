# Known issues

These are known, and kept as they are in this version.

**A pop when a key leaves rest beside a posed knot.**
: With one knot posed, its neighbour leaving exact rest by any amount (the first frame of a key, an NLA blend) jumps the
  face by 10 to 36% of the posed knot's move.

**A pop on a big pose near a sharp corner.**
: Where two curves meet at a narrow angle, a large move can flip the corner and jump the face. Avoid narrow corners, or
  add a knot to widen them.

**A short falloff beside an open curve.**
: A brow or cheek line that is not inside a closed loop falls off over 1 to 2 mesh edges once another region has a closed
  loop. A crease can show there. Close a loop round it.

**A failed rebind is not rolled back.**
: If a rebind fails after it started writing, press {kbd}`Ctrl-Z` to get the previous bind back.

**Auto Keying with knots and bones together.**
: An undo followed by a redo can lose the keys Auto Keying put on knots that followed a bone transform.

**Speed on dense faces.**
: Binding a large net on a dense face takes time and memory. Measured: 216 knots on 14,641 vertices took 56 seconds and
  3 GB to bind.

**Tested platforms.**
: Windows, on Blender 5.1 and 5.2. macOS and Linux have not been tested in a window yet.
