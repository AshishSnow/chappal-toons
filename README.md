# Chappal Toons story engine: ink + watercolour cartoon (style from 29 Dec 2026)

# START HERE: the approved style from 1 Jan 2027 ("Beaver pilot", folder `beaver/`)
Owner, 1 Jan 2027, about `beaver/`: "That what I want, now we post this type of reel, voice good, not boring." This section beats everything below it. The ink and watercolour style is retired for new films.
**What stays the same:** fast flat cartoon shapes without outlines, rubber bodies, big eyes, about one cut a second, a hero who wants something, characters who talk, music that stops for jokes, one true surprising ending, 45 to 60 s. Posting, from 2 Jan 2027: every 3 hours in the AMERICAN day, US Eastern time 8 AM, 11 AM, 2 PM, 5 PM, 8 PM, 11 PM (owner: "more active in USA time zone"). American heroes, places, words and calendar first.
**What must change every time:** the hero and the whole cast, the places, the five main colours, the tune (key, speed, lead instrument), the kind of gag, the cover layout and the title pattern. YouTube can stop paying channels that look templated. Never reuse the beavers, Elmo or the "Again!" gag.

How to make one:
1. `bash setup.sh`. Work in `/home/claude/ink`. `cp -r beaver <story>` and replace every `ink/beaver` path inside the copies.
2. Write `script.py` first. Read "Owner's notes on the Napoleon film" in PLAYBOOK.md. 28 to 35 lines of 1 to 14 words, narrator at TEMPO 1.24, gaps .03 to .15 s, ONE real silence, last line calls back an earlier word. Then check every claim against the sources again.
3. `python3 say.py <story>`; total 45 to 60 s. Changed a line: delete its wav in `<story>/vo/` and run again.
4. `kit.py`: draw new characters with the same method as `beaver()` and `elmo()` (eyes, lids, brows, mouth from the voice, squash, two noodle arms, head turn). Keep `cam`, `burst`, `dust`, `lines`, `chute`-type helpers only if the story needs them.
5. `film.py`: one function per shot, `@shot(at_('line','word',-.1))`. `python3 film.py len` shows shot lengths (most .5 to 1.5 s, none over 2.7). `python3 film.py sheet out.jpg 2 [shots]` draws every shot in seconds: LOOK, fix, repeat. Watch for empty first or last frames, captions on faces or signs, things cut at the edge, anything important below y 1500.
6. `audio.py`: own tune through the soundfont plus an effect for every move; stop the music on deadpan lines. Then the covers with `thumb.py` (rules: "Covers" in PLAYBOOK.md), and the video in two halves (`video a.mp4 0 690`, `video b.mp4 690 9999`), joined with ffmpeg as in `make_one.sh`.
7. Check: loudness about -14 LUFS, transcript (small.en) against the script, one frame per second sheet, a 12-per-second strip of the two fastest moments, file under 100 MB.

The owner rejected the old stiff puppet style ("voice, script and animation need to improve"). `old_puppet/` is only an archive. Never use it.
He pointed to two references: his own OopsMyBusiness ink + watercolour films, and @GeoGlobeTales (characters who speak short funny lines above their heads, a real satellite map, real places). Learn from them, never copy their characters.
**Never use ElevenLabs** (owner, 29 Dec 2026). Use the free voices here.

**Read PLAYBOOK.md next (1 Jan 2027). Where it differs from older title, cover or script rules below, PLAYBOOK.md wins.**

## Run it
1. `bash setup.sh` then work in `/home/claude/ink`.
2. New folder `<story>/` with `script.py` and `film.py`. Read `island/` first and copy its shape, not its shots.
3. `python3 say.py <story>` records everybody and prints what it heard plus words per minute. Wrong words: reword the line, then `python3 say.py <story> key1 key2`. 7 to 9 minutes for a 3-minute film, so run it with `setsid nohup ... &` and wait with sleep loops. If it is cut off, run it again: finished lines are kept.
4. `python3 <story>/film.py sheet h 0 16` (and `v`; needs step 3 first) draws two stills per shot to /tmp/sh_h0.jpg. LOOK at every sheet in both shapes and fix before rendering. Do not run more than 2 at once (memory).
5. `python3 <story>/film.py len`, then `mix`, then `cover`.
6. `setsid nohup bash make.sh <story> r1 r2 r3 long > /tmp/mk.log 2>&1 &` then wait in the foreground with sleep loops under 10 minutes. About 4 minutes per reel, 10-12 for the long one.
7. Check the finished files: loudness near -14 LUFS, a frame sheet from the mp4, a transcript.

## The tools
- `cast.py`: `man(kind,x,y,scale,t, yaw, lean, tilt, nod, hl, hr, pl, pr, al, ar, walk, run, eyes, look, brow, up, mth, talk, sweat, legs, hold_r, held...)`. y = feet, 1000 units tall. yaw turns head and body (.5-.7 = three-quarter view). hl/hr = where the hands go, measured from the chest centre; arm reach is about 370 to the side. For pointing use hr=(330,-70), for a finger up hr=(235,-215), ar=-80. `monkey()` shows how to build an animal with moods.
- Add NEW people to `CAST` for every story (skin, face shape, nose, hair, hat, clothes). New hats, coats and animals go in the code. Do not reuse the captain and the sailors.
- `world.py`: painted plates (`PL`), clouds, islands, palms, bushes, ship, planes. Every story needs its own new plates and props, drawn the same way: `shp()` = colour + shade + ink line, `tube()` = limbs and poles, `sm()` = smooth shape.
- `geo.py`: satellite map of any place with crisp coastlines, countries that light up (`light(M.path('France'))`), serif labels and a moving route. Use it at least once per story.
- `show.py`: `@S.shot(key, word, offset, grade)` starts a shot on a spoken word. `S.title()` = one big word on top. `say()` in island/film.py = a character's line above the head, with a little tail. `X(wide, tall)` gives each shape its own position. Grades: night, dusk, sad, lamp.
- `cut.py`: sound follows the picture (places get their own background sound, big words get a pop) plus CUES on words.
- `m1 m2 m3` lines at the end of script.py are hooks only the reels use. Every reel needs its own spoken hook.

## Added 30 Dec 2026 (Moon Hoax, `moon/` is the second worked example)
- Keep a story's new people, animals, places and props in `<story>/props.py`. `cast.py` no longer needs edits: in a CAST entry `hat` may be a function (hats, hair), `dress` a function drawn on the body (coat, vest, dress), `facefn` one drawn on the face (glasses), `shoe` a colour. See `moon/props.py`.
- `PITCH=dict(b=1.26)` in script.py raises or lowers a character's voice (a small animal, an old man) without changing its speed. Good for giving the four free voices more characters.
- `python3 pick.py <story> v out.jpg shot1 shot2` draws only the shots you name. Use it after fixes; it saves a lot of time.
- Helpers in `moon/film.py` worth copying: `iris()` (looking through a telescope), `writer()` (somebody at a desk), `rd()` (somebody reading a newspaper), `paper()` (front page with any headline and picture), `xout()` (red cross).
- `@S.shot(key, word)` uses the FIRST match of that word in the line. "The" or "You" often hits an earlier word and the shot lasts 0.1 s. Pick a rare word and a minus offset, and check the seconds printed on the sheet.
- Hands at (110,-60) end up over the mouth. For a shrug use hl=(-210,0), hr=(210,0), al=-110, ar=-70. Papers held in front: centre y about -396, or they hide the mouth.
- If the transcript repeats the end of a line but its length is normal, the voice is fine; the listener is guessing.
- Check the ORDER of facts too, not only the facts (the flowers were day two, not day one).

## Added 30 Dec 2026, run 2 (Nellie Bly, `bly/` is the third worked example)
- Women's voices exist now: `usa_nellie`, `usa_liz`. Also `verne` (older British man) and `sailor`. `voices/make_voice_example.py` makes more; give a new hero a new voice.
- Women's clothes and hair: `bun()`, `fringe()`, `gown(col)`, `lash` in `bly/props.py`. Also useful there: steamer (any funnel colour), train with somebody in the window, globe, bag, trunk, clock, calendar, storm waves, snow, rain, confetti.
- `props.py` can borrow hats and tools from another story: see the `MP=` lines at the top of `bly/props.py`.
- Wide shots: full-size people reach the top of the frame and the title lands on the hat. `ff()` in bly shrinks people to 84% in wide. For a close-up with a title, put the person at x 1300-1400 and the title at x 500-570, y 460-560. `S.title(..., mw=)` sets the largest width.
- Tall: signs on a back wall must sit above y 420, or the title covers them. Cards and props that matter end above y 1400 (captions are at 1452).
- FIXED in cut.py: every reel segment could start one frame early and flash the previous shot (the first frame of a reel was the last shot of the film). Still look at frame 0 of each finished reel.
- `BED` can use 'rain' too.
- Signs, posters and calendars are facts as well: no invented dates or ship times on them.
- The long file over 100 MB: 2750k video is right for 4 min 12 s.
- Order of work that saved time: record voices in the background while drawing props and places; look at the props sheet first; then write all shots.

## Added 30 Dec 2026, run 3 (Emperor Norton, `norton/` is the fourth worked example)
- A running gag works best as ONE reusable shot: `gag()` in `norton/film.py` (a paper with an order, a red IGNORED stamp, screen shake, a pigeon that reacts). It comes back 5 times and flips to a green DONE at the end. Plan such a gag before writing the script.
- A silent animal sidekick (`pigeon()` in `norton/props.py`: moods, hat, salute, walk) gives every shot somebody who reacts, without inventing facts about real people.
- People with tall hats: use `ecu()` for close-ups (`cu()` cuts the hat off). Pointing in tall: put the person at x 430 or the hand leaves the picture.
- Shoulder pieces and anything that must sit on top of the arms: the `epau` flag and the `man()` wrapper in `norton/props.py`.
- Maps across the Pacific: `Pac` in `norton/film.py` (plain `geo.Map` loses the American coast). A small area such as a bay is better as a painted plate (`p_mapb`).
- Voice: a line with several tiny sentences ("Name? X. Job? Y.") or a number near the start can come out with extra or missing words. Split it into two keys. `say.py` listens with the small model; check any odd line again with whisper `small.en` before trusting or rejecting it.
- Buildings are facts too: in 1859-60 the Capitol had no dome yet (`capitol(built=False)`).
- Delete `cache/<plate>_*.npy` and `cache/*geo*` after changing a plate or a map, or the old picture stays.
- Rendered files can be larger than expected (the 4-minute film was 171 MB). Re-encode at 2850k when it is over 97 MB.

## Added 31 Dec 2026, run 1 (Mona Lisa theft, `mona/` is the fifth worked example)
- An OBJECT can be a character. `mona()` in `mona/props.py` is the painting with moving eyes, moods and a few spoken lines. Say in the description that its lines are ours.
- One line that comes back three times and turns true at the end ("She's with the photographers") holds the film together better than a new joke in every scene. Keep the set-up line in every reel that uses the payoff.
- Do not wait for the voices to test pictures: write a made-up vo.json / words.json / vo.wav from the word counts (0.33 s a word), look at all sheets, then let `say.py` overwrite them.
- ARM RULE: a hand target of y = -40 sits exactly on the elbow flip, so the arm jumps in front of the face from frame to frame. Use -10 or lower, or -70 or higher. A hand near (120,-190) can cover an eye: look at it large.
- Things held in the hand (`hold_l`, `hold_r`) are drawn BEHIND the arm. If the thing matters, draw it with `held=` instead.
- A close-up in tall that is larger than about 2x: put the spoken words on the body, not at y 400, or they cover the mouth.
- Crowds in tall need legs (`legs=G.H>G.W`), or the coats end in the air.
- A cut-open box or trunk: put the face in the middle of the opening, and in wide keep it above y 950, or the captions cover it.
- `say.py`: "a letter. It says, I have..." lost its second half (283 wpm on the print). A wpm far above 230 means words are missing: split the line into two keys.
- Facts that only one page had were left out (a hotel clerk who stopped them, the exact distance to the Louvre). Sources disagree on: hid overnight or walked in, alone or with helpers, 26 or 28 hours, 7 or 8 months in jail. Say it in a way that is true for all of them.
- Two-core machine: about 5 minutes per reel, 20 minutes for the long film.

## Added 31 Dec 2026, run 2 (The Pig War, `pig/` is the sixth worked example)
- The silent hero: `pig()` in `pig/props.py` never speaks, he only looks at you. Three versions from one drawing: alive, `ghost=True` (halo, wings), `bronze=True` (statue). An animal that dies in the story comes back as a grumpy ghost and reacts in every scene, so the death stays light.
- Running gag as a scoreboard: `tally()` (CASUALTIES: HUMANS 0, PIGS 1). Same shot three times, different background and mood. The last joke is the thing the hero wanted in line 1 (the potato).
- `held=lambda a,b:` draws in body coordinates: the chest centre is y = -560, the eyes about y = -775. A paper in front of the chest is `rr(-110,-560,...)`. Better: use a and b, the hands. Constant y near 0 ends up at the feet.
- `elb=-1` turns the elbow down. Use it whenever a hand is held forward (mug, money, gun, flowers), or the arm covers the mouth.
- Flags in a hand: pole up to q-610 so the flag flies above the hat. On a boat draw the flag before the people.
- Never write `c.save() or ...` in one line: save() returns a number, so the rest is skipped and the canvas stays saved.
- Fireworks, sparks and rain that must stay bright under a grade go in `S.over`, not on the figure layer. For a night scene make a darkened copy of the plate (`p_hilln`).
- Tall: an animal's face sits low. Keep its feet at y 1400-1490 so the caption is on the legs, not on the snout.
- Reels: read the reel's lines alone, in order. If "the island" appears before anybody named it, add the line that names it.
- Freeze the blink on the first frame (`blink=False if t<1 else None`), or the video opens with closed eyes. To fix it after rendering: render 0-2 s with `show.render` and join it with the ffmpeg concat filter while re-encoding.
- If faster-whisper cannot open a file ("metadata_errors"), read it with soundfile and pass the array.
- This container rendered quickly: voices about 5 min for 54 lines, 4 min a reel, 11 min for the long film.
- Left out because fewer than two pages confirmed it: "keep your potatoes out of my pig", the daily British flag at English Camp.

## Added 31 Dec 2026, run 3 (Reginald Bray, `bray/` is the seventh worked example)
- Running gag as a rubber stamp: `gag()` + `rub()` in `bray/film.py` (thing on the counter, the postman, DELIVERED). It turns red once, at the end (INSUFFICIENTLY ADDRESSED). Give `ry=` a free spot: above the thing or on the counter, never on a face.
- A made-up helper (the postman) can react to every true fact, so nobody has to invent words for the real people. Say in the description that he is ours.
- New voices: `reg` (eager young British man), `post` (tired British man). Recipe as in `make_voice_example.py`, 2 minutes. Delete `speech_encoder*` afterwards (1 GB).
- Wide close-up with something in the hands: `ecu(..., dy=X(-190,0))` lifts the person, or the thing is below the picture. Put the title beside the head then.
- REELS is a list of keys. When you split a line into two keys, add the new key to REELS too, or the reel loses the punch line. Read the reel's TRANSCRIPT against the script, not only the pictures.
- The last frame of the long film showed the caption of `m1` (captions start .04 s early). Fixed here with `S.end` = end of the last line + 1.5; keep it below that line's pause (1.6). Always look at the last 7 frames.
- In ffmpeg filters write 0.3, never .3. A failed command leaves the OLD file: delete the output first and use `set -e`.
- An animal drawn with `flip=True` mirrors its writing: scale the text back (`dog()` in `bray/props.py`).
- Two shots on the same word: the filter near the end of `bray/film.py` drops shots shorter than .12 s.
- Left out because only one page had it: the price of the guide, the dog's six-minute trip, how often he wrote to one dictator, the exact stamps.

## Added 1 Jan 2027, run 1 (Kentucky meat shower, `meat/` is the eighth worked example)
- Running gag as a chalkboard: `menu()` in `meat/props.py` + `board_()` in `meat/film.py` (TODAY'S SPECIAL). Every new guess crosses out the last one, and the silent cat next to it gets fatter (`fat=`). It turns green once, for the last joke.
- A gross subject stays fun when nothing is wet: clean round cartoon chunks, whole, no blood. `meat()` can have a face.
- A mystery works as: what fell, who tasted it, three wrong answers, the lab, the answer, then what happened to it later. Keep the wrong answers in the order of the board.
- New voices: `crouch` (dry country woman), `trapper` (loud woodsman), `farmer` (slow old man). Recipe as in `make_voice_example.py`.
- New to borrow: `cat()`, `vul()` (turkey vulture, sits or flies, turns green), `goat_()`, `kettle()`, `scope()`, `slide()`, `jar()`, `plane_()`, `umb()`, a festival square, a red-barn farm, a modern lab.
- `moon/props.py` `goat()` is the blue moon unicorn. Never use it as a real goat.
- Arms that hang in a close-up: hl=(-225,235), hr=(225,235) for wide people, (-175,235) for thin ones. (-120,130) folds the arm over the chest.
- A tall animal with a title on top in wide: keep the top of the head below y 230 (the vulture at 1.9x lost its eyes under the title).
- grade='sad' makes faces nearly purple on a bright daytime plate. For a short worried beat leave the grade off; the face does the work.
- `@S.shot(key,'And')` also matches the "and" inside the sentence before. Use the rare word plus an offset.
- Things that fall must not cross faces in the still that matters: look at both stills of every rain shot.
- Left out because only one page had it: nostoc tastes like chicken, the one-dollar bet and Lent, the grandson's line, the dog that got sick, the butcher's name. The 2004 jar is not proven to be the real thing, so the script says "might".

## Added 1 Jan 2027, run 2 (the fake town on a bomber factory, `town/` is the ninth worked example)
- The cutaway plate (`cut` in `town/props.py`): quiet town on top, loud factory below, in one picture. It explains a hidden thing in one second and makes the best first frame for a reel. The title goes in the sky, so both halves stay visible.
- A BUILDING can act: eyes and a mouth on the factory, and it tips the town like a hat (`a6b`). In `m2` it shakes and then vanishes with a POOF.
- Running gag as a critic: `gull()` (seagull with a monocle, `wing=`, `fly=`) and `stars()` (review card) with `gag()` in `town/film.py`. One star in the middle, five stars for the last joke. He also says the running line ("my aunt").
- Size jokes need true proportions: a house with four-foot walls next to an adult is about 2.4x the person's scale in `hs()` (the top reaches the shoulder).
- New voices: `detlie` (theatrical young man), `dot` (dry factory worker), `critic` (snooty British, PITCH 1.16). Blends: am_liam .55 + am_fenrir .45; af_jessica .55 + af_nova .45 (.97); bm_daniel .6 + bm_lewis .4 (.94, en-gb).
- A line that starts with "Okay, back up." made the narrator read his own voice sample out loud ("Okay, this is wild"). Do not start a line with "Okay".
- One-word sentences at the end of a longer line ("Streets. Cars. Fifty-three houses.") get dropped. Make them one sentence, in their own key.
- New to borrow: B-17 (`b17` side, `b17f` front, `b17t` top), clapperboard, megaphone, director chair, spotlight, film camera, theater seats, curtain stage, aerial town (`air`, `airb`), army office, hospital, blueprint, steamroller, chicken, `flip_()` (a house front that turns round and is only sticks).
- No red crosses on nurses or hospitals: the emblem is protected. Use a heart (`heart()`).
- Tall: `gag()` cards sit at y 630, above the bird. A card at 760 hid his eyes.
- The container was fast: voices 5 min, 3 min a reel, 9 min for the long film. The long file came out at 145 MB; 3400k gives 93 MB for 3 min 22 s.
- Push to docs-media without downloading old videos: clone with `--filter=blob:none --no-checkout`, `git read-tree HEAD`, then `git hash-object -w` + `git update-index --add --cacheinfo` for each new file.
- Left out because only one page had it: the cost, soldiers living in two of the houses, the gas station and the store, the cow story.

## Added 1 Jan 2027 (the spy Garbo, `garbo/`, first film made with PLAYBOOK.md)
- Invented people are CARDBOARD CUTOUTS: `card_()` in `garbo/props.py`. They pop up, wobble and fall over, so the viewer always sees who is fake. One picture idea that carries the whole film.
- Anything drawn with a saveLayer or blur filter must be drawn once and cached (`_cardimg()`). Without it one crowd shot took 38 s a frame; with it .2 s. Time one frame of every shot BEFORE the full render.
- Names: test how the voice says them with whisper `small.en` in a short line that STARTS with the name. "Wahn" was heard as "one"; "Hwahn" is right for Juan.
- Two shots on the same word: the later one wins and the first disappears. Write one shot only.
- After a render, make sure the checker reads the NEW story's folder.

## Added 1 Jan 2027, run 3 (the Captain of Koepenick, `coat/` is the eleventh worked example)
- Running gag as a machine: `qcount()` (a brass QUESTIONS ASKED counter, the card flips) + `dax()` (a suspicious dachshund) in `gag()`. Zero, zero, one, back to zero, one. The same counter answers the open question of the film. The last line repeats an earlier line of the hero ("Wait here. Half an hour.") spoken by his statue.
- The coat is a character: `hang()` (the coat on a hanger) and `coatman()` (a uniform that walks with nobody inside, and people salute it). One picture explains the whole idea.
- The same man in five outfits (`voi`, `half`, `hpt`, `dandy`, `con`, and `brz` for the statue) keeps one face, one moustache. Copy the dict and change top, hat and dress.
- New voices: `voigt` (sly older man), `mayor` (flustered), `grenad` (eager young soldier), `chief` (sleepy, heavy). Blends: am_onyx .55 + am_michael .45 (.96); am_puck .6 + bm_fable .4 (1.04); am_eric .6 + am_adam .4 (1.04); am_santa .6 + am_onyx .4 (.93).
- TEST EVERY FOREIGN NAME with whisper small.en before recording. One spelling of "Voigt" came out like a swear word. "Foaked" is right. Say the hero's name once and use "he" after that.
- `ecu()` here stands 100 px higher in wide than in `town/`, so the caption is on the chest and not on the chin.
- grade='sad' also turns white cards purple. For a quiet beat use a gray plate (`krod`) and no grade.
- Somebody in a bathtub: clip the body at the rim, or the towel hangs out below the tub (`d10b`).
- Hands up in fear: hl=(-215,-190), hr=(215,-190). (-120,-235) covers the eyes.
- Tall gag card with an animal below it: card base at y 930, animal feet at y 1580. Title beside the animal, not on the card.
- Plate names need a story prefix (`kber`, `kmay`). The cache file only uses the plate name, so two stories with a plate called `street` get each other's picture.
- The video encoder here makes bigger files. 3200k gives 98 MB for 3 min 47 s; go lower for anything longer.
- YouTube limit today: the long film moved from 21:40 to 21:45 so that yesterday's 21:40 upload had dropped out of the 24 hours. The two Shorts went to the next day (2 Jan 21:00 and 22:45). Count them.
- Left out because only one page had it: the mayor's wife in the carriage, first class and third class on the train, the size of the reward, the ban on the wax museum show. The amount is disputed (3,557 or 4,002 marks), so the script says "more like four thousand".

## Staging rules (from mistakes already fixed)
- A new shot every 2-4 seconds, new place or shot size each time: wide, close-up, from above, prop, map.
- Somebody must ACT in most shots: look, react, point, duck, shrug, walk, sweat, freeze. Use pauses for a silent reaction.
- 8 or more short funny lines above heads per film ("My hat.", "We added a bush!"). When the voice speaks that same line, use cap=False.
- Text never covers a face, a hat or the thing being talked about. Wide close-ups: put the line beside the head (x about 440 or 1480). Tall: above the hat, y 400-560.
- Tall safe zone: top 250, bottom 420, right 120 (keep only backgrounds there). Captions sit at y 1452. Close-ups in tall show legs (cu does this).
- One serious beat stays quiet and respectful: no jokes, grade='sad'.
- First frame already shows the hook picture and the title (start time -.3).
- Metaphor gags work best: a bicycle beating the ship, an island on tiptoe.

- Text near the side edge: check the whole word is inside, also while it springs in.
- Final files over 100 MB: `ffmpeg -i long.mp4 -c:v libx264 -preset fast -b:v 3700k -maxrate 8M -bufsize 16M ...`.

## Voice
- `usa_narr` = narrator, `usa_boss` = deep older man, `usa_young` = young man. Give characters their own lines in the script; it is what makes it alive.
- Aim for 150-190 wpm, pauses .2-.6 s after a joke or reveal, nothing longer than .9 s.
- Write for the ear: short sentences, contractions, "Like," "Honestly?" "I mean,". Spell hard names by sound in SAY.

## Script rules
- Real, documented story. Every number checked in two sources. Disputed parts: leave out or say "the story goes".
- Put the viewer inside it in line 1 ("You're a pilot, and you've got one job"). By line 4 they know the odd thing. One question stays open to the end. One running gag. Last line = the joke or twist, then stop.
- Present tense, simple American English, but/so links, no "in this video", no research talk, no emoji, no music.
- 450-650 words for the long film (3-4.5 min). A tight film beats a long one. Three reels of 45-80 s cut from it with REELS.
- Never the same kind of topic twice in a row. No tragedy for laughs. No current politics, no living private people.
- Emu War, Candy Bomber, Las Vegas, Lake Peigneur, Chicago raising, hotel lift are used on his other channels: skip.

## Copy rules
- American wording. Title 45-65 characters (see PLAYBOOK.md). Short description, one question, 5 hashtags max. Every video its own cover with two short lines.
- Custom cover on Instagram reels and on the long YouTube video. Not on Shorts.

## Posting (Metricool brand 8048380, Asia/Calcutta)
- Host files on branch `docs-media` under docs/ with new names, use raw.githubusercontent.com links. Files under 100 MB.
- Clone with `--depth 1 --branch <name> --single-branch`. A plain pull downloads every old video and hangs.
- Instagram REEL with isAiGenerated true. YouTube short / video, category EDUCATION, not made for kids.
- YOUTUBE LIMIT (worked out 1 Jan 2027 from the published and failed posts of 30 and 31 Dec): about 10 uploads in any ROLLING 24 HOURS, long films and Shorts together. It does not reset at 1:30 PM. Before you schedule at time T, count every YouTube post from T minus 24 hours to T, and check that the posts already planned after T still fit. 10 or more = pick a later time or the next day. The long film goes first; put the Shorts that do not fit on the next day and keep the Instagram reel at its normal time. Example: 31 Dec 15:00 failed as number 11, 17:00 worked because two old ones had dropped out.
- "Could not upload video thumbnail" on YouTube is a warning; the video is live. The owner has to verify the channel at youtube.com/verify.
- A render left running after the reply ends gets killed. Keep a foreground wait until every render is done.
