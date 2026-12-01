# Changelog

## 0.9.0 (beta)

<!-- OWNER: the beta's release date. -->

The first release of Curvenet as an add-on of its own, for beta clients.

### For riggers

- **Draw in Blender's own places:** the **Curvenet** tool in the toolbar of the rig's Edit Mode. {kbd}`Ctrl-LMB` on the
  face to start; no setup first.
- **Bind as you parent:** {kbd}`Ctrl-P` > **With Curvenet** and {kbd}`Alt-P` > **Clear Curvenet**.
- **Background binds:** a large net binds in the background when you leave Edit Mode, with a progress bar and
  {kbd}`Esc` to cancel.
- **One net per rig, on many meshes:** draw on the face, a shirt and the brows in one net; each mesh binds its own part.
- **Brows, lashes and other objects** follow the knots and the mesh they lie on.
- **Driven poses:** **Record Driven Pose** and **Clear Driven Pose**, with Blender's own Action constraint.
- **The net check** marks problems in red and orange after every edit, and
  {menuselection}`Armature --> Curvenet --> Problems` lists them.
- **Test Poses** tries the bound face and reports in one sentence.
- **Mirror:** X-Axis Mirror, Symmetrize Curvenet, recorded twins and a centre line that knots snap to.
- **Export:** Alembic and USD set up for the curvenet.

### For animators

- **Knots behave like bones:** select, move, rotate, scale, key, mirror, copy and paste flipped, pose sliders and
  proportional editing.
- **Tangent handles** can be dragged, and follow a moved knot.
- **Knots and bones together:** {kbd}`G` / {kbd}`R` / {kbd}`S` and the other keys act on both.
- **Blender's pose library** works with knots.
- **Knot Paths** in {menuselection}`Pose --> Motion Paths`.
- **Menus in Blender's places:** the knot right-click menu is Blender's Pose menu, row for row.

### Plays with no add-on

A bound face plays on a machine without Curvenet (a render farm), and so do driven poses.

### Known issues

See [Known issues](known-issues.md).
