# Prompts and seeds

Model: FLUX.2 [klein] 4B (black-forest-labs/FLUX.2-klein-4B, Apache 2.0), 4 steps, run locally with mflux 0.24 on an Apple M5 Max (`python3 gen.py` regenerates everything). Style suffix on every prompt:

> Photoreal period TV drama, 35mm anamorphic film still, natural light, fine grain, no text, no watermark

## plate-belowdeck

- seed 2003, 1344x768
- prompt: Below deck of a medieval merchant cog: cramped wooden hold lit by a single hanging lantern, barrels of herring, ropes, an open iron-bound chest full of silver coins glinting in the warm light, deep shadows

## plate-grasbrook

- seed 2001, 1344x768
- prompt: Wide high-angle establishing shot at dawn, Hamburg 1401: a wooden execution scaffold on the muddy shore of the Elbe river, a crowd of hundreds in medieval clothes, Hanseatic cog ships at anchor in the river behind, cold blue morning light, breath vapour, thin mist, church spires on the horizon

## plate-northsea

- seed 2002, 1344x768
- prompt: A black-hulled medieval cog ship with a patched square sail bearing a painted silver cup emblem bursts out of thick grey fog on the North Sea, heading toward a merchant cog with red-and-white pennants, rough green water, spray, dramatic low angle

## sheet-alheyd

- seed 1403, 1344x768
- prompt: Cinematic character turnaround sheet, three views side by side (front, three-quarter, profile) of the same young woman on a neutral grey studio backdrop: medieval ship quartermaster in her mid 20s, black hair roughly cut short, grey oilskin cloak, a small leather-bound ledger tied to her left wrist with a cord, sharp intelligent eyes, serious

## sheet-godeke

- seed 1402, 1344x768
- prompt: Cinematic character turnaround sheet, three views side by side (front, three-quarter, profile) of the same man on a neutral grey studio backdrop: medieval pirate co-captain in his 50s, thin and wiry, shaved head, black leather eye patch over his right eye, worn brown leather jerkin over a linen shirt, calm watchful expression

## sheet-headsman

- seed 1405, 1344x768
- prompt: Cinematic character turnaround sheet, three views side by side (front, three-quarter, profile) of the same giant figure filling the full height of the frame on a neutral grey studio backdrop: medieval executioner, towering two metres tall, massive barrel chest and thick neck, black hood covering the whole face with eye holes, bare heavily muscled forearms, long leather apron, both hands resting on the pommel of a long two-handed sword planted point down

## sheet-simon

- seed 1404, 1344x768
- prompt: Cinematic character turnaround sheet, three views side by side (front, three-quarter, profile) of the same old man on a neutral grey studio backdrop: wealthy Hamburg city councillor of 1400 in his 60s, scarlet robe trimmed with white fur, heavy gold chain of office, thin white beard, cold narrow eyes

## sheet-stortebeker

- seed 1401, 1344x768
- prompt: Cinematic character turnaround sheet, three views side by side (front, three-quarter, profile) of the same man on a neutral grey studio backdrop: medieval North Sea pirate captain, early 40s, broad shoulders, copper-red beard with two small iron rings braided into it, white scar through the left eyebrow, dark green wool coat with a torn fur collar, a silver drinking cup hanging on a cord at his belt, weathered skin, confident half smile

## shot01-blade

- seed 3001, 1344x768
- prompt: Extreme close-up macro: a single drop of water runs down the polished steel blade of a long medieval two-handed sword, cold blue dawn light, shallow depth of field, blurred grey sky behind

## shot03-kneel

- seed 3203, 1344x768, references: sheet-stortebeker, plate-grasbrook
- prompt: Medium shot: the red-bearded pirate captain from the first reference image, same face, beard rings, scar and green fur-collared coat, kneels on the wooden scaffold from the second reference image at dawn, his wrists locked together in heavy iron manacles joined by a short iron chain resting on his knees, looking up and smiling defiantly, crowd blurred behind him, cold blue light, breath vapour Open sky above him, no wooden frame, no gallows, nothing hanging above; the chain lies slack across his thighs, both hands visible on his knees.

## shot04-simon

- seed 3004, 1344x768, references: sheet-simon, plate-grasbrook
- prompt: Medium shot, slight low angle: the white-bearded councillor from the first reference image, same face, scarlet fur-trimmed robe and gold chain, stands on a timber balcony above the dawn crowd of the second reference image, cold satisfied expression, cold blue light

## shot05-line

- seed 3205, 1344x768, references: sheet-alheyd, plate-grasbrook
- prompt: Wide shot on the muddy shore from the second reference image at dawn: a very long line of ragged medieval sailors kneeling side by side in chains, receding into the mist; in the foreground at the end of the line kneels the short-haired young woman from the first reference image, same face, grey oilskin cloak and ledger tied to her wrist, cold blue light Only one woman in the entire image, kneeling alone at the near end; every other kneeling figure is a bearded man in a ragged tunic.

## shot06-deal

- seed 3306, 1344x768, references: sheet-stortebeker, plate-grasbrook
- prompt: Tight close-up: the red-bearded pirate captain from the first reference image, same face, beard rings and scar through the left eyebrow, speaking calmly with intense eyes, breath vapour in the cold blue dawn air, the blurred scaffold and crowd of the second reference image behind him Bare head, no hat, no cap, no hood, wind-blown copper-red hair matching his beard.

## shot07-laugh

- seed 3007, 1344x768, references: sheet-simon, plate-grasbrook
- prompt: Medium close-up: the white-bearded councillor from the first reference image, same face, scarlet fur-trimmed robe and gold chain, throws his head back laughing on a timber balcony above the dawn crowd of the second reference image, cold blue light

## shot09-boarding

- seed 3009, 1344x768, references: sheet-stortebeker, sheet-godeke
- prompt: Hand-held action shot on the deck of a medieval merchant cog with red-and-white pennants in fog and sea spray: the red-bearded captain from the first reference image, same face and green fur-collared coat, swings over the rail on a rope with a sword, and the shaved-head man with a black eye patch from the second reference image, same face and leather jerkin, climbs over right behind him, motion blur, grey light

## shot10-chest

- seed 3010, 1344x768, references: sheet-alheyd, plate-belowdeck
- prompt: The short-haired young woman from the first reference image, same face, grey oilskin cloak and ledger tied to her wrist, kneels and lifts the lid of the silver chest in the lantern-lit ship hold of the second reference image, coins glinting on her face, rough sailors staring over her shoulder

## shot11-shares

- seed 3211, 1344x768, references: sheet-stortebeker, plate-belowdeck
- prompt: Close-up from above: the red-bearded captain from the first reference image, same face, beard rings and green fur-collared coat, at a barrel head in the lantern-lit hold of the second reference image, with six small piles of silver coins in a neat row, every pile exactly the same height, his big hands pushing one identical pile toward the camera, warm light Exactly six short stacks of coins, each stack exactly five coins tall, all six stacks identical in height and evenly spaced in a straight line, sharp focus on the stacks.

## shot12-sword

- seed 3012, 1344x768, references: sheet-headsman, plate-grasbrook
- prompt: Low-angle shot: the hooded giant executioner from the first reference image, same black hood and leather apron, raises the long two-handed sword high above his head on the scaffold of the second reference image, silhouetted against the pale dawn sky, crowd faces below frozen, cold blue light

## shot13-shadow

- seed 3013, 1344x768, references: plate-grasbrook
- prompt: Very low angle on the wet wooden boards of the dawn scaffold from the reference image: the long shadow of a standing man stretches across the planks, a pair of worn leather boots takes a step forward, a dropped iron chain lies on the boards, the blurred crowd beyond, cold blue light

## shot14-count

- seed 3014, 1344x768, references: sheet-alheyd, plate-grasbrook
- prompt: Close-up: the short-haired young woman from the first reference image, same face and grey oilskin cloak, kneeling last in a long line of chained men on the dawn shore of the second reference image, lips moving as she counts under her breath, tears held back, cold blue light, shallow depth of field

## shot15-simon-pale

- seed 3015, 1344x768, references: sheet-simon, plate-grasbrook
- prompt: Close-up: the white-bearded councillor from the first reference image, same face and gold chain, his face drained of colour, mouth slightly open in disbelief, staring down at the scaffold, the dawn crowd of the second reference image blurred behind, cold blue light

## poster-5013

- seed 5013, 768x1152, references: sheet-stortebeker, sheet-headsman, plate-grasbrook
- prompt: Vertical cinematic TV series poster key art, no text, no letters. Only two people on the scaffold. In front: the red-bearded pirate captain from the first reference image, same face, beard rings, scar and green fur-collared coat, empty hands, a broken iron chain hanging from one wrist, stands on the wooden scaffold of the third reference image at dawn looking straight at the viewer with a defiant half smile. Behind him and much taller: the hooded giant executioner from the second reference image, same black hood and leather apron, holding a long straight two-handed sword upright with both hands. Crowd and river below in mist. The top third of the image is empty dark dawn sky for a title. Cold blue light, warm rim light on the captain
