# AnMay Giggleverse: daily episode instructions

This repository makes one animated kids' learning video a day (ages 4 to 12, English) and posts it to Instagram (@anmaygiggleverse) and YouTube (@anmaygiggleverse) at 10 AM Eastern.

Since 2026-12-14 (owner's choice) the daily episodes are **learning videos** made with the 2D rig below. Funny moral stories are made separately as 3D specials (Google Flow clips, every 2 days) in `specials/`: the daily task must never touch `specials/`.

## How a day works
1. A Claude scheduled task writes the next episode folder on a new branch and opens a pull request.
2. `Preview episode` renders the video on the pull request and comments a download link.
3. Merging the pull request approves it. `Post daily episode` runs at 10 AM New York time, builds the oldest episode with no `posted.json`, posts it, and commits `posted.json`.

## Approval rule
- Episode 1 was approved by the owner. From episode 2 onward (owner's choice, 2026-12-12): after the strict editor review and the `Preview episode` check passes, merge the pull request yourself (squash). If the check fails or the story fails any rule you cannot fix, leave the pull request open and do not merge.

## Writing a new episode
Create `episodes/NNNN-short-slug/` (next number, 4 digits) with three files. Copy the shape of `episodes/0001-mo-banana-tower/`.

- `script.json`: a list of scenes; each scene is a list of `[speaker, line]`. Speakers: `N` (narrator), `MO`, `TILLY`, `BONGO`, `MUM`. 8 to 10 scenes, 250 to 380 words, under 2 minutes 30 seconds narrated. Scene 0 is the title card (narrator says the title). The second-to-last scene is a quick quiz (a character asks one question about today's facts, pauses, then gives the answer). The last scene is the "Today we learned" card (narrator reads "Today we learned: ..." in one or two short sentences, then "See you tomorrow for another giggle!"). Split long narration into one sentence per line so subtitles stay short.
- `meta.json`: `number`, `title`, `moral` (holds the one-line learning goal, e.g. "Plants need sunlight, water and air to grow."), `end_label` (always "Today we learned"), `theme` (the topic), `youtube_title` (ends with `#Shorts`, under 100 characters), `description`, `tags`, `instagram_caption`. Captions say the story, voices and animation were made with AI help.
- `scenes.py`: `from rig import *` and a `SCENES` list with one function per scene, `def sN(c)` returning SVG for time `c.t`. Use the rig in `pipeline/rig.py`: `background`, `tree`, `monkey`, `tortoise`, `elephant`, `fly`, `banana`, `heap_pos`, `tower_pos`, `burst`, `blanket`, plus `c.op(SPEAKER)` for talking mouths, `c.blink(seed)`, `c.st(i)`/`c.en(i)` for line times, `c.u(a, b)` for eased progress, `lerp`, `ease`, `bob`. Characters must move in every scene (walk in, gesture, react) and the speaking character's mouth must use `c.op`. New props are fine: add small helper functions in the episode's scenes.py.

## Learning video rules (all must pass)
- Teach one clear topic for curious kids aged 4 to 12, in 3 or 4 simple, true facts. Rotate subjects: science, nature and animals, space, the human body and healthy habits, numbers and shapes, words and language, how things work, and the world's places and cultures (respectful, no stereotypes).
- Facts must be accurate and current: check anything you are not certain of with a web search. No made-up numbers. Keep it simple but never wrong.
- Shape: Mo asks a curious or silly question, Tilly (or Mum) explains, Bongo tries it out or gets it charmingly wrong, and they work it out together. Show each fact with simple drawings (new props in scenes.py: diagrams, labels, counting objects, shapes).
- Still funny and gentle: silly mix-ups, wordplay and slapstick that is safe to copy. No violence, scary content, insults as jokes, unsafe experiments or stunts, brand names, real people, or romance. Anything kids might try at home must be safe and need no adult-only tools.
- Recurring cast: Mo the monkey (big-hearted, impulsive), Tilly the tortoise (calm, kind, a bit clever), Bongo the baby elephant (cheerful, clumsy, generous), Mo's Mum (warm, says "Mo!"). Other animals may appear if drawn with simple shapes.
- Do not repeat a topic used in the last 60 days: check `themes.md` and add a line for the new episode.
- Before opening the pull request, review the script once more as a strict children's editor and fact-checker against these rules, and rewrite if anything fails.

## Check before opening the pull request
Run `python pipeline/voices.py EP && python pipeline/render.py EP 0 3 6` (models in `models/`, see `.github/actions-setup.sh`) to catch errors, then look at a few frames. Do not commit the `build/` folder.
