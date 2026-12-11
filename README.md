# LIKEDEELER — storyboard (work in progress)

FLUX: In Production · Track: TV Series with RTL · Design Master Solutions (solo)

**Logline.** Klaus Störtebeker kneels in chains the morning Hamburg cuts off his head, and the seventy-three men who shared every coin with him are waiting on his last walk to go free. The Hanseatic League owns the ships and the law. He owns nothing, they call themselves the Likedeeler, and his deal is that every man he walks past afterwards goes free.

**Format of the entry.** A cold open of about 90 seconds that ends on the series title. It starts at the end (the execution), jumps back to the raid that made him a legend, and returns to the scaffold for the walk. The series it opens: 8 x 45 min on RTL+, with a vertical-drama cut of the raids for the RTL app.

**Tone.** Blockbuster swashbuckler, not a history lesson: fog, cannon smoke, salt water on steel, a hero the crowd loves and the merchants fear. Family-safe violence: the beheading is never shown, only the sword rising, the crowd, and the shadow on the boards.

## Characters (invented for the series; no real likeness)

| Character | Look (locked for every shot) | Role |
|---|---|---|
| Klaus Störtebeker | early 40s, broad, copper-red beard, small hoop earring, white scar through the left eyebrow, dark green wool coat with a torn fur collar, silver cup on a cord at his belt. The written brief once asked for two iron rings braided into the beard; the locked sheet and the four frames of him do not show them | the captain who splits every coin |
| Gödeke Michels | 50s, thin, shaved head, black eye patch over the right eye, leather jerkin | his co-captain and conscience |
| Alheyd | mid 20s, merchant's daughter turned quartermaster, black hair cut short with a knife, grey oilskin cloak, ledger tied to her wrist | the Likedeeler who keeps the count fair; the audience's way in |
| Simon of Utrecht | 60s, Hamburg councillor, fur-trimmed scarlet robe, gold chain, thin white beard | the Hanseatic power that wants him dead |
| The headsman | hooded, enormous, bare forearms, two-handed sword | |

## Locations and light

1. **Grasbrook, Hamburg, dawn, 1401** — wooden scaffold on the Elbe shore, cold blue light, breath vapour, crowd of hundreds, Hanseatic cogs at anchor behind.
2. **North Sea, fog, one year earlier** — a Hanseatic cog with red-and-white pennants, the Likedeeler ship (black hull, patched sail with a painted silver cup) coming out of the fog.
3. **Below deck of the cog** — lantern light, barrels of herring, a chest of silver.

## Shot list (cold open, ~90 s)

| # | Time | Shot | Action | Sound |
|---|---|---|---|---|
| 1 | 0:00 | Extreme close-up, a drop of water runs down a sword blade | Title card: "Hamburg, 1401" | wind, a crowd breathing |
| 2 | 0:04 | Wide, high angle over Grasbrook at dawn | Scaffold, crowd, cogs in the river | a bell tolls |
| 3 | 0:09 | Medium, Störtebeker kneels, chained, smiling | He looks up at Simon of Utrecht | "You came early, Councillor." |
| 4 | 0:14 | Reverse, Simon on a balcony | Cold, satisfied | "I came for the end of you." |
| 5 | 0:18 | Wide, seventy-three Likedeeler kneel in one long line | Alheyd last in line | crowd murmurs |
| 6 | 0:23 | Close-up, Störtebeker | "A deal. When it's done, every man I walk past lives." | silence |
| 7 | 0:29 | Simon, laughing | "Walk past them? Without a head?" | crowd laughs |
| 8 | 0:33 | Smash cut: fog, the North Sea, one year earlier | The black ship with the silver-cup sail tears out of the fog | cannon, hard music hit |
| 9 | 0:38 | Hand-held, boarding | Störtebeker swings onto the cog, Gödeke behind | steel, shouting |
| 10 | 0:44 | Below deck, lantern light | Alheyd opens the silver chest, the crew stare | |
| 11 | 0:49 | Close-up, Störtebeker divides the coins in equal piles, one for each man, one for himself, same size | "Equal shares. Always." | coins on wood |
| 12 | 0:55 | Back to Grasbrook | The headsman raises the sword; frame holds on the crowd's faces | the bell, the swish, a gasp, black frame |
| 13 | 1:00 | Low angle on the boards | A shadow stands up. Feet in boots take one step. Two. The kneeling men raise their heads | crowd screams |
| 14 | 1:08 | Alheyd, last in line, counting under her breath | "Four. Five. Six…" | heartbeat |
| 15 | 1:15 | Simon's face, the colour gone | | |
| 16 | 1:20 | Title on black | LIKEDEELER | music crash |
| 17 | 1:25 | Tag | "Everything shared. Nothing forgiven." | |

The cold open stops before we learn how many he saved: that is the question episode 1 answers.

## How it will be made with FLUX

- **Character sheets:** FLUX 3 Image, one front/three-quarter/profile sheet per character from the locked descriptions above.
- **Continuity:** every key frame is generated with FLUX.2 multi-reference, passing the character sheet and the location plate. Counted on 11 Dec 2026 by opening the files: the dark green coat and the fur collar are on the locked sheet and in shot03-kneel, shot06-deal, shot09-boarding and shot11-shares. The scar through the left eyebrow is on the sheet and readable in shot06-deal. Iron rings in the beard are in none of those five pictures.
- **Motion:** FLUX 3.1 Video, image to video with each approved key frame pinned as `start_frame` (clips of 5 to 8 s, trimmed to the shot). Picture sound from the clips is not used; the v3 mix stays under the cut.
- **Everything else:** voice, music and the edit outside FLUX (DaVinci Resolve / ffmpeg); no other image or video generator.
- Every prompt and seed goes into `prompts.md` so another team can repeat the workflow.

<a id="status-9-december-2026-evening"></a>
## Status

*Updated 11 December 2026.*

Accepted on 9 December, after the 2 December credits checkpoint, so the starter API credits have not arrived yet. Work did not wait for them: every frame is generated with the open-weight **FLUX.2 [klein] 4B** (Apache 2.0) running locally on an Apple M5 Max through mflux, 4 steps, about 14 s per image, zero cost.

- **Film, v4 in motion (92 s):** https://youtu.be/aonnVtqPDx4 (11 Dec). Every one of the 15 picture shots is now a FLUX 3.1 Video clip (image to video, `quality`, `hd`), animated from the FLUX.2 [klein] key frame pinned as the first frame, by [`video.py`](video.py); prompts, task ids and credit cost per shot in [`video/log.json`](video/log.json). Shots 5 and 12 were re-rolled once with one added constraint (Alheyd stays kneeling; nobody crosses in front of the headsman). Same timeline, captions and sound mix as v3, cut by [`film.py`](film.py) into [`video/likedeeler-v4.mp4`](video/likedeeler-v4.mp4). 17 generations, 564 credits (US$ 5.64 at the launch discount).
- **Film, v3 with sound (92 s, all 15 picture shots):** https://youtu.be/K3cljIF6dTY (10 Dec: dialogue in four voices, ambience, effects and score, mixed by [`sound.py`](sound.py), -16 LUFS; shots 6 and 7 one second longer so the deal line fits). Slow push-ins over the FLUX stills with the dialogue as captions, cut in ffmpeg by [`animatic.py`](animatic.py). Silent v2: https://youtu.be/Vxb5vdiuvDo. Sound credits: [sound/CREDITS.md](sound/CREDITS.md).
- **Poster:** [`poster/likedeeler-poster.png`](poster/likedeeler-poster.png) — key art from FLUX.2 multi-reference (captain + headsman sheets + scaffold plate, `poster-5013` in prompts.md), title set in Georgia.
- 5 character sheets and 3 location plates: ![sheets and plates](frames/contact-sheets.jpg)
- 13 key frames made with FLUX.2 multi-reference (character sheet + location plate as inputs) plus the two plates used as shots 2 and 8: ![key frames](frames/contact-keyframes.jpg)
- Every prompt, seed and reference is in [`prompts.md`](prompts.md); `python3 gen.py` regenerates all of it from [`frames.json`](frames.json).

Fixed in v2 by re-rolling with new seeds and one added constraint per prompt (both kept in frames.json): shot 3 chains now rest on his knees, no gallows frame; shot 5 has a single Alheyd; shot 6 drops the cap; shot 11 shows five stacks of equal height. Final-form text and key-frame picks are in [SUBMISSION.md](SUBMISSION.md). The credit code arrived on 11 December and the v4 above is the result.
