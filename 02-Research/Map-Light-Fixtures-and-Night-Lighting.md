# Light fixtures for game maps: street lamps, lanterns, signs and night lighting

**Topic:** Movement shooter: engine, moves & maps
**Researched:** 2026-12-26
**Why:** Mason wants different light fixtures in the maps, so the light feels like it belongs to the place
**Related:** [[Map-Small-Details-and-Prop-Placement]] · [[Deadlock-New-York-Map-Art-and-Layout]] · [[Blender-Neon-and-Selective-Emission-Terms]] · [[Occluded-Screen-Spill-and-Volumetric-Monitor-Lighting]]
**Asked as:** light fixtures · street lamps · night lighting · light the map · neon signs in the map · vending machine light · alley lighting

## Answer first
Every pool of light needs a **fixture you can see**, and each kind of fixture needs its own color, height, shape and wear. Use cold white street lamps as the base, warm light where people are, and one rare accent (red, at our bar). Model the fixture in Blender, but **make the actual lights in Unity**: a glowing material alone does not light a moving fighter.

Labels: **[read]** from a source below. **[tested]** on Mason's PC. **[idea]** JERRY's starting value, to be judged by eye.

## Fixtures for our Tokyo back street
Heights and colors without a mark are [idea].

| Fixture | Light | Where it goes | Small details that sell it |
|---|---|---|---|
| **LED street lamp** on a utility pole | cold white, 5000K; a real one gives 910 lumens from 8.3 W, mounted at 4.5 m [read] | poles, one every 14 to 23 m in real streets [read] | steel band around the pole, short arm, cable loop, dust on top |
| **Old fluorescent tube** | 4000 to 6000K with a green cast [read] | under walkways, stairwells, back doors | dark tube ends, dead insects in the cover, one tube missing |
| **Bare warm bulb** | about 2700K | under awnings, over a bar's back door | cage, twisted cable, soot above it |
| **Paper lantern** | warm red or orange | in a row at the bar, at the eaves | dark caps top and bottom, sagging cable, one torn |
| **Vending machine** | cool white front, warm product rows | against a wall, near power | light spills on the ground, one dead panel |
| **Lightbox sign** | white or pale color | sticking out from the wall, bottom at least 2.5 m up [read] | uneven brightness, stains inside, a cracked corner |
| **Neon tube** | one strong color | bar front or a high wall | visible glass supports, black-painted joins, transformer box |
| **Window behind paper or curtain** | 2700 to 3500K | upper floors | shadows of things inside, not every window lit |
| **Security light** | cold and hard | loading doors, camera poles | sensor box, wire guard, aimed downward |
| **Sodium lamp** | orange, about 2500K [read] | one forgotten corner only | yellowed cover, rust below |
| **Tiny lights** | red, green, amber dots | meters, cameras, intercoms | glow only, no real light |

Edogawa and Yokohama specify white LEDs for these small street lights [read, search summary], so orange lamps everywhere would look like another country or an older decade.

## How to build one lamp that looks real
From the SanXia Street breakdown, each ceiling lamp uses three lights [read]:
1. **Spot light:** the main pool on the ground.
2. **Small point light at the bulb:** the glow on the fixture itself.
3. **Weak, wide point light:** fakes light bouncing back off the ground.

Add a glowing material on the bulb or cover, **in the same color as the light** [read]. The spot and glow are enough for most lamps; keep the third for important ones [idea].

- **Lanterns:** darken the top and bottom caps so the light seems to come from the middle [read].
- **Neon:** one light beside each sign, in the sign's color [read].
- **Downward lamps are spot lights, not point lights.** They have a direction and a clear cone [read].
- **Bloom is seasoning.** Do not use it to hide a weak light [read].
- **Shaped light:** a cookie is a picture in front of the light. Use one for a caged bulb, blinds, leaves or a dirty cover.

## Making a whole night scene flow
- **Cold base, warm people.** The Saigon alley contrasts warm street lamps with cold windows [read]. Ours is the other way round: cold street, warm machines and windows, red bar. Choose one and stick to it.
- **Light the way.** Put a pool at each corner, doorway and stair, so the next place to go is always visible. Riot brightens dark areas and spots where players often peek [read].
- **Dark gaps are fine, black ones are not.** Pools should nearly touch where people fight. Riot caps how dark and bright a fighter can get in each area [read].
- **Vary the wear, not everything.** In a row of five lamps: three fine, one dim, one yellowed.
- **Follow the wire.** Every fixture has a cable, switch or meter. If power could not reach it, move it.
- **Equal light on both halves.** Same number, strength and height for each player.
- **Flicker only where nobody fights,** and slowly. Never on the light that shows a fighter.
- **Test with the black-haired fighter in the darkest spot,** in motion.

## Unity 6.7 with URP: what matters
- **Fixtures from Blender, lights from Unity.** FBX can carry lights, but an area light came back as a point light when read back into Blender [tested]. Add an empty named `LIGHT_lamp` at the bulb, and place the Unity light there.
- **Make each fixture a prefab:** model, glow material and lights together. Then glow and light always match, and one change fixes every copy.
- **A glowing material does not light characters by itself:** the lamp model glows, but someone walking under it stays dark. Its light has to be baked, only static objects receive that directly, and moving ones need probes [read, page for Unity's older renderer].
- **Many lights are fine.** With Forward+, there is no limit per object and about 256 per camera on a PC [read]. The shooter already uses Forward+ [tested: read from its settings].
- **Keep each light's range short.** Hundreds can work if most reach only a small area [read, BeamNG's engine].
- **Shadows cost more than lights.** Use them on a few lamps where fighters cast a shadow, and turn them off on fill, glow and sign lights. The shooter's extra lights share one 2048 shadow picture [tested]. A point light needs six views of it, a spot light one [JERRY's knowledge, not looked up].
- **Cookies:** spot and directional lights take a flat picture, point lights a cubemap, area lights none [read]. The shooter has cookies switched on [tested].
- **IES files** (real lamps' measured light shapes): only documented for Unity's HDRP. No sign that URP reads them, so use a cookie [read, search summary].
- **Rendering Layers** let one light touch only chosen objects, such as a rim light for fighters only [read]. Good for keeping them readable.
- **Bake what never moves.** Riot bakes map light in advance and avoids moving shadows in the play space, so no player misses information on low settings [read]. For us: tune with live lights first, bake once the map stops changing, and use Adaptive Probe Volumes so fighters pick up the baked light. They are off today [tested].
- **Reflections:** at most two reflection probes affect one object [read]. One per street area is plenty.

## Starting values to try
All [idea]; judge on screen, not by number. Unity's URP numbers are not lumens.

| Light | Color | Range | Shadows |
|---|---|---:|---|
| Street lamp, spot, 110° cone, 4.5 m up | 5000K | 9 m | yes |
| Awning bulb | 2700K | 5 m | no |
| Vending machine front | 4500K | 5 m | no |
| Lantern row, one light for three lanterns | red-orange | 4 m | no |
| Sign | the sign's color | 4 m | no |
| Window | 3000K | 3 m | no |

Real lamp spacing (14 m or more) leaves big dark gaps with our short ranges. Fill them with machines, windows and signs, not with extra poles.

### Tried in the game, 2026-12-26 [tested]
Values now in the shooter, waiting for Mason's verdict:
- **Street lamp:** spot 128°, power 60, range 11 m, 4.5 m up, tipped a little away from the wall, plus a glow (0.5, 2 m) and a bounce light (1.5, 10 m). An old greenish one runs at 34.
- **Lantern row:** one light, power 5, range 5.5 m. **Awning bulb:** 2.8, range 6 m, with shadows. **Machine front:** 2.6, range 5 m.
- 51 lights, 15 with shadows, in one 4096 shadow picture: 5.0 to 5.7 ms a frame at 2560 × 1440 on Mason's PC.
- **Lavender puddles** came from Unity's default daytime sky in the reflections. A plain dark cubemap as the custom reflection fixed it.
- **Rippled puddles** came from asphalt grain over the water. A detail mask that leaves puddles out fixed it.

## Prompt to copy
> Build one light fixture: [type]. Model it at real size with its mount, cable, cover and one sign of age. Keep the glowing part as its own material. Add an empty at the bulb named LIGHT_[name], pointing the way the light goes. In Unity make a prefab: spot light for the pool, small point light for the glow, same color as the glow material, short range, shadows only on the spot. Show it lit and unlit, with a 1.8 m fighter under it.

## First step for our map
Build **three** fixtures and stop: LED street lamp, caged warm bulb, paper lantern. With the vending machine already there, that gives cold, warm and red. Judge them in the corner before making the rest. [idea]

## Traps
- **Light with no source** is the most common fake look.
- **Same lamp, same color, same gap** makes a car park.
- **Every sign glowing** means nothing stands out, and fighters vanish.
- **Red light swallows red accents,** and red is our main character's accent.
- **Judging in Blender only.** Its color handling and light strength differ from Unity's. Approve light in the game.

## Sources
Articles were opened by a reading tool on 2026-12-26 and summarized; "search summary" means the page itself was not opened.
- [Sharp DL-E14VA street light](https://jp.sharp/business/led_lighting/contents/lineup/securitylight/e14va.html): 5000K, 910 lm, 8.3 W; spacing 14 m (class A), 21 m (B+), 23 m (B) at 4.5 m high
- [Edogawa LED specification](https://www.city.edogawa.tokyo.jp/documents/44340/r5_led_tougusiyousyo.pdf) and [Yokohama](https://www.city.yokohama.lg.jp/bousai-kyukyu-bohan/bohan/LED/R8sounding.files/0010_20260727.pdf), search summaries; the files did not open
- [SanXia Street 1940 · 80.lv](https://80.lv/articles/005cg-001agt-sanxia-street-1940-modular-approach-trim-sheets-decals) (three lights per lamp)
- [Tokyo izakaya alley · 80.lv](https://80.lv/articles/breakdown-turning-real-life-tokyo-izakaya-alley-into-3d-environment) (lanterns), [Cyberpunk alley · 80.lv](https://80.lv/articles/creating-cyberpunk-alley-in-real-time-engine) (neon), [Back alleys of Vietnam · 80.lv](https://80.lv/articles/creating-an-environment-to-capture-the-atmosphere-of-the-back-alleys-of-vietnam) (warm against cold)
- [Valorant shaders and gameplay clarity · Riot](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity) and [Valorant map environments · Riot](https://playvalorant.com/en-us/news/dev/the-art-of-valorant-map-environments/)
- [Night lighting · BeamNG](https://documentation.beamng.com/modding/levels/night_lighting/); [Lights · BeamNG](https://documentation.beamng.com/modding/lighting/lights/), search summary
- Lamp colors: [Fujifilm, mixed lighting at night](https://fujifilm-x.com/en-gb/learning-centre/using-mixed-lighting-at-night) and other photography pages, search summary
- [Sign heights · Tokyo National Road Office](https://www.ktr.mlit.go.jp/toukoku/toukoku00078.html)
- Unity 6.7 manual: [rendering paths](https://docs.unity.com/en-us/engine/current/manual/render-pipelines/universal-render-pipeline/introduction/urp-concepts/rendering-paths/comparison), [light component and cookies](https://docs.unity.com/en-us/engine/current/manual/lighting-overview/lighting/light-component), [light limits](https://docs.unity.com/en-us/engine/current/manual/lighting-overview/lighting/light-limits-in-urp), [rendering layers](https://docs.unity.com/en-us/engine/current/manual/lighting-overview/lighting/rendering-layers/lights), [emissive materials](https://docs.unity.com/en-us/engine/current/manual/lighting-overview/lighting-birp/lighting-emissive-materials), [reflection probes](https://docs.unity.com/en-us/engine/current/manual/lighting-overview/lighting/reflection-probes/introduction)
- [IES profiles, HDRP only](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/IES-Profile.html), search summary
- FBX lights and the shooter's settings: tested on Mason's PC, 2026-12-26
