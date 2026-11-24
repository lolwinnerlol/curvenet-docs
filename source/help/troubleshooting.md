# Troubleshooting

| What you see | Why | What to do |
| --- | --- | --- |
| "Bind refused: knot drags reach the face" | Knots too close for the mesh | Space them at least 2 mesh edges apart; the red marks show where |
| "... is above the Armature modifier on ..." | A modifier that changes the vertex count sits above the Armature | Move it below the Armature, or apply it |
| "The rig ... is in Rest Position" | The bind would read every knot at rest | Switch the rig to Pose Position |
| "... is bound to the curvenet ..." | Another net is already bound on this face | Unbind it first, or draw in that net |
| "Curvenet not bound" after Tab | A slow bind was held back because the net has an error | Fix the marked problem, or bind anyway from the Curvenet menu |
| "Binding ...: solved: leave Edit Mode to write it" | A background bind waits for Edit Mode to end | Leave Edit Mode |
| The eyeball moves with the lid | A knot sits on the eyeball inside the face object | Move the knot onto the face (Snap to Hole Edge), or keep the eyeball in its own object, then bind again |
| A knot has no twin (orange) | Its mirror place has no knot near enough | Select it and Symmetrize Curvenet |
| The knots do not show | The rig is hidden, Overlays or Bones is off, or the Curvenet checkbox is off | Turn the one that is off back on |
| The face plays an old shape | The net reads **Changed since Bind** | Bind again |

## Reporting a bug

Use **Copy Diagnostic Report** in the add-on's sidebar panel and send it with the file. It lists the net, the bind and
any issues it found.
