# Prompts and seeds

Model: FLUX.2 [klein] 4B (black-forest-labs/FLUX.2-klein-4B, Apache 2.0), 4 steps, run locally with mflux 0.24 on an Apple M5 Max (`python3 gen.py` regenerates everything). Style suffix on every prompt:

> Photoreal period TV drama, 35mm anamorphic film still, natural light, fine grain, no text, no watermark

## sheet-stortebeker

- seed 1401, 1344x768
- prompt: Cinematic character turnaround sheet, three views side by side (front, three-quarter, profile) of the same man on a neutral grey studio backdrop: medieval North Sea pirate captain, early 40s, broad shoulders, copper-red beard with two small iron rings braided into it, white scar through the left eyebrow, dark green wool coat with a torn fur collar, a silver drinking cup hanging on a cord at his belt, weathered skin, confident half smile

## sheet-godeke

- seed 1402, 1344x768
- prompt: Cinematic character turnaround sheet, three views side by side (front, three-quarter, profile) of the same man on a neutral grey studio backdrop: medieval pirate co-captain in his 50s, thin and wiry, shaved head, black leather eye patch over his right eye, worn brown leather jerkin over a linen shirt, calm watchful expression

## sheet-alheyd

- seed 1403, 1344x768
- prompt: Cinematic character turnaround sheet, three views side by side (front, three-quarter, profile) of the same young woman on a neutral grey studio backdrop: medieval ship quartermaster in her mid 20s, black hair roughly cut short, grey oilskin cloak, a small leather-bound ledger tied to her left wrist with a cord, sharp intelligent eyes, serious

## sheet-simon

- seed 1404, 1344x768
- prompt: Cinematic character turnaround sheet, three views side by side (front, three-quarter, profile) of the same old man on a neutral grey studio backdrop: wealthy Hamburg city councillor of 1400 in his 60s, scarlet robe trimmed with white fur, heavy gold chain of office, thin white beard, cold narrow eyes

## sheet-headsman

- seed 1405, 1344x768
- prompt: Cinematic character turnaround sheet, three views side by side (front, three-quarter, profile) of the same figure on a neutral grey studio backdrop: medieval executioner, enormous build, black hood covering the whole face with eye holes, bare muscular forearms, leather apron, holding a long two-handed sword point down

## plate-grasbrook

- seed 2001, 1344x768
- prompt: Wide high-angle establishing shot at dawn, Hamburg 1401: a wooden execution scaffold on the muddy shore of the Elbe river, a crowd of hundreds in medieval clothes, Hanseatic cog ships at anchor in the river behind, cold blue morning light, breath vapour, thin mist, church spires on the horizon

## plate-northsea

- seed 2002, 1344x768
- prompt: A black-hulled medieval cog ship with a patched square sail bearing a painted silver cup emblem bursts out of thick grey fog on the North Sea, heading toward a merchant cog with red-and-white pennants, rough green water, spray, dramatic low angle

## plate-belowdeck

- seed 2003, 1344x768
- prompt: Below deck of a medieval merchant cog: cramped wooden hold lit by a single hanging lantern, barrels of herring, ropes, an open iron-bound chest full of silver coins glinting in the warm light, deep shadows

## shot03-kneel

- seed 3003, 1344x768, references: sheet-stortebeker, plate-grasbrook
- prompt: Medium shot: the red-bearded pirate captain from the first reference image, same face, beard rings, scar and green fur-collared coat, kneels in iron chains on the wooden scaffold from the second reference image at dawn, looking up and smiling defiantly, crowd blurred behind him, cold blue light, breath vapour

## shot04-simon

- seed 3004, 1344x768, references: sheet-simon, plate-grasbrook
- prompt: Medium shot, slight low angle: the white-bearded councillor from the first reference image, same face, scarlet fur-trimmed robe and gold chain, stands on a timber balcony above the dawn crowd of the second reference image, cold satisfied expression, cold blue light

## shot10-chest

- seed 3010, 1344x768, references: sheet-alheyd, plate-belowdeck
- prompt: The short-haired young woman from the first reference image, same face, grey oilskin cloak and ledger tied to her wrist, kneels and lifts the lid of the silver chest in the lantern-lit ship hold of the second reference image, coins glinting on her face, rough sailors staring over her shoulder

## shot11-shares

- seed 3011, 1344x768, references: sheet-stortebeker, plate-belowdeck
- prompt: Close-up: the red-bearded captain from the first reference image, same face, beard rings and green fur-collared coat, divides silver coins into equal piles on a barrel head in the lantern-lit hold of the second reference image, his big hands pushing one pile toward the camera, warm light

## shot14-count

- seed 3014, 1344x768, references: sheet-alheyd, plate-grasbrook
- prompt: Close-up: the short-haired young woman from the first reference image, same face and grey oilskin cloak, kneeling last in a long line of chained men on the dawn shore of the second reference image, lips moving as she counts under her breath, tears held back, cold blue light, shallow depth of field
