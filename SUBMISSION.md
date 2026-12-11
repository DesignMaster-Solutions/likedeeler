# Final submission kit (FLUX: In Production, TV Series with RTL)

Text and assets for the final form, kept here so they match what is in the repo.

## Project note (≈200 words)

Klaus Störtebeker kneels in chains the morning Hamburg cuts off his head, and the seventy-three men who shared every coin with him are waiting on his last walk to go free. Likedeeler is the cold open of that morning, an eight-episode swashbuckler for RTL+. He offers one last deal: every man he walks past afterwards goes free. The open starts at the scaffold, cuts back a year to the raid that made him a legend, an equal-shares split below deck, and returns for the walk we never fully see. It stops before we learn how many he saved; that question is what episode 1 answers.

Every picture in the film comes from FLUX. Five character sheets and three location plates were generated first and locked. Each key frame is then made with FLUX.2 multi-reference, passing the character sheet and the location plate as inputs. The dark green coat and the fur collar hold on the locked sheet and in the four frames where he is the subject (kneel, the deal, boarding, the coin split). The scar through the left eyebrow is on the sheet and readable in the close-up. Iron rings braided into the beard are not in those pictures. The open-weight FLUX.2 [klein] 4B ran locally, four steps per image, and every prompt, seed and reference is published so the workflow can be repeated with `python3 gen.py`.

The beheading is never shown: only the sword rising, the crowd, a shadow that stands up. Family-safe, built for prime time and for a vertical cut of the raids in the RTL app.

## Key frames to attach (prompt and seed in prompts.md)

1. `frames/shot03-kneel.png` — the captain kneels in chains, smiling
2. `frames/plate-northsea.png` (shot 8) — the black ship out of the fog
3. `frames/shot11-shares.png` — equal shares below deck
4. `frames/shot12-sword.png` — the sword rises, the crowd freezes
5. `frames/shot14-count.png` — Alheyd counts under her breath

## Poster

`poster/likedeeler-poster.png` (1536x2304). Key art is FLUX.2 [klein] multi-reference (`frames/poster-5013.png`, captain sheet + headsman sheet + Grasbrook plate, prompt and seed in prompts.md); only the title lettering was set afterwards in Georgia with ImageMagick.

## Links

- Poster: https://raw.githubusercontent.com/DesignMaster-Solutions/likedeeler/main/poster/likedeeler-poster.png

- Film (v4, every shot in FLUX 3.1 Video, 92 s): https://youtu.be/aonnVtqPDx4
- Film (v3, push-ins over the stills, 92 s): https://youtu.be/K3cljIF6dTY (silent v2: https://youtu.be/Vxb5vdiuvDo)
- Repo with every prompt and seed: https://github.com/DesignMaster-Solutions/likedeeler

## As submitted to the final form

Resaved 11 Dec 2026 at 07:59 (America/Sao_Paulo). The story note and the project description on the checkpoint are the text in this file. Confirmed after a reload: Last Edited 11 December 2026 at 07:59:26, story note 207 words, opening on Störtebeker in chains. The 10 Dec save had the older note that opened on "Hamburg, 1401".

- Poster frame (16:9 still from the film, shot 3): `poster/poster-frame-16x9.png`
- Where it lives: RTL+ · Dialogue: English · FLUX models: FLUX.2 [klein]

### Story note (207 words)

Klaus Störtebeker kneels in chains the morning Hamburg cuts off his head, and the seventy-three men who shared every coin with him are waiting on his last walk to go free. The Hanseatic League owns the ships and the law. He owns nothing. His deal: every man he walks past afterwards goes free.

The cold open starts on that scaffold, jumps back a year to the raid, down to an equal-shares split below deck, and returns for the walk we never fully see. It stops before we learn how many he saved.

Gödeke Michels, his one-eyed co-captain, is his conscience. Alheyd keeps the count fair and kneels last in the line. Simon of Utrecht, the councillor in scarlet, wants the legend dead more than the man. Eight 45-minute episodes on RTL+ follow; episode 1 answers how many he saved. The beheading is never shown.

Continuity, counted on the locked sheet and the four frames where he is the subject (kneel, the deal, boarding, the coin split): the dark green coat and the fur collar are in all five pictures. The scar through the left eyebrow is on the sheet and readable in the close-up. Iron rings braided into the beard are not in any of those pictures.

### Other tools in the pipeline

mflux 0.24 (open-source MLX runner): runs the open-weight FLUX.2 [klein] 4B locally on an Apple M5 Max, 4 steps per image, for every still, including multi-reference key frames (character sheet + location plate as inputs). Every prompt, seed and reference is published, and python3 gen.py regenerates all of them: https://github.com/DesignMaster-Solutions/likedeeler
ffmpeg: the edit, slow push-in camera moves over the FLUX stills (zoompan), concatenation and encoding (animatic.py in the repo).
ImageMagick: subtitle captions, the black title cards and the title lettering on the poster (Georgia font).
No other image or video generator was used. No voice or music in this cut.

## Edit of 10 Dec 2026

Film link swapped to the v3 with sound; backup file replaced (likedeeler-v3.mp4, 9.1 MB, sha256 48f74c1f…); tools list now names ElevenLabs (dialogue), the sound-effect sources and the ffmpeg mix. The FAQ allows any tool for audio, music and voice as long as it is listed.

## Edit of 11 Dec 2026, 16:44 (America/Sao_Paulo)

Film link swapped to the v4 (https://youtu.be/aonnVtqPDx4, every picture shot animated in FLUX 3.1 Video); backup file replaced by video/likedeeler-v4.mp4 (24,472,153 bytes). FLUX models used: FLUX 3 (video) added next to FLUX.2 [klein] (the list has no 3.1 entry; the tools note says so). Tools note now opens with FLUX 3.1 Video and says the audio FLUX generated with the clips is not used. Story note, poster frame, track, language and confirmation unchanged. Confirmed after reopening the form: Last Edited 11 December 2026 at 16:44:21.
