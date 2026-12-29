# Animated true-story engine (2D puppet cartoon, code-drawn, free voice)

One story = one long 16:9 video + three 9:16 reels, all from the same staging.

## Run it
1. `bash setup.sh` (engine goes to /home/claude/doc)
2. New folder `/home/claude/doc/<story>/look`, write `script.py` and `film.py` (copy the shape of `race/`, the newest and cleanest).
3. `python3 vo.py <story>` records the free Kokoro voice (am_michael) and prints what it heard. Compare with the script.
4. `python3 <story>/film.py sheet` draws one still per scene (look/h*.jpg wide, look/v*.jpg tall). LOOK at every sheet and fix.
5. `python3 <story>/film.py mix`, then `bash make.sh <story>` renders long.mp4, r1-r3.mp4 and covers (about 25-30 min on 2 cores; run in background and wait).
6. Check: loudness about -14 LUFS, frames from each finished file, transcript matches the script.

## Stage rules
- Coords: centre x=540. Tall view sees x 0..1080. Wide view sees x -420..1500, y 540..1620. Keep faces and signs in x 60..1020; use x<0 and x>1080 for extras.
- Feet near y 1500. Full figure scale 1.2-1.3; close-up: y about 1990, scale 2.1. With a sign on top keep the head below y 760.
- Signs via `tag(c,text,x,y,t,t0,colour,size=)`; y under 800 is lifted 85 px automatically. Captions sit at the bottom, so no signs at y 1330-1500 in the lower middle.
- `at(line,word)` = when a word is spoken. Pop signs, sounds and mood changes ON the word.
- New scene for every line, change set/shot size each time. A new look for each story: new sets, new props, new main character.
- `man()` hats: none, helmet, beret, flat, slouch, bowler, fedora, police, cap. Other puppets: bear, emu, dog, rabbit, roo.
- GitHub refuses files over 100 MB. If long.mp4 is bigger, re-encode at a higher crf for upload.

## Script rules (what the owner wants)
- Real, documented story. Check every number against two sources. If a part is disputed, say "the story goes".
- Line 1 is a jaw-drop. By line 4 the viewer knows what this is about. Last line lands the joke or the twist, then stop.
- American YouTuber talking to a friend. Present tense. Short lines. Simple words. Link with but/so, never "and then" lists. No research talk, no caveats, no "in this video", no emoji.
- 650-900 words. Build 3 mini-stories inside it that each work alone as a reel of 40-70 s with their own hook line and own payoff.
- Never repeat a kind of topic two times in a row. No tragedy played for laughs. No current politics, no living private people.
- No music. Clean voice. Small captions. Bright colours. Nothing cut off.

## Copy rules
- American wording. Title under 60 characters, curiosity + "(True Story)" style when natural. Short description, a question at the end, 5 hashtags max.
- YouTube Short title differs from Instagram text only by the title field. Different cover for the long video and each reel. Set the custom thumbnail on Instagram reels and on the long YouTube video. Not on Shorts.

## Posting (Metricool brand 8048380, Asia/Calcutta)
- Host files on branch `docs-media` of this repo under docs/, use the raw.githubusercontent.com links.
- Instagram REEL with isAiGenerated true. YouTube short / video, category EDUCATION, not made for kids.
- YouTube uploads through Metricool share a daily limit that resets about 1:30 PM India time. Earlier posts failed with "Quota exceeded" in the morning, so schedule YouTube posts between 2 PM and 11:30 PM India time.
- Before posting read TOPICS.md and the last days of Metricool posts so nothing repeats.

## Lessons
- A render left running after the reply ends gets killed. Keep a foreground command waiting (sleep loops under 10 minutes) until every render is done.
- long.mp4 at crf 19 lands at 60-85 MB for 4 minutes.
