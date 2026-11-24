# Curvenet Manual

Curvenet puts a net of curves on a character's face. Move a knot and the face follows smoothly, on top of the skinning
you already have.

:::{figure} images/hero.jpg
:alt: A character's face in Pose Mode with a Curvenet on the mouth, lids and brows, posed into a smile with raised brows.

A net of 56 knots on the mouth, lids and brows, posed in Pose Mode.
:::

<!-- VIDEO: the one-minute overview. Replace VIDEO_ID with the YouTube id when it is uploaded:
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/VIDEO_ID" allowfullscreen></iframe></div>
-->

The net is a layer of your rig. Each knot is a hidden bone of the armature, so animators select, move, key and mirror
knots exactly like bones. It is made for broad face shapes: lips, cheeks, lids and brows.

The deformation is a Geometry Nodes modifier saved in the file. A file opened on a machine without the add-on, such as a
render farm, plays the face the same.

:::{tip}
New here? Start with [Your first face](getting-started/first-face.md). It takes about 20 minutes.
:::

```{toctree}
:caption: Getting Started
:maxdepth: 2
:hidden:

getting-started/install
getting-started/first-face
```

```{toctree}
:caption: Rigging
:maxdepth: 2
:hidden:

rigging/drawing
rigging/binding
rigging/other-objects
rigging/test-poses
```

```{toctree}
:caption: Animation
:maxdepth: 2
:hidden:

animation/posing
```

```{toctree}
:caption: Pipeline
:maxdepth: 2
:hidden:

pipeline/export
pipeline/linked-characters
```

```{toctree}
:caption: Help
:maxdepth: 2
:hidden:

help/troubleshooting
help/known-issues
help/quick-reference
```
