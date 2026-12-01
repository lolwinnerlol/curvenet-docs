# Test Poses

{menuselection}`Pose --> Curvenet --> Test Poses` tries the bound face on a set of knot poses and reports in one
sentence. Nothing in the scene changes: no channel, no key.

## The poses

Each knot moved half a mesh edge along its normal and along its curve, rolled 20 degrees and scaled 1.5; then every knot
out 2 mesh edges at once; then one seeded random pose of every knot (seed 7). The random pose is reported, never judged.

## The report

> Test Poses on Face: worst spike 1.2x (knot 5 normal), worst fold 9 degrees away from the curves (knot 12 roll): within
> the bars.

| Measure | What it is | The bar |
| --- | --- | --- |
| Spike | The largest vertex move over the largest knot move | 1.5 |
| Fold, one knot | How far the face a mesh edge away from the curves bends beyond its rest angle, in degrees | 15 |
| Fold, every knot out | The same, all knots moved out together | 35 |
| Fold, random pose | The same, on the random pose | None: a note above 90 |
| Moved part | How far a separate part of the face object (an eyeball, the teeth) moves for a knot's move | None: a note |
| Rest | The face must not move at rest | 0 |
| Mirror | How far a mirrored pose is from the mirrored face | A note above 20% |

- **"Within the bars"** means no gross failure: no broken number, nothing moves at rest, no spike and no fold on the
  judged poses. It does not grade a net. To compare two nets on one face, the lower spike and folds are the better net.
- When a bar is crossed, the sentence names the pose and what to do, for example: move the knot, add a knot where
  curves cross, or close a loop round it, then bind again.
- The knots it names are knot numbers. Test Poses marks nothing on the net.
- A crossing without a knot passes Test Poses. Only the check's Crossing warning names it.

:::{warning}
The bars were set on a stand-in test head and are not yet confirmed on production characters. A healthy face may cross
a bar, or a bad one pass. Always look at the face too.
:::
