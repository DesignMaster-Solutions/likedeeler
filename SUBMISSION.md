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

- Film (animatic, 90 s): https://youtu.be/Vxb5vdiuvDo
- Repo with every prompt and seed: https://github.com/DesignMaster-Solutions/likedeeler
