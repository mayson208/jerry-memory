# Photography and art direction — professional AI prompts

**Topic:** Professional AI prompts
**Researched:** 2026-12-25
**Why:** Find precise language for product photography, portraits, graphic design, image editing.
**Related:** [[Professional-AI-Prompting]]
**Asked as:** product photo prompt · portrait prompt · image generation prompt · image editing prompt

---

## Summary

OpenAI describes specifying framing, light and texture while preserving layout. Adobe illustrates structured image briefs. Blender supplies material vocabulary, without implying every image model simulates a shader.

**Published wording** · [“preserve layout and perspective”](https://developers.openai.com/api/docs/guides/image-prompting) — Tell the editor which spatial relationships must survive.

## Key Findings

Original prompt adaptations by task. Replace bracketed inputs and use the check before accepting the result.

### Product photography

**Keywords** · seamless sweep, softbox, rim light, contact shadow, label fidelity

> Photograph [product] on a matte sweep. Use a broad left softbox and narrow right rim. Preserve cap geometry and exact label text.

**Check** · Read the label at delivery size.

### Portraits

**Keywords** · catchlight, negative fill, skin texture, eye plane, key light

> Frame [subject] shoulders up. Focus on the nearer eye. Add a large window key and dark fill card opposite. Retain pores.

**Check** · Eyes share a consistent light direction.

### Graphic design

**Keywords** · type hierarchy, copy lock, grid, negative space, safe margin

> Compose a 4:5 poster for [event]. Set [headline] verbatim above one focal image. Reserve the lower fifth for [date].

**Check** · Compare every character with supplied copy.

### Image editing

**Keywords** · mask boundary, perspective lock, localized edit, texture continuity, occlusion

> Replace only [object] inside [mask]. Match grain and shadow direction. Preserve framing, reflections outside the edit and foreground overlaps.

**Check** · Check the boundary and unchanged regions against the original.

## Important Details / Gotchas

The quoted fragment comes from the linked source. Keywords include related professional vocabulary. The examples and checks are JERRY’s adaptations, with no benchmark or endorsement implied.

## Sources

- [Image prompting · OpenAI API](https://developers.openai.com/api/docs/guides/image-prompting)
- [Example of Creative Cloud workflow.](https://www.adobe.com/content/dam/cc/tnt/emea/intl1202/Firefly_Prompt_Guide_2026_EN.pdf#page=29)
- [Principled BSDF - Blender 5.2 LTS Manual](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html)

## How This Applies to Mason's Projects

Search JERRY for “Product photography seamless sweep” to retrieve a single example. Browse [[Professional-AI-Prompting|all niches]].
