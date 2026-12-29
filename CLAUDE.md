# AnMay Giggleverse: daily episode instructions

This repository makes one animated kids' learning video a day (ages 4 to 12, English) and posts it to Instagram (@anmaygiggleverse) and YouTube (@anmaygiggleverse) at 10 AM Eastern.

Since 2026-12-14 (owner's choice) the daily episodes are **learning videos** made with the 2D rig below. Funny moral stories are made separately as 3D specials (Google Flow clips, every 2 days) in `specials/`: the daily task must never touch `specials/`.

Since 2026-12-29 (owner's choice) a second daily reel runs alongside the habits videos: the new series with Anvi, Amay and GiggleBot in `labs/`. It has its own task, its own rules in `LAB.md` and its own 4 PM posting job. The habits task must never touch `labs/` or `LAB.md`, and the lab task must never touch `episodes/`, `specials/` or this file.

## How a day works
1. A Claude scheduled task writes the next episode folder on a new branch and opens a pull request.
2. `Preview episode` renders the video on the pull request and comments a download link.
3. Merging the pull request approves it. `Post daily episode` runs at 10 AM New York time, builds the oldest episode with no `posted.json`, posts it, and commits `posted.json`.

## Approval rule
- Episode 1 was approved by the owner. From episode 2 onward (owner's choice, 2026-12-12): after the strict editor review and the `Preview episode` check passes, merge the pull request yourself (squash). If the check fails or the story fails any rule you cannot fix, leave the pull request open and do not merge.

## Writing a new episode
Create `episodes/NNNN-short-slug/` (next number, 4 digits) with three files. Copy the shape of `episodes/0001-mo-banana-tower/`.

- `script.json`: a list of scenes; each scene is a list of `[speaker, line]`. Speakers: `N` (narrator), `MO`, `TILLY`, `BONGO`, `MUM`. 8 to 10 scenes, 250 to 380 words, under 2 minutes 30 seconds narrated. Scene 0 is the title card (narrator says the title). The second-to-last scene is a quick quiz (a character asks one question about today's facts, pauses, then gives the answer). The last scene is the "Today we learned" card (narrator reads "Today we learned: ..." in one or two short sentences, then "See you tomorrow for another giggle!"). Split long narration into one sentence per line so subtitles stay short.
- `meta.json`: `number`, `title`, `moral` (holds the one-line learning goal, e.g. "Plants need sunlight, water and air to grow."), `end_label` (always "Today we learned"), `theme` (the topic), `youtube_title` (ends with `#Shorts`, under 100 characters), `description`, `tags`, `instagram_caption`. Captions say the story, voices and animation were made with AI help. A "Like and subscribe" line is added to every YouTube description and Instagram caption automatically by `pipeline/cta.py`, and the end card shows a "Like & Subscribe!" button (owner's choice, 2026-12-22): don't add it by hand.
- `scenes.py`: `from rig import *` and a `SCENES` list with one function per scene, `def sN(c)` returning SVG for time `c.t`. Use the rig in `pipeline/rig.py`: `background`, `tree`, `monkey`, `tortoise`, `elephant`, `fly`, `banana`, `heap_pos`, `tower_pos`, `burst`, `blanket`, plus `c.op(SPEAKER)` for talking mouths, `c.blink(seed)`, `c.st(i)`/`c.en(i)` for line times, `c.u(a, b)` for eased progress, `lerp`, `ease`, `bob`. Characters must move in every scene (walk in, gesture, react) and the speaking character's mouth must use `c.op`. New props are fine: add small helper functions in the episode's scenes.py.

## Learning video rules (all must pass)
- Teach one clear habit for kids aged 4 to 12, in 3 or 4 simple, true steps or reasons. Topics come ONLY from these three areas (owner's choice, 2026-12-13), rotating between them:
  - Healthy habits: washing hands, brushing teeth, drinking water, healthy snacks, sleep, covering coughs and sneezes, staying active, sun safety, tidy room.
  - Good manners: please and thank you, saying sorry, sharing, taking turns, listening, waiting patiently, being kind to friends, helping at home.
  - Basic etiquette: table manners, greeting people, knocking before entering, indoor voice, phone and screen manners, being a good guest, queueing, saying excuse me.
- Pick a specific habit each day (not just the area), and never one used in the last 60 days.
- Advice must be accurate (for health habits, follow mainstream guidance such as 20 seconds of handwashing or brushing twice a day for 2 minutes; check with a web search when unsure). No made-up numbers. Keep it simple but never wrong.
- Shape: Mo asks a curious or silly question, Tilly (or Mum) explains, Bongo tries it out or gets it charmingly wrong, and they work it out together. Show each step with simple drawings (new props in scenes.py: a sink and bubbles, a toothbrush, a plate, a door, step numbers).
- Still funny and gentle: silly mix-ups, wordplay and slapstick that is safe to copy. No violence, scary content, insults as jokes, unsafe experiments or stunts, brand names, real people, or romance. Anything kids might try at home must be safe and need no adult-only tools.
- Recurring cast: Mo the monkey (big-hearted, impulsive), Tilly the tortoise (calm, kind, a bit clever), Bongo the baby elephant (cheerful, clumsy, generous), Mo's Mum (warm and gentle, says "Mo, sweetie!"; her lines are always soft and kind, never sharp or bossy). Other animals may appear if drawn with simple shapes.
- Do not repeat a topic used in the last 60 days: check `themes.md` and add a line for the new episode.
- Before opening the pull request, review the script once more as a strict children's editor and fact-checker against these rules, and rewrite if anything fails.

## Check before opening the pull request
Run `python pipeline/voices.py EP && python pipeline/render.py EP 0 3 6` (models in `models/`, see `.github/actions-setup.sh`) to catch errors, then look at a few frames. Do not commit the `build/` folder.
