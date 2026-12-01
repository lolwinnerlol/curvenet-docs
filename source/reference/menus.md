# Menus

Every entry, as Blender shows it. {kbd}`F3` (Menu Search) finds every Curvenet command too.

## Object Mode

| Where | Entry | What it does |
| --- | --- | --- |
| {kbd}`Ctrl-P` and {menuselection}`Object --> Parent` | **With Curvenet** | With a rig that has a net active: binds the selected meshes that have knots, then makes the other selected objects follow the mesh they lie on |
| {kbd}`Alt-P` and {menuselection}`Object --> Parent` | **Clear Curvenet** | Unbinds the selected meshes and removes the other objects' layers |
| {menuselection}`Object --> Parent` | **Clear Curvenet Layer** | Removes the Curvenet Layer from the selected objects |

On a rig with no net, both keys are Blender's own.

## The rig's Edit Mode

### The toolbar

| Entry | What it does |
| --- | --- |
| The **Curvenet** tool | Draws, picks and edits knots and curves ([Keys](keys.md#the-rigs-edit-mode)) |
| Blender's select and transform tools | Select, drag and box-select knots together with bones |

### Armature > Curvenet

Also in the Edit Mode right-click menu.

| Entry | What it does |
| --- | --- |
| The net line ("Curvenet: N knots on M meshes") | Opens **Meshes**: one row per mesh with its state; a row binds that mesh |
| **Draw Curvenet** | Enters the rig's Edit Mode and picks the Curvenet tool |
| **Knot Type** | Auto, Smooth or Sharp for the selected knots ({kbd}`F9`) |
| **Merge Knots** | Merges the selected knots ({kbd}`F9`: At Center, At Last) |
| **Break Knots** | Breaks the selected knots apart |
| **Symmetrize Curvenet** | Copies the selected knots and their curves to the other side |
| **Snap to Hole Edge** | Moves the selected knots onto the edge loop round the nearest hole ({kbd}`F9`: Rings) |
| **Auto Merge** | Blender's Auto Merge toggle |
| **Bind** | Binds every mesh that is not up to date |
| **Unbind** | Unbinds every bound mesh |
| **Problems** | Every problem the check found, with its knots; a row frames it |
| **Discard Proposal** | Shown while a proposal is loaded: removes it, after a confirmation |

### The Curvenet Knots menu

{kbd}`RMB` or {kbd}`W` with knots selected and no bone, under the Curvenet tool.

| Entry | What it does |
| --- | --- |
| **Subdivide** | A knot in the middle of each selected curve ({kbd}`F9`: Number of Cuts) |
| **Duplicate** | Copies the selected knots and their curves; the copies follow the mouse |
| **Extrude** | A new knot from the active one |
| **Join** | Joins two selected knots with a curve |
| **Merge** | Merges the selected knots |
| **Knot Type** | Auto, Smooth, Sharp |
| **Reset Tangent Handles** | Resets the selected knots' tangent handles |
| **Break Knots** | Breaks the selected knots apart |
| **Symmetrize** | Copies to the other side |
| **Snap to Hole Edge** | Moves onto the edge loop round the nearest hole |
| **Bone Collections** | Moves the knots to a bone collection |
| **Delete** | Deletes the selected knots |

### The Curvenet tool's settings

In the viewport header, or the sidebar's **Tool** tab.

| Entry | What it does |
| --- | --- |
| **Auto Merge** | Blender's toggle |
| **Bind Settings of <mesh>** | The bind settings of the active knot's mesh: **Binder**, **Pockets**, **Outer Edge**, **Width**, **Bind Shape**, **Distance**, **Follow Smoothing** ([Bind settings](../rigging/binding.md#bind-settings)) |

## Pose Mode

### Pose > Curvenet

Also in the Pose Mode right-click menu.

| Entry | What it does |
| --- | --- |
| The net line | Opens **Meshes**, as in Edit Mode |
| **Test Poses** | Tries the face on a set of poses and reports in one sentence ([Test Poses](../rigging/test-poses.md)) |
| **Bake to Shape Keys** | A copy of the face, and of every object with a layer, with one shape key per frame |
| **Record Driven Pose** | Stores the selected knots' pose at the control's value |
| **Clear Driven Pose** | Removes driven poses ({kbd}`F9`: Only This Value) |
| **Bind**, **Unbind** | As in Edit Mode |
| **Fix Order** | Shown while a mesh's modifiers are in the wrong order: puts the Curvenet layer back in place |
| **Repair Curvenet Keys** | Shown on a linked rig only: moves the shot's keys onto knots renamed in the rig's file |

### Blender's other Pose Mode menus

| Where | Entries |
| --- | --- |
| {menuselection}`Select --> Curvenet Knots` | All, None, Invert, Select Loop, Active Selection Set |
| {menuselection}`Pose --> Motion Paths` | Calculate Knot Paths, Update Knot Paths, Clear Knot Paths |
| {menuselection}`Pose --> Names` | Rename Knots by Position |
| {menuselection}`Pose --> Constraints` | Record Driven Pose, Clear Driven Pose |
| {menuselection}`View` | Frame Selected Knots |

### The knot menu

{kbd}`RMB` or {kbd}`W` with knots selected, in the **Curvenet** submenu: Insert Keyframe, Insert Keyframe with Keying
Set; Copy Pose, Paste Pose, Paste X-Flipped Pose; Rename Active Knot...; Push, Relax, Breakdown, Blend to Neighbour;
Calculate Knot Paths, Clear Knot Paths; Hide Selected, Reveal Hidden; Clear Transform; Smooth Tangents ({kbd}`F9`:
Factor); Record Driven Pose, Clear Driven Pose.

## Panels and checkboxes

| Where | Entry |
| --- | --- |
| {menuselection}`Overlays --> Bones` | The **Curvenet** checkbox: show or hide this character's knots (saved, overridable in a shot) |
| {menuselection}`Properties --> Object Data --> Viewport Display` (the armature) | The same **Curvenet** checkbox |
| {menuselection}`Properties --> Bone` | The **Curvenet Knot** box: Bone Color, Wire Width, name, Hide (applies to every selected knot) |
| The sidebar ({kbd}`N`) > **Item** | The **Curvenet Knot** panel: the active knot's channels and padlocks |
| {menuselection}`Properties --> Bone Constraints` | A driven knot's "CN <control> <Channel>" constraint |

<!-- OWNER: where Copy Diagnostic Report lives in the beta build. -->

## File

| Where | Entry | What it does |
| --- | --- | --- |
| {menuselection}`File --> Export` | **Alembic for Curvenet (.abc)** | Alembic export set up for the curvenet |
| {menuselection}`File --> Export` | **Universal Scene Description for Curvenet (.usd*)** | USD export with Armatures and Shape Keys off |
| {menuselection}`File --> Export` | **Curvenet Proposal (.curvenet.json)** | Writes the net as it stands to a proposal file (a template) |
| {menuselection}`File --> Import` | **Curvenet Proposal (.curvenet.json)** | Loads a net from a proposal file onto the face, unbound |

## Adjust Last Operation (F9)

| Command | Options |
| --- | --- |
| Snap to Hole Edge | Rings |
| Merge Knots | At Center, At Last |
| Knot Type | Auto, Smooth, Sharp |
| Symmetrize Curvenet | None: {kbd}`F9` repeats it |
| Subdivide | Number of Cuts |
| Smooth Tangents (Pose Mode) | Factor |
| Record Driven Pose | Channel |
| Clear Driven Pose | Only This Value |
