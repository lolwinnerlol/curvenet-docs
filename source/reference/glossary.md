# Glossary

Net
: The network of knots and curves on the face. A rig has one net; it can be drawn on several meshes.

Knot
: A point of the net. Each knot is a hidden bone of the rig (in the "CN Data" collection), so animators select and key
  it like a bone.

Curve
: A line that joins two knots. The face follows the curves.

Tangent handle
: The handle at a knot that shapes the curve there. Its tip is a yellow dot with a black rim.

Knot type
: **Auto**, **Smooth** or **Sharp**: whether the curve passes through the knot smoothly or turns a corner there.

Bind
: Working out how much each part of the face follows each curve, as automatic weights do for bones.

Curvenet layer
: The Geometry Nodes modifier named "Curvenet" on the face, right after the Armature modifier. It makes the face follow
  the knots, and plays with no add-on.

Curvenet Layer
: The modifier on an object that sits on the face (a brow, lashes), so it follows the knots too.

Curvenet Rig
: An Armature modifier given to a mesh the rig did not deform yet. It ties the mesh to the rig and moves nothing.

Twin
: The knot on the other side that mirrors a knot.

Centre line
: The rig's X = 0 plane, drawn in light blue while X-Axis Mirror is on.

Mesh edge
: The mean edge length of the mesh where the knots are, used for distances such as "knots at least 2 mesh edges apart".

Changed since Bind
: The net or the mesh changed after the bind. The face plays the old bind until you bind again.

Control
: A bone or a knot that drives other knots through an Action constraint.

Driven knot
: A knot that follows a control.

Test Poses
: A command that tries the bound face on a set of poses and reports gross failures.

Proposal
: A `.curvenet.json` file that holds a net, unbound: a template, or a net made by a script.
