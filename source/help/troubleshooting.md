# Troubleshooting

| What you see | Why | What to do |
| --- | --- | --- |
| "Bind refused: knot drags reach the face (...)" | Knots too close for the mesh (Spacing) | Space them at least 2 mesh edges apart; the red marks show where |
| "... is above the Armature modifier on ..." | A modifier that changes the vertex count sits above the Armature | Move it below the Armature, or apply it |
| "The rig ... is in Rest Position" | The layer would read every knot at rest | Switch the rig to Pose Position |
| "Curvenet not bound" after leaving Edit Mode | A slow bind was held back because the net has an error | Fix the marked problem and leave Edit Mode again, or bind anyway with {menuselection}`Armature --> Curvenet --> Bind` |
| "Binding ...: solved: leave Edit Mode to write it" | A background bind waits for every Edit Mode to end | Leave Edit Mode |
| A knot has no twin (No twin, orange) | Its mirror place has no knot near enough | Select it and run Symmetrize Curvenet, or move it or its twin onto the mirror place |
| The eyeball moves with the lid | A knot sits on that part, and the part is in the face object (Island, orange) | Move the knot onto the face (Snap to Hole Edge with Rings 1 does it for a lid loop), or keep the part in its own object; bind again |
| The face pops when a key leaves rest beside a posed knot, or on a big pose near a narrow corner | Known issues | See [Known issues](known-issues.md#the-face-as-it-moves) |
| The knots do not show | The rig is hidden, Overlays or Overlays > Bones is off, the armature's Curvenet checkbox is off, or the view filters out armatures | Turn the one that is off back on |
| A curve is drawn but no mesh follows it (Cross mesh) | Its two knots are on two meshes, and the curve moves neither | Draw a knot on each side of the seam, or join the meshes |
| A mesh in Meshes says "has no curve of its own: nothing to bind" | It has knots but no curve joins two of them | Draw a curve between two of its knots, or make it follow another mesh ({kbd}`Ctrl-P` > With Curvenet) |
| The face plays an old shape | The mesh reads **Changed since Bind** | Bind again |
| A brow no longer moves after its mesh was edited | An object edited after the bind moves nothing until the next bind | Bind, or {kbd}`Ctrl-P` > **With Curvenet** again |
| Drawing on a mesh is refused, naming another rig | That mesh is bound to the other rig | Draw in that rig, or unbind the mesh from it first |
| Something else failed | | **Copy Diagnostic Report**, and send it with the file ([The diagnostic report](../rigging/checking.md#the-diagnostic-report)) |

## Reporting a bug

Send:

1. **The report** from Copy Diagnostic Report, pasted as text.
2. **The .blend file**, or a copy cut down to the character with the problem.
3. **The steps** that lead to it, and what you saw against what you expected.
4. **The versions** of Blender and Curvenet.

<!-- OWNER: where beta clients send bugs (email, a chat channel, or this repository's GitHub Issues). -->
