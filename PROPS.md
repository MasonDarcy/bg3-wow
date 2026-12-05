# Props and placed finds: an experiment, yours to reuse

*For mightmoo, yuri and Matt (Mason, 2026-12-04). No spoilers here: this is about the tools, not where anything is.*

Until now every treat (the small finds) stood on an old stock spawn point and showed up as one generic marker. Coldridge
is now the test bed for a different way of doing it:

- **Each find is a real object in the world.** The tell you click is a model from the client, such as a skull pile, an ore
  cart or a strongbox, at a sensible size.
- **Each find is a small scene.** Two to six more models dress the spot: a lantern, crates, a banner, rocks.
- **The spots are picked on the real terrain.** Flat ground against a cliff, a boulder or trees, clear of fights, towns,
  fences and roads.
- **A few objects are our own models**, made with Meshy and converted to WoW models.

It's an **experiment**: the game rules don't change (the find, the rolls and the minigames are the same as before), only
how a find looks and where it stands. If it plays well in Coldridge, the other zones can move over one at a time. If it
doesn't, Coldridge goes back to anchors and nothing else is affected.

## Why it might matter for Durotar

All of this works for a new zone from scratch, and **it works on Kalimdor** (map 1):

- `tools/terrain.py` reads the client's terrain directly: ground height, slope, water and the doodads (trees, rocks,
  fences) anywhere. `terrain.Terrain("Kalimdor")` for Durotar.
- `python tools/zone_map.py X1 X2 Y1 Y2 out.png [px/m] map=1` draws a map of an area: relief, cliffs in red, buildings
  (WMOs), doodads, our spawns, stock creatures and finds. It's useful when laying out encounters too, not only finds.
- `python tools/find_spots.py X1 X2 Y1 Y2 [cell] [gap] map=1` lists good spots for finds: flat, dry, tucked against
  something, away from fights, NPCs and fences. Ignore the ones high up a slope (check `z` against the valley floor).
  `campaign=razorman` keeps clear of Razorman's fights instead; each spot also gets a facing toward the open ground.
- `tools/props.py` lists the models we can place (about 150, display ids 12000 up; since 2026-12-05 a Kalimdor set too:
  quillboar huts, posts and troughs, Barrens kodo bones, eggs and termite mounds, Durotar rocks, orc crates, banners and
  braziers, tauren drums, totems and baskets, centaur ruins, goblin tents and carts, harpy and wyvern nests, and Winter
  Veil gifts, stockings, trees and wreaths). Any of the client's ~24,000
  models can be added: give it a key, an id and its path, then run `python tools/props.py` once to measure it (slow: it
  reads the MPQs). Durotar will want its own set: orc tents, spiked barricades, Barrens/Durotar rocks and bones,
  kodo skulls. The client's own Durotar doodads are a good place to look (`Terrain("Kalimdor").doodads(x, y, r)` lists
  what's already standing around a spot).
- A treat file can use `at=(x, y, facing)`, `tell=<prop key>` with `tell_name` and `tell_m` (its size in metres), and
  `props=[(key, dx, dy, turn, metres), ...]`, laid out relative to the find (dx toward whoever walks up, dy to the find's
  own left). `tools/treats_coldridge.py` is the example to copy. Old-style treats on anchors still work beside them.
- `python tools/scene_shots.py <zone> [ids]` renders every find from a player's-eye view through the new client's
  scene viewer, so you can see the layout without a server, a client or walking there. It caught almost every problem
  in Coldridge: things under a cave's overhang, on a road, giant-sized, or floating. It needs a benilla **dev** build
  (see below); the pictures land in `data/scenes/`. `rm:<ZONE>` renders a Razorman zone; `--data DIR` points it at
  another copy of the client's Data (hard links to the MPQs plus the new patch-D) while the play client is running. It
  can't see the props on a city's building floors (Orgrimmar): a find there (`at` with its height, `seat: "tell"`) is
  checked in the game. Stock buildings aren't in find_spots' checks: a spot inside a hut or under a thorn canopy shows
  up in the pictures as a wall in front of the camera.

### Our own models (Meshy)

`assets/props/*.glb` -> `tools/make_m2.py` (a static WoW model, its skin and texture) -> listed in `props.CUSTOM` ->
`make_patch.py` builds them and packs them into patch-D. Five so far (a cargo sledge, a troll idol, a surveyor's scope,
a pelt rack, a dwarven ward-stone). What worked: Meshy "smart topology" (meshy-t2.5, about 4,000 triangles), a preview
first (5 credits), look at it, then texture it (10 credits); about 1 in 3 previews needed a re-roll. Prompts that said
"stylized hand-painted World of Warcraft style, chunky proportions, game prop" came out matching the game well.
The models are static (no animation) and have a simple box for collision.

**Still untested:** the custom models have only been seen in the new client (benilla). Wow.exe should load them (the
format was checked field by field), but nobody has looked yet. If Wow.exe has trouble with them, take them out of
`props.CUSTOM` and the scenes still work with stock models.

## What to do after you pull

- `python tools/make_patch.py` (new GameObjectDisplayInfo rows for the props, and the custom models in patch-D), then
  `python tools/make_world_sql.py`, then restart (SHARING.md "After you pull"). Everyone needs the new patch: the
  host republishes the friend update.
- The scene viewer is in the new client's source (`BG3Shared\kit\benilla\benilla-bg3.bundle`, branch `bg3`). Build it
  with the default features (`cargo build --profile play -p benilla`) to get the dev capture modes; the player
  `benilla.exe` in the kit doesn't have them and doesn't need them.

## Things learnt the hard way

- Many Northrend models are giant-sized (Vrykul and Zul'Drak pieces run 10 - 100 m). Sizes in the treat files are
  metres for that reason; the header's bounding box lies (it includes glows and particles), so props.py measures
  the vertices.
- `snow_rock` / `snow_rock2` (Borean) are ice spires, not boulders; `boulder*` (Storm Peaks granite) are boulders.
  Small snowpiles on a slope look like floating blobs.
- Terrain height under a cave or a building (WMO) is the hillside above it, not the floor: keep finds out of WMO
  boxes, or give `at` an explicit z.
