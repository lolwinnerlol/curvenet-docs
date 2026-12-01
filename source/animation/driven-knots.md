# Driven knots

Some knots follow a control the rigger set up: push the eye knot down and the lids close.

- **Key the control, not the lids.**
- You can still move and key a driven knot: your move goes on top of the driven pose, at every value of the control.
- {kbd}`Alt-G` / {kbd}`Alt-R` / {kbd}`Alt-S` put a driven knot back on its driven pose.
- It plays with no add-on installed: it is Blender's own Action constraint.

A driven knot shows its constraint, "CN <control> <Channel>", in {menuselection}`Properties --> Bone Constraints`.

:::{note}
{kbd}`R` or {kbd}`S` on a knot that a driver turns reads the knot's frame at rest, so the turn is a little off when the
driven pose itself turns the knot a lot. {kbd}`G` is exact.
:::

How the rigger records these poses: [Driven poses](../rigging/driven-poses.md).
