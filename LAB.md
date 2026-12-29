# The Anvi & Amay series (`labs/`)

One reel a day, alongside the 10 AM habits videos (owner's choice, 2026-12-28). A scheduled task makes each reel the evening before; `Post lab reel` posts it at about 4 PM New York time on its `post_on` date.

**Tagline:** Little Giggles. Big Discoveries. **Audience:** ages 5 to 10. **Length:** 30 to 40 seconds.

## Cast (keep looks, voices and habits the same every time)
- **Amay**, 9, the curious little inventor. Orange coat, flame hair, goggles, boots that never match. Always guesses fast, often wrong, never teased for it.
- **Anvi**, 5 and a head shorter than Amay, the funny, clever problem-solver. Teal coat, two buns with a pencil stuck in one, pink glasses. Explains in one or two short sentences.
- **GiggleBot**, the mischievous robot. One wheel, a screen face, and a HA HA meter on its tummy that fills up when an experiment goes wrong.
- **Pickle**, the unimpressed lab cat. Never speaks. Never eats chocolate.

## The week (owner's plan)
| Day it posts | Series tag | Format |
|---|---|---|
| Monday | ANVI & AMAY'S IMPOSSIBLE LAB | A strange question, a guess, a surprise, the true reason |
| Tuesday | 5-SECOND JUNIOR DETECTIVE | Find three clues before the timer ends |
| Wednesday | THE TINY COURTROOM | Two everyday objects argue (a pencil sues an eraser). Anvi is the judge, viewers vote, and the verdict is a fair deal that helps both |
| Thursday | BODY SECRETS | Body parts chat like funny coworkers (the stomach calls the brain about breakfast), with one true fact |
| Friday | FUNNY ANIMAL FACTS | One surprising true fact, or an animal mix-up that shows why the real design works |
| Saturday | SPOT THE MISTAKE | One scene, three impossible things, five seconds to find them, then why each can't happen |
| Sunday | MAGICAL MORAL STORY | A tiny story with one moral, often in the Impossible Shop: a magical shop sells a bottle of courage or five minutes of patience. The magic turns out to be something you can do yourself |

Amay, Anvi or GiggleBot appears in every reel. Never repeat a topic: check the list at the end and add a line for each new reel.

## Impossible Lab, beat by beat
1. 0 to 5 s: the strange question, already on screen. No greeting, no intro.
2. A guess with a 3-second countdown.
3. The surprise, shown as slapstick.
4. The true reason, in one or two short sentences and one clear picture.
5. GiggleBot tries it and it goes wrong.
6. The takeaway in one line, then the tagline.

## Junior Detective, beat by beat
1. The mystery in one sentence. 2. Five silent seconds with a timer: all three clues must be on screen the whole time and big enough for a phone. 3. Clue one, two, three, each with a zoom. 4. A twist that was in plain sight from the start. 5. "Look first, then think!"

## Rules
- Check every fact against two reliable sources before scripting, and write numbers so they stay true at the edges ("more than seventy", not "one hundred").
- "What if" answers say what would really happen, kindly. Nothing frightening, nothing unsafe to copy. Power lines, the Sun and sleep need a clear, calm safety line.
- No brand names, real people, insults or romance.

## Facts used
- `0001`: a cumulus cloud about 1 km across holds about 500,000 kg of water ([USGS](https://www.usgs.gov/water-science-school/science/how-much-does-a-cloud-weigh), [Library of Congress](https://www.loc.gov/everyday-mysteries/meteorology-climatology/item/how-much-does-a-cloud-weigh/)). An African savanna elephant weighs up to 7 tons ([National Geographic](https://www.nationalgeographic.com/animals/mammals/facts/african-savanna-elephant)). 500 / 7 is about 71, so "more than seventy" holds even for the biggest elephants.

## Impossible Lab questions still to make (owner's list)
Photosynthesizing humans, no Moon, why we can't see our own ears, humans with tails, nobody needing sleep, birds on power lines (say clearly: never go near power lines), ants as big as dogs, why a recorded voice sounds different, two suns. The answers must be checked, not guessed.

## Files for a reel
Copy the shape of `labs/0002-last-cookie/`: `script.json` (scenes of `[speaker, line]`, or `["_", seconds]` for a silent beat; 55 to 80 spoken words in all), `meta.json` (`number`, `post_on`, `series`, titles, captions; say it was made with AI help; the like and subscribe line is added automatically), `scenes.py` (one function per scene, plus `sfx`), and `voice/`. Objects that talk use Amay, Anvi or GiggleBot's voice, or a new voice designed from a description and added to `assets/voices/`.
The last scene shows the tagline or the takeaway and a LIKE & SUBSCRIBE! button.
Look at stills from every scene before opening a pull request: nothing may cover a face, a clue or a caption.

## Voices
Picked by the owner on 2026-12-28 ("Amay 1", "Anvi 1"): realistic child voices, clear and never robotic. Don't pitch-shift adult voices and don't add robot effects, GiggleBot included. The reference clips are in `assets/voices/`; they were designed from a description and are not copies of real children.
`python pipeline/lab_voices.py labs/0001-cloud-vs-elephant` (after `python3 -m venv /tmp/q && /tmp/q/bin/pip install qwen-tts faster-whisper "av<14"`, run with `/tmp/q/bin/python`; about 6 minutes a reel, so run it in the background) records a reel's lines into its `voice/` folder (commit those clips). Every line must read back with the right words in the printed check.

## Building one
Record the voices first, then:
`python pipeline/lab_build.py labs/0001-cloud-vs-elephant` makes `build/episode.mp4`. Add `--still 2:0.9` to save one frame (scene 2, 0.9 seconds in). Drawings are in `pipeline/lab.py`. Music and sound effects are generated by the code, so there is nothing to license. Font: Baloo 2, SIL Open Font License.

## Reels made
| # | Posts on | Series | Title | Topic |
|---|---|---|---|---|
| 1 | 2026-12-28 | Impossible Lab | Can a cloud be heavier than an elephant? | clouds and weight |
| 2 | 2026-12-29 | Junior Detective | Who took the last cookie? | observation |
