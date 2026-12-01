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

- **Each knot is a bone of the rig**, hidden in the "CN Data" bone collection. Animators select, move, key and mirror
  knots exactly like bones.
- **It is made for broad face shapes:** lips, cheeks, lids and brows. It is not for limb twists or fine wrinkles.
- **The deformation is saved in the file** as a Geometry Nodes modifier named "Curvenet". A file opened on a machine
  without the add-on, such as a render farm, plays the face the same.
- **There is no new panel to learn.** Everything is in Blender's own places: the **Armature** and **Pose** menus,
  {kbd}`Ctrl-P` and the **Overlays**.

:::{warning}
This is the **0.9.0 beta**. It is ready for production work, but some issues are known and not fixed yet. Read the
[Known issues](help/known-issues.md) before a big job, and save often.
:::

:::{tip}
New here? Start with [Your first face](getting-started/first-face.md). It takes about 20 minutes.
:::

## Menu names in this manual

Curvenet's interface is in English. This manual writes menus and buttons as Blender shows them:
{menuselection}`Armature --> Curvenet --> Bind` means open the **Armature** menu in the viewport header, then
**Curvenet**, then **Bind**. Keys are written like this: {kbd}`Ctrl-P`, {kbd}`Tab`, {kbd}`G`. Words you may not know are
in the [Glossary](reference/glossary.md).

## Credits

The character in the pictures is Snow, by Blender Studio, used under the
[Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/) licence.

<!-- OWNER: the exact credit line and link Blender Studio asks for (the character's page on studio.blender.org). -->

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

rigging/overview
rigging/drawing
rigging/binding
rigging/checking
rigging/test-poses
rigging/other-objects
rigging/driven-poses
```

```{toctree}
:caption: Animation
:maxdepth: 2
:hidden:

animation/posing
animation/driven-knots
```

```{toctree}
:caption: Pipeline
:maxdepth: 2
:hidden:

pipeline/handing-over
pipeline/linked-characters
pipeline/export
```

```{toctree}
:caption: Reference
:maxdepth: 2
:hidden:

reference/menus
reference/keys
help/quick-reference
reference/glossary
```

```{toctree}
:caption: Help
:maxdepth: 2
:hidden:

help/troubleshooting
help/faq
help/known-issues
help/changelog
```
