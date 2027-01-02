# Channel playbook (1 Jan 2027, from the prompts the owner shared). Use it in every run.
Order of work: idea -> 20 titles -> cover -> script -> boredom check -> shot table -> film. Title and cover come BEFORE the script.
Viewer: a curious American, 18-45, on a phone, who likes "wait, that really happened?" stories.
Promise: short, funny, true stories that sound made up.

## What our own numbers say (Metricool, read 1 Jan 2027, 17 ink reels on Instagram, small sample)
- Reels that under 30% of people skipped in 3 s: median 644 views, 29 s watched. Reels that 38% or more skipped: median 189 views, 16 s watched. The first 3 seconds matter most.
- Low skip (24-29%): a person or ship in danger, something hidden, somebody fooled ("A thousand miles of enemy ocean", "There's a warship in this shot", "He discovered life on the moon, nobody told him", "She was losing a race nobody told her about", the empty wall, the detective next to the painting).
- High skip (39-54%): a joke about an animal or an object as the first line (the monkeys, the monkey race, the pig, the beaver, the mailed skull).
- So: open a reel with danger or a secret. Keep the animal joke for the middle.
- Length: no proof that longer wins. History Matters makes 3-5 minute animations and has 1.92M subscribers. Keep 3-5 minutes unless the story needs more.

## 1. Idea (score 0-10 for clicks, make nothing under 7)
Write for each: title of 45-65 characters, the question that makes people click, why they stay to the end. It must be clear in 1 second. Take the next one from TOPICS.md.
## 2. Title
Write 20, keep 3, use the best. 7 to 12 words, 45 to 65 characters (titles under 40 characters or under 4 words were the weakest in two big studies). Words a 5th grader reads. A statement, not a question: no question mark, no exclamation mark (both did about 10% worse). ONE curiosity gap. A number, name or strong detail where it fits. The film must fully deliver it. Do not add "(True Story)" every time. Score each for curiosity and clarity.
## 3. Cover
Sketch 3 ideas, use one. At most 3 things in the picture, one main subject. 2 main colours. Aim for 1-3 words that ADD something to the title. (House style, not a proven rule.) Nothing important bottom right (the time sits there). Look at it 160 px wide. `kit/kit.py` has three examples (t_a, t_b, t_c): one face + one object + a short line.  Studies found no gain from a shocked face or any face, so pick the clearest picture of the story, not a stock expression. New colours each time.
## 4. Script
Confirm the title in the first 10 seconds. Open one question that is only answered at the end. Every part gives a new reason to stay. Short spoken words. Stop right after the payoff. Only facts from the sources; mark doubtful ones [VERIFY] and check or cut them. The link to the next film goes in the description and first comment, not in the voice.
## 5. Boredom check (before recording)
Read it as somebody about to swipe. Write down the 5 weakest lines and fix each. Cut every repeat. Swap vague words for a real detail from the sources. A new hook, twist or question at least every 60 seconds in the long film and every 10-15 seconds in a reel. Invent nothing.
## 6. Shot table
Each line: words, picture, motion, sound, big word. New picture every 2-4 seconds. One style through the whole film.
## 7. Weekly review (run 1 on Mondays only)
Metricool: last 20 YouTube videos and reels (views, average watch, skip rate, shares). Write here: the winner and the likely reason, click problem or watch problem, 1 thing to stop, 1 to keep, 1 to improve. Say so when the data is too thin. YouTube numbers arrive 1-2 days late; click rate (CTR) is only in YouTube Studio.
## Look
Mascot: the shocked flip-flop (`chap()` in `kit/kit.py`). Channel colours: yellow and red. Covers use the heading font in `fonts/head.ttf`.

## Research, 1 Jan 2027 (secondhand pages; correlation, not proof; most are written by companies that sell YouTube tools)
Channels:
- Sam O'Nella Academy (crude funny cartoons about odd true things): 4.81M subscribers, 69 videos in 10 years, about 11M views a video on average. Very few films, each one special. vidIQ, Nov 2026.
- History Matters (short animated history): 1.92M subscribers, 399 videos, about 2M a video. Every title is ONE narrow odd question ("Why are so many countries called Guinea?" 4M). vidIQ, Dec 2026.
- Animated History (hand drawn): 100K subscribers in about 1 year with 21 videos, about 590K a video, 25 minutes long. Titles promise a huge span in exact minutes. OutlierKit, Nov 2026.
- Shared by all three: few films, one clear promise repeated, a drawing style people recognise at once. None posts three films a day.
- Not found: video lengths for Sam O'Nella, real viewer comments, thumbnails described in words.
Gaps we can fill: 1) one PERSON with a plan that should not work (rivals do countries and wars); 2) characters who speak their own lines; 3) odd true stories safe for the whole family (Sam swears); 4) non-war oddities: mail, food, maps, hoaxes; 5) an open question held to the last line in 3-4 minutes.
Titles (204,778 titles, 1of10; 7.9M videos, TubeAI): 1-3 words -40%; question mark -11%; exclamation mark -10%; "secret, truth, nobody" +11%; a number +6% at most.
Covers (10,280 pairs, 1of10): faces, arrows, colours and shocked faces made no difference between a channel's hits and its normal videos. The idea matters more than the decoration.
Rules of YouTube (reported from its July 2026 policy text): each video must be "materially varied"; mass-produced or templated films can lose ads. So every story needs its own look, structure and jokes, not only a new topic.
YouTube judges each video, not the channel, and staff say: match channels to audiences, test a new direction before splitting. Do not judge it on the first ten videos.

## Research, 1 Jan 2027, second round (owner: "you are free", stop copying the old design)
Most pages below are written by companies that sell YouTube tools. Use the numbers as a direction, not as proof.
- **YouTube's own rule (support.google.com/youtube/answer/1311392):** not paid: content "that may feel repetitive to viewers after watching several videos in a row from the same channel", "templated storylines", the same situation with the same outcome again and again. Allowed: same intro and outro with different substance, and AI or code used to show a story you invented. There is no upload limit, but a reviewer looks at the channel as a whole. One look and one story shape at 3 films a day is the risk.
- **Pace of big animated Shorts (reelpantry, 8 videos per channel, medians):** a new shot every 2.45-3.5 s, first cut within about 2 s, 159-213 words a minute, 34-71 s long. Kurzgesagt 71 s and 159 wpm, Zack D. Films 35 s and 168 wpm.
- **Hook (increditors, 1,000 videos, own scoring):** pattern interrupt first, then a shocking number, then the outcome first. A welcome intro is worst. In Shorts the hook has 1-2 seconds. The first frame shows something strange, never a title card.
- **Cutaways (x-ray view, the inside of a thing)** are a signature of the fast 3D Shorts channels. Plan one per story: "what is hidden in here?"
- **Structure:** hook, mechanism, escalation, twist, last line. Close every question, the biggest one last. Short sentences, 5-12 words. No dead air between a payoff and the next question.
- **Look:** big channels keep one style for a long time. We do the opposite on purpose: each story gets the look of its own time and place, while the voice, the humor and the title font stay the same.
- **Code animation looks cheap when** the timing is even and everything glides. Fixes: wind-up, overshoot, holds, 12 pictures a second, small errors in every pose, real light.

## Looks tried
- `poster/`: flat Berlin street poster (Captain of Koepenick). Drawn with skia, renders in 2 minutes. People in uniform have no faces.
- `turk3d/`: wooden chess pieces as actors, real 3D stop motion in Blender (the chess machine). 648x1152, 4 samples, 1 bounce, 12 pictures a second: 5-6 s a picture on 2 cores, about 95 minutes for 80 s. Test at 270x480 first (1 s a picture).

## Research, 1 Jan 2027, third round: THE KEY IS ACTING (owner: "find that key")
YouTube blocks automated visits from the cloud (no pages, no transcripts). These notes come from written breakdowns and animators' guides.
- OverSimplified (3.8M subscribers in 2020) and Sam O'Nella (about 4.8M) have the simplest drawings of all. What they share: historical people who talk like modern people, a deadpan reaction, a beat of silence, a line that comes back later. (creatorhandbook.net, tvtropes.org, becomeviral.com)
- One breakdown logged a new composition every 1.4-1.6 s in a viral animation style (dev.to/hussaingo; the sample is not named).
- So: write a SCENE, not a speech. Two characters who want different things, one of them deadpan. The narrator gets two or three lines at most.
Rules for acting, in pictures at 12 a second:
- Eyes move first (1 picture), the head follows 2 pictures later, the body 4 later. Each overshoots a little and settles.
- Blink = half, closed, 2/3 open, almost open. Put it at the END of a head turn or right after a surprise, and every 2-3.5 s otherwise. In a stare-off nobody blinks.
- Before a big move go the other way first (squash 3-4 pictures), then land with a squash.
- Nothing is ever fully still: a slow breath and a very small drift in every hold.
- Silence of .3-.6 s before the punchline, 1-2 s after the big crash.
- Mouth: 4 shapes from the loudness of the voice. Brows: +1 worried, -1 angry.
- Keep the face turned to the camera: body about 25 degrees away at most, the EYES do the looking.
Example: `turk3d/napo.py` (`act()`, `track()`, `blink()`), script `turk3d/napo_script.py`.

## Owner's notes on the Napoleon film, 1 Jan 2027: "everything so slow, script not up to mark"
He was right. 17 lines in 51 s, holes of up to 4.6 s, one shot of 4 s, one joke three times, a hero with nothing to lose.
New bar, example `beaver/` (57 s, 33 lines, 55 shots, 2D, draws in about a minute):
- SCRIPT: a hero who WANTS something, somebody who stops him, each try shorter than the last, he gives up, then the wish comes true in a way he does not expect, last line calls back an earlier word. Look for the true fact that is already an ending.
- Lines of 1-12 words. Gaps between lines .03-.15 s. Keep silence for ONE place (here "nobody comes").
- Repeats get faster: try 1 about 4 s, try 2 about 1.6 s, try 3 about 1.1 s, then four shots in .4 s.
- A cut about once a second, and inside every shot something big moves. No empty frames at the start or end of a shot.
- Narrator tempo about 1.24, characters 1.1-1.2. Music stops on deadpan lines and in the silence.
- Every line about history is checked again after the script is funny ("wrecking houses" became "eating trees").
- Prefer 2D for comedy: fast to draw, so a weak shot gets redone. 3D only when the look is the point.

## Covers (owner, 1 Jan 2027: "master the thumbnail, that attracts"). Example: `beaver/thumb.py`
What was measured: in 10,280 thumbnails (1of10.com, 2026) big hits and normal videos from the same channels had the same share of faces, shocked faces, arrows and bright colours. No trick wins by itself. vidIQ (500 breakout videos, 2026): median 5 words when there is text. Nobody measured cartoons or Shorts. So the IDEA in the picture has to do the work.
- Draw the strangest true moment of the story as ONE picture somebody understands in half a second, without the words. Two characters with opposite feelings work well (happy man pushes, bored beaver does not care).
- 1 to 3 words that ADD a joke or a question. Never repeat what the picture already shows. ("TEST PILOT" over a beaver in a box.)
- One big face, eyes at least a tenth of the picture high. Two strong background colours. Nothing small.
- Make four different ideas (not four colours of one idea), put them side by side with `look.py`, and judge the small 150 px versions in the bottom row. Pick the one you understand fastest, then fix it.
- Instagram: words and faces between y 240 and y 1680 (the profile grid cuts the rest), 60 px free on the left, about 100 on the right. Upload as videoThumbnailUrl.
- YOUTUBE, corrected 1 Jan 2027 (the "cover in the first 3 frames" trick does NOT work, do not use it). The owner's channel page was matched frame by frame with six of our Shorts: YouTube picked its own frame at 42, 50, 52, 55, 56 and 66% of the video, each time a clear shot with big faces and mostly a word on screen. So:
  1. POSTER SHOT: the film's most striking moment sits at 48 to 56% of the running time and is staged like a cover: one or two huge faces, a big 1-2 word title (at least 170 px), plain two-colour background, held .7 to 1.0 s with only small movement. No weak, empty or half-finished pictures between 42 and 66%; look at every shot in that range as if it were the thumbnail.
  2. REAL COVER: YouTube takes custom thumbnails for Shorts (since November 2026, verified channels; support.google.com/youtube/answer/72431). Make a second cover at 2160 x 3840 with `hi()` in `beaver/thumb.py` and always send it as videoThumbnailUrl on the YouTube post. Until the owner verifies the channel, Metricool shows "Could not upload video thumbnail" and the video still goes live.
  3. The page crops about 5% on each side and 8% at top and bottom: words at most 850 px wide (1080 scale), two short lines beat one long line, everything important between y 230 and y 1690.
  4. Check with `python3 grid.py out.jpg cover1.jpg cover2.jpg`: it puts the covers on the real channel page next to the other films. The new one must be the first thing you see.
- Give big faces the soft shadow side from `shadebody()`; it makes the cover look richer than the film frames.
- New layout, new words, new colours for every film.

## Full videos in the new style (1 Jan 2027, example `corrigan/`: wide, 3 min 41 s, 90 lines, 127 shots)
- Same rules as the reels, plus: one QUESTION held to the last line ("did he do it on purpose?"), one WORD that comes back with a new meaning each time ("California": promise, lie, alibi, joke), a second problem in the middle (the gasoline), and the strongest true fact saved for the end (guards on the wings in 1988).
- Cold open = the strangest moment of the middle of the story, then the title, then the beginning.
- One puppet function `guy(who, ...)` with a CAST table makes eight different people quickly: change leg, body and head size, face shape, hat, hair, moustache. Close-ups use `cu()`, which puts every face at the same height by itself.
- Give the vehicle or object a face if it suffers in the story. It can react without a word.
- Show numbers as digits in captions (`DIG`), let the voice say them as words.
- Voices: 8 minutes of recording. Sheets: seconds. Render: about 3 minutes with two processes. Never start a second render while the first one runs (both write the same file). Then `-b:v 3250k` to stay under 100 MB for hosting.

## Learned on `riegels/` (1 Jan 2027, 60 s reel, 62 shots, about 35 minutes from idea to finished file)
- `poster/f/bowl.ttf` (Bowlby One, OFL, the title and caption font) was MISSING from the branch, so skia silently used a plain system font. It is in the repo now. If captions look like thin Arial, check that file first.
- First draft was 73 s. Count about 2.2 s a line: 33 short lines fit in 60 s. Cut a line before raising the tempo. `atempo=1.035` on the finished wavs in `vo/` saved the last 2 seconds without hearing it.
- One direction = one meaning: RIGHT was always the right goal and LEFT the wrong one, plus a top-view map shot (OOPS / GOAL). People understand the mistake without words. The red OOPS zone comes back in the silent shot.
- The poster shot is the middle of a shouting match ("Wrong way!" "My touchdown!" "Wrong!" "Mine!"): big faces on two-colour backgrounds from 48 to 56%, so any picture YouTube takes works. Skip the caption when the title says the same words.
- Close-ups: face centre near y 850. Wrap them in `cam(540,1085,1.13*...)`, or the head sits too low with an empty top.
- Raised arms: hands at least 120 units from the centre and bl=-80, br=80, or the sleeves cover the eyes.
- `guy()` in `riegels/kit.py` has a real side run (`run=T*3, d=-1`) with pumping arms and a ball in `hold`. Useful for any chase. Draw new people with it, do not reuse these.
- End captions .07 s before the next line starts, or the old words flash on the new shot.
- Wait for the word DONE in the render log before checking: the mp4 exists but is broken while ffmpeg still writes.
- `setsid nohup ... &` prints "Done" at once although it still runs. `pgrep -f r.sh` finds itself and loops forever.
- Hugging Face can answer 429: use WhisperModel('base.en', local_files_only=True). It has to get a wav array, not the mp4.
- Quotes: Wikipedia had the best ones; check the important one on another site (Fox Sports had the letter). Sources disagreed on the yards, so the film never says a number.

## Learned on `brick/` (1 Jan 2027, 60 s reel, 57 shots, about 20 minutes from idea to finished file)
- Shape: one shared QUESTION as the running word ("How many boxes?" -> "Fifteen hundred" ... "How many?!" -> "Just one."). Setup in the first 5 s, payoff in the last 2. The villain's rule ("No exceptions!") is thrown back at him later.
- `guy()` in `brick/kit.py` now takes `lg` (leg length), so a short round man and a tall thin man come from one function. `cu(who,x,fy,s)` in film.py puts any face at height fy. `nb=1` or `lid=0` = never blinks (use it in poster shots; a blink on the poster frame ruins the thumbnail).
- Count the words early: 36 lines was 65 s. Cut a line, shorten four, then `atempo=1.045` on the wavs = 60 s. Run atempo only once per wav.
- The poster shot fell at 50% because the accident ("Sign here.") was planned for line 17 of 35. A second poster-like shot ("THAT'S MONDAY.") at 62% covers the late picks.
- Soot on a face: keep the normal skin colour and add a few grey smudges. Never darken the whole face.
- Skip the caption when a big title says the same words (`NOCAP`, and the filter in `caps()`).
- The sandbox swaps x264 to veryfast / crf 15: 60 s is about 75 MB, still under 100 MB.
- Facts: the popular version ("the whole bank, 80,000 bricks") is wrong. The USPS historian's PDF has the best details. Look for the "partly true" article on every famous oddity.

## Learned on `river/` (1 Jan 2027, 60 s reel, 58 shots, about 30 minutes from idea to finished file)
- The THING the story is about can be the hero: `riv()` in `river/kit.py` is a wave with a face (dirty, clean, green). A bored object that gets pushed around is funnier than the men pushing. Do not reuse him.
- One running line with a new owner each time ("Excuse me?": the river, St. Louis, Memphis, the river painted green). The true punchline (St. Louis sent its own sewage to Memphis) was in the 99% Invisible TRANSCRIPT page, not on the episode page. Always look for the transcript.
- The poster shot of the big moment landed at 59%, too late. Fix without touching the script: turn a line near 48% into a second poster ("WAS THAT IT?", huge bored face, two colours) and give the next close-up a big word as well.
- First render showed one dead spot in the 12-per-second strip: the climax was wide and hardly moved. New rule: at the climax the hero comes TOWARD the camera, and then holds on to something (a LAKE sign) that breaks.
- Maps get a small hero moving along the route. Labels: keep map zoom at 1.0 to 1.25 or the city names are cut.
- The caption groups now join very short pieces (under .42 s) but never across the end of a sentence (`caps()` in `river/film.py`).
- Music idea that cost nothing: the tune is played backward while the river runs backward.
- Single short words are misread by the voice ("Dynamite!"). Put a word in front ("Then, dynamite!").
- 1 Jan 2027, 8 PM: YouTube refused the upload with "Quota exceeded ... Video Uploads per day" (the limit of Metricool's own YouTube app, not of our channel). Eight uploads had gone out since 6 AM that day. Check the last YouTube post for this before scheduling.

## Learned on `grant/` (2 Jan 2027, 60 s reel, 49 shots)
- When the best version of a story is NOT proven, say so in the film and make the doubt the twist. The 1872 arrest is only known from the policeman's own interview in 1908, so the film ends with "Nobody has ever found the arrest report" and the guilty man's "Did I?". The two 1866 stops were in the newspapers. Put proven and told parts apart in the YouTube description.
- Listen to single shouted words: the transcript heard "Faster!" as a swear word. A short phrase ("Let's go faster!") fixed it. Always read the transcript for words that must not be there.
- `hors()`, `hhead()`, `buggy()` in `grant/kit.py`: two horses that react like people. Show their faces in chase shots; move the carriage left until the heads are inside the picture.
- Number words come back from the listener as digits: use at_('f1','20'), not 'twenty'.

## Learned on `gatewood/` (2 Jan 2027, 61 s reel, 56 shots, about 20 minutes from idea to finished file)
- Shape: everybody gives the hero the SAME order ("Go home") and she never argues. Her two dry lines ("Not lost. Just misplaced." / "Going for a walk.") come back joined as the last line. The best jokes were her own real words, so look for quotes first.
- Cold open gag without words: the camera counts the searchers and the last one in the line is the person they are looking for.
- Poster shot: the calmest face in the worst moment (shower curtain with ducks, hurricane). It landed at 48-50% because the storm was planned for line 19 of 36.
- First recording was 67 s. Cut one line and five small words, then `atempo=1.04` once per wav = 61 s.
- Close-ups with a hat: `cu()` in `gatewood/film.py` lifts and enlarges every face a little. Somebody riding on a back must sit 560 units up, or the carrier's head hides the face.
- Captions: never let a group run over the end of a sentence ("it. And I've"). Split at 19 letters, not 17.
- Flat maps without satellite pictures: `usa(lon,lat,span)` in `gatewood/kit.py` gives the coast as a path in your own colors. Keep the place names 120 units away from the caption line.
- Upload: clone docs-media with `git clone --filter=blob:none --single-branch --no-checkout -b docs-media`, then `git read-tree HEAD`, copy, add, commit, push. Under a minute. Do NOT add --depth: the push then fetches the whole history and hangs.
- The gang story has one readable source (Blue Ridge Country, from Montgomery's book). The description words it carefully.
