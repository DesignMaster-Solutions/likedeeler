# Final submission kit (FLUX: In Production, TV Series with RTL)

Text and assets for the final form, kept here so they match what is in the repo.

## Project note (≈200 words)

Likedeeler is the cold open of an eight-episode swashbuckler for RTL+: Hamburg, 1401, the morning the pirate Klaus Störtebeker is beheaded. He offers the city one last deal: every man he walks past afterwards goes free. The open starts at the scaffold, cuts back a year to the raid that made him a legend, an equal-shares split below deck, and returns for the walk we never fully see. It stops before we learn how many he saved; that question is what episode 1 answers.

Every picture in the film comes from FLUX. Five character sheets and three location plates were generated first and locked. Each key frame is then made with FLUX.2 multi-reference, passing the character sheet and the location plate as inputs, so the captain's beard rings, the scar and the green coat hold from the scaffold to the ship's hold. The open-weight FLUX.2 [klein] 4B ran locally, four steps per image, and every prompt, seed and reference is published so the workflow can be repeated with `python3 gen.py`.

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

- Film (v3 with sound, 92 s): https://youtu.be/K3cljIF6dTY (silent v2: https://youtu.be/Vxb5vdiuvDo)
- Repo with every prompt and seed: https://github.com/DesignMaster-Solutions/likedeeler

## As submitted to the final form (10 Dec 2026)

- Poster frame (16:9 still from the film, shot 3): `poster/poster-frame-16x9.png`
- Where it lives: RTL+ · Dialogue: English · FLUX models: FLUX.2 [klein]

### Story note (226 words)

Hamburg, 1401. The Hanseatic League owns the ships, the coin and the law. Klaus Störtebeker owns nothing and shares everything with the seventy-three men who call themselves the Likedeeler, the equal sharers. On the morning the city cuts off his head, he offers one last deal: every man he walks past afterwards goes free.

The cold open starts at the scaffold, jumps back a year to the raid that made him a legend, out of the fog onto a merchant cog and down to an equal-shares split below deck, then returns to the scaffold for the walk we never fully see. It stops before we learn how many he saved.

Störtebeker is the hero the crowd loves and the merchants fear. Gödeke Michels, his one-eyed co-captain, is his conscience. Alheyd, a merchant's daughter turned quartermaster with a ledger tied to her wrist, keeps the count fair and is the audience's way in: she kneels last in the line. Simon of Utrecht, the councillor in scarlet, wants the legend dead more than the man.

Where it goes next: eight 45-minute episodes on RTL+. Episode 1 answers how many he saved and who betrayed him; the season follows Alheyd as she turns the ledger into a rebellion against the League. The raids also cut into a vertical drama for the RTL app. Family-safe: the beheading is never shown.

### Other tools in the pipeline

mflux 0.24 (open-source MLX runner): runs the open-weight FLUX.2 [klein] 4B locally on an Apple M5 Max, 4 steps per image, for every still, including multi-reference key frames (character sheet + location plate as inputs). Every prompt, seed and reference is published, and python3 gen.py regenerates all of them: https://github.com/DesignMaster-Solutions/likedeeler
ffmpeg: the edit, slow push-in camera moves over the FLUX stills (zoompan), concatenation and encoding (animatic.py in the repo).
ImageMagick: subtitle captions, the black title cards and the title lettering on the poster (Georgia font).
No other image or video generator was used. No voice or music in this cut.

## Edit of 10 Dec 2026

Film link swapped to the v3 with sound; backup file replaced (likedeeler-v3.mp4, 9.1 MB, sha256 48f74c1f…); tools list now names ElevenLabs (dialogue), the sound-effect sources and the ffmpeg mix. The FAQ allows any tool for audio, music and voice as long as it is listed.
