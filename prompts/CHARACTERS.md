# Chappal Toons - locked character DNA + style block (for 3D AI versions)

Paste these EXACT words into every image and video prompt. Never use synonyms, never name a studio, film or famous character.
Original characters only. They mirror the 2D sketch cast (`engine/doodle.py`), so 2D and 3D versions match.

## Character DNA (about 25 words each)
- **KID**: a small chubby 7-year-old boy with a big round head, round brown eyes, rosy cheeks, messy black hair with one curl on top, green knit sweater, blue trousers.
- **MOM**: a short round-faced mom with warm brown skin, big brown eyes, dark brown hair in a low bun, small gold earrings, purple sweater, navy jeans, mustard-yellow shoes.
- **DAD**: a stocky round-faced dad with warm brown skin, short black hair, a thick black mustache, orange sweater, dark grey trousers, brown shoes.
- **NEIGHBOR**: a friendly round-faced man with light skin, short brown hair, round black glasses, a big cheerful smile, blue sweater, dark brown trousers, black shoes.
- **LIBRARIAN**: a short round-faced librarian woman with fair rosy skin, big curly red-orange hair, round yellow glasses, small gold earrings, turquoise sweater, navy trousers, pink shoes.
- **GUARD**: a tall broad-shouldered airport guard man with light tan skin, a small egg-shaped head, thick dark eyebrows, a flat teal cap with a small golden diamond badge, navy uniform shirt, black trousers, black shoes.
- **CLERK**: a tall very thin sleepy teenage cashier boy with light tan skin, a very long face, curly rust-red hair, a teal visor, plain yellow work shirt, black trousers, teal shoes.
- **GRANDMA**: a short round grandma with warm light-brown skin, soft rosy cheeks, fluffy white curly hair with a tall white bun on top, a mustard-yellow cardigan, a dark red skirt, navy shoes.
- **TWIN** (always two identical ones): a tiny 5-year-old girl with a wide bean-shaped head, light tan skin, rust-red hair with a short fringe and one spiky ponytail standing straight up like a palm tree, a yellow hair band, a gap-toothed grin, orange sweater, teal trousers, yellow shoes.
- **CAROLERS** (always these three together): three bundled-up neighbourhood carolers holding small cream song books - a tall thin man in a long navy coat, yellow scarf and orange bobble hat; a medium woman in a red coat, cream scarf and teal earmuffs; a short round girl in a teal coat, orange scarf and red pom-pom hat; all with rosy cheeks and round open singing mouths.
- **CAT**: a fluffy orange cat with a round face, pale green eyes, a pink nose and a long striped tail.

Per-episode props (add after the DNA, same words every shot), e.g. winter_boots: "bright red snow boots with fluffy white cuffs and a thick dark sole".

## Style block (word for word)
premium stylized 3D animated feature look, appealing rounded forms, large expressive eyes with bright catchlights, subsurface scattering on the skin, soft global illumination, warm key light from the left, soft rim light, tactile fabric and hand-painted texture detail, restrained squash and stretch, shallow depth of field, vibrant saturated colour, exceptionally readable faces, vertical 9:16, no text, no logos

## Rules
- Character first in every prompt (models weigh the opening words most). Image prompts 40-70 words, motion prompts 20-40 words.
- One action, one emotion, one camera move per shot (3-6 s). Slow moves only: slow push in, slow orbit, low tracking shot, static.
- Never: studio names, film titles, famous characters, real people, "photorealistic", "8k", "hyperrealistic", "cartoon", "anime".
- Motion prompts describe ONLY motion, camera, mood and sound effects, end with "No music." - re-describing the character makes the face drift.
- Make the character pack first (Nano Banana Pro, edit one approved front view into other views), then one keyframe still per shot, then animate (Flow Omni Flash 1.2 Frames/Ingredients to Video). Stop at 2-3 takes per shot; if it keeps failing, fix the still.
- Our Shorts have NO voiceover/music: shot lengths come from the 2D edit (`engine/scenesNN.py` SHOTS list).
