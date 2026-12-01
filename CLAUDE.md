# Chappal Toons – Shorts production guide (3 a day)

You are making one new original animated comedy Short per run for the Chappal Toons YouTube channel, then scheduling it via Metricool.

## Workflow (every run)
1. `cd engine && mkdir -p out` (run everything from `engine/`).
2. Install if missing: `pip install --break-system-packages pycairo numpy opencv-python-headless`; ffmpeg; fonts "Noto Sans CJK JP Black" (`apt-get install -y fonts-noto-cjk` if `fc-list | grep "CJK"` is empty).
2b. PERFORMANCE CHECK (every run, ~1 min): Metricool `getAnalyticsDataByMetrics` brandId 8048380, last 14 days, metrics ["YTVP02","YTVP17","YTVP06","YTVP08","YTVP09","YTVP12"] (publish time UTC, title, views, avg view duration s, likes, shares). Ignore videos < 48 h old. Compare videos ONLY against others posted in the same time slot (slot effects are bigger than topic effects - see Posting notes). List the top 3 and bottom 3 by views/avg-view-duration and name their story SHAPE (e.g. "Dad's confident 'EASY' -> fails 3x -> someone else does it in one move", "kid rule-loophole", "parent secretly does the same thing"). The new topic should reuse a WINNING shape with a new subject (never copy the topic itself). Add the shape you used to the TOPICS.md line.
3. Read `TOPICS.md`. Pick a NEW topic not in the list (see rules below). Before writing, score 2-3 candidate topics 0-2 on: instantly relatable (every family/kid lives it) · visual gag that works MUTED in 2 s · escalation potential (3 beats) · a real twist/surprise · share trigger ("tag the person who...") · timely (season/holiday/news) · not the same topic TYPE as the last 3 Shorts (avoid another "Dad vs <object>" in a row). Make only one scoring >= 9/12. Write the title + hook line FIRST (packaging), then the script; the last beat must pay off the hook. Append it to `TOPICS.md`.
4. Write `engine/scenesNN.py` (+ `engine/audioNN.py`), copying the structure of the latest scenes/audio file (e.g. `scenes11.py`, `audio11.py`): ~600-720 frames (20-24 s) at 30 fps, 5 shots (one main gag + twist), `card()` captions, `label()` key-moment words, `cam()` camera moves, synced synth SFX (NO background music - see Audio rules).
5. Render test frames first (`python3 scenesNN.py test ...`), make the contact sheet WITH safe-zone guides (`python3 safesheet.py out/sheet.png out/v*.png`), LOOK at it, fix framing/overlaps/anything important inside the red zones, then `python3 audioNN.py && python3 scenesNN.py render out/<slug>.mp4`. After the final render, pull 5-6 frames from the mp4 and look at them once more.
5b. Thumbnail (every video): `python3 thumb.py scenesNN <hook frame> "<LINE 1>" "<LINE 2>" ../thumbnails/<slug>.jpg <accent hex>` - big 2-line title (2-4 words per line) over the hook's character + key prop. LOOK at it.
6. Copy the mp4 to `videos/<slug>.mp4` (thumbnail is already in `thumbnails/`), commit both (author "Claude"), `git pull --rebase` then push to `main`.
7. Schedule on Metricool (`createScheduledPost`): blogId **8048380** (brand "Chappal toon"), network youtube, type "short", privacy public, category COMEDY, madeForKids false, isAiGeneratedContent false, media = `https://raw.githubusercontent.com/AshishSnow/chappal-toons/main/videos/<slug>.mp4`, title ending with ` #shorts` (American wording, curiosity gap + the twist hinted), 6-8 tags, `videoThumbnailUrl` = `https://raw.githubusercontent.com/AshishSnow/chappal-toons/main/thumbnails/<slug>.jpg` (if Metricool rejects it with VIDEO_THUMBNAIL_NOT_APPLICABLE, retry once without it), description 2-4 lines + ~7 hashtags. Time: THREE posts a day only, on these fixed IST slots: 07:30, 11:30, 15:30 (see Posting notes). Use `getScheduledPosts` and pick the earliest of these slots that is in the future, has no post, and is at least 3.5 hours after the latest non-draft post (posts with `draft: true` are old already-posted videos and do NOT count). timezone Asia/Calcutta.

8. ALSO post the same video to Instagram as a SEPARATE `createScheduledPost` at the SAME time: blogId 8048380, providers [{"network":"instagram"}], instagramData {"type":"REEL","showReelOnFeed":true,"isAiGenerated":false}, same media URL, caption = same story text but with AT MOST 5 hashtags (Instagram limit), the same firstCommentText question, and the same `videoThumbnailUrl` (Reel cover). Do not put Instagram and YouTube in one post (their hashtag rules differ).

## Posting notes (data, 1 Dec 2026)
- Last 74 Shorts (17 Nov - 1 Dec): posts at 07:30 / 11:30 / 15:30 IST (02:00 / 06:00 / 10:00 UTC) got ~900-2,200 views each; posts at 19:30 / 23:30 / 03:30 IST got ~0-30 views almost every time. These are also the first three uploads of each UTC day, so YouTube seems to push only ~3 Shorts/day from this channel. Since 1 Dec: 3 Shorts a day, never schedule 19:30 / 23:30 / 03:30.
- If the 2b check ever shows a 07:30/11:30/15:30 video stuck near 0 views for 48 h, mention it in the run summary (possible new cap or timing change).
- YouTube custom thumbnails: every post since 29 Nov shows "Could not upload video thumbnail" (channel likely not verified / Shorts thumbnails not enabled). Keep sending it; report if it changes.

## Alive rules (Dec 2026 - `engine/life.py`, see the sample `engine/scenes132_alive.py`)
Goal: higher average view duration (currently only 5-10 s of 22 s). Keep the v2 sketch style; these are directing upgrades.
- Never a still character: idle characters breathe (`breathe()`) and blink (`blink(eye, lf, seed)` ~every 3 s). Expressions change every 0.5-1 s while on screen.
- Pose changes SNAP with overshoot: `lerp(a, b, spring(lf, t0, 7))` for arm raises, recoils, jumps - no slow linear tweens for reactions.
- Shot rhythm: cycle wide/medium -> close-up -> PROP INSERT -> reaction; never two shots with the same framing in a row. Every video gets at least ONE macro prop insert (the key prop filling the frame, e.g. the key bending against the tape) - it reads perfectly muted.
- A second character reacts in at least 1/4 of the shots: either in frame or with `life.react_bubble(...)` (round cut-in, upper third, inside the safe zone, never over a face or label).
- No hard cuts: `k, d = life.whip_k(f, CUTS); life.whip(s, k, d)` at the end of render1 (after sketch.paper) = 3-frame blur-whip either side of every cut. Keep a whoosh on each cut.
- Depth: interiors get a warm window `life.light_shaft(...)` patch on the floor; medium/wide shots get an out-of-focus foreground prop with `life.fg_layer(...)` (plant, lamp, chair edge) that slides faster than the set; close-ups sit on a blurred copy of the set (cv2.GaussianBlur ~14) instead of a flat colour.
- Shouts use the new `mouth='shout'` (teeth row + tongue, dropped jaw) instead of an oval.
- Background life: something always moves (fire, snow, a pet's tail, curtains, steam).

## Audio rules (from Ashish's preferences + shorts-sound-design skill)
- NO background music / music-box bed / pads (he asked for no music). Only sound effects, one per on-screen moment: every label pop-in gets a click/pop, every cut a whoosh, impacts = low thump + crack, payoff = small sting/chime. Do not call `bed()`.
- Vary pitch/pan on repeated cues so nothing sounds copy-pasted; keep SFX clean (low-passed, no hiss).
- Master to loudness, not just peak: after `python3 audioNN.py`, run `ffmpeg -y -i out/<x>_audio.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 out/<x>_audio_ln.wav && mv out/<x>_audio_ln.wav out/<x>_audio.wav` before the video render.

## Content rules
- Universal, global humour (US/UK/everyone). NOT India-specific: no Indian names, rupees, chappal-throwing as the main gag, bindi/kurta mom (use `doodle.MOM_G`). English captions only, plain and instantly clear.
- Original characters only (`doodle.BOY`, `MOM_G`, `DAD`, `NEIGHBOR`, `NMOM`, `UNCLE`/`AUNTY` in general outfits). Never draw or name copyrighted characters, brands, logos or real people. No other creators' audio/footage.
- Story shape (20-24 s): FRAME 1 already shows the character mid-reaction (medium shot in the set, character about a third to half of the frame height, like the right-hand panel of the v2 preview) plus the caption (no calm establishing shot, no slow intro); 2-3 fast escalating beats; a twist; last second cuts back to the opening look so the Short loops.
- Style: CUTE SKETCH look (v2, from Nov 2026; Ashish confirmed 29 Nov 2026 "earlier style is good" after rejecting a flat minimal 'blob' test - do NOT switch styles — see "Visual style v2" below), vibrant colours, varied camera (wide, medium, low angle, push-in, split screen), screen shake on impacts, sound effect per moment, no emoji on screen, no persistent counters.

## Visual style v2 (mandatory for every new video)
- The engine now draws a hand-drawn cute sketch style automatically: `doodle.fl()` / `eng.fill_out()` make wobbly double pencil outlines in warm brown ink with slightly off-register fills, characters have chibi proportions (bigger head, shorter body), big shiny eyes with highlights, rosy hatched blush. Angry eyes are cute (no red veins).
- In `render(f)` of every new scenes file: `import sketch`, set `sketch.BOIL[0] = f // 4` at the start (gentle line boil) and call `sketch.paper(s)` just before `return s` (paper-grain finish). See `engine/scenes76_style.py` for the pattern.
- KEEP CHARACTERS SMALL AND IN A SET: most shots are medium/wide with full-body characters at scale k 0.9-1.3 standing in a real, detailed set (furniture, props, windows, wall decor) - the characters should take roughly 30-50% of the frame height, not fill it. Use a big face close-up (face() Rt <= 210) at most ONCE or twice per video for the key reaction; never a giant face filling the whole screen. The hook can be a medium shot (character + the key prop/set) as long as the reaction and caption read instantly.
- Give every set little cute details (a plant, a picture frame, a rug, a pet bed, stars on the wallpaper) and keep outlines/props in the same sketch style (use `fl()` for props so they get the pencil line).
- Contact-sheet check now also asks: are the characters small and cute enough, is the set readable, do labels avoid covering faces?
- Reels safe zone: nothing important in top 250 px, bottom 420 px, right 120 px, left 60 px. Text centred.
- Family-friendly; madeForKids stays false.
- Try something new each video (new set, new prop, new camera trick) – don't repeat the same structure.

## Topic ideas backlog (use, then move to TOPICS.md)
First day at the gym vs day 3 · Online shopping: expectation vs delivery · "5 more minutes" in bed · Dad trying to fix the Wi-Fi · Waiting for food delivery · Group project: who actually works · Kid vs vegetables at dinner · Last cookie in the jar · Mom says "we have food at home" · Parents vs new technology · Road trip "are we there yet?" · Monday morning vs Friday evening · Phone battery at 1% · Cleaning room: hiding everything in the closet · Diet starts tomorrow · Siblings fighting over the TV remote · Pretending to sleep when parents check · Exam: knew everything at home, blank in class · Homework eaten by the dog (cat) · New Year's resolutions by February · Grandma: "you look so thin, eat more"
