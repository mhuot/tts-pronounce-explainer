# Scene plan — visuals + motion (timing derived from durations.json after TTS)

Theme: light ground `#f5f7fa`, ink `#1a2733`, one accent `#0078d4`,
Segoe UI/system sans; `SF Mono`/mono stack for code tokens. Calm pacing:
eased `fromTo` entrances, 0.4–0.6 s scene padding, no flicker.

## s1 — Hook
Centered question, 76 px: "Your script says **ECG**. Word — or letter by
letter?" (on-screen condensation of the narrated question; ECG in accent).
Motion: question fades/rises in; then "word?" and "W · O · R · D vs
E · C · G" sub-line fades in under it as the narration poses the choice.

## s2 — Context
Flow diagram, three nodes: `script.md` → `Kokoro TTS` → `scene WAVs`.
Edges draw left→right with strokeDashoffset as narration walks the pipe.
Below, a "before" line in mono with a strike-through animation:
~~"the E C G feeds the A I"~~ — the old phonetic-spelling pain.

## s3 — Step 01 · The lexicon decides
Chip 01 + title "A lexicon decides". Three token cards slide in sequence,
each mono token + arrow + spoken form:
`NASA → "NASA"` (word) · `ECG → "E C G"` (letters) · `SaaS → "sass"` (custom).
Cards land as narration names each class.

## s4 — Step 02 · Unknowns fail safe
Chip 02 + title "Unknowns fail safe". Mono token `XQJ` → arrow → `X Q J`,
then a warning line (warning color `#d83b01` on light ground):
`WARNING: unknown acronyms spelled letter-by-letter: XQJ`.
Then a small JSON card rises: `tools/pronunciation.local.json` with
`{ "XQJ": "letters" }` — classify and re-run.

## s5 — Step 03 · One shared source file (v2: de-jargoned from "canonical/vendored")
Chip 03 + title "One shared source file". Center node
`shared/tts/tts_pronounce.py` fans out (two drawn edges) to
`explainer-video/scripts/` ("its own exact copy") and `future TTS skill…`.
A badge lands: `cmp ✓ byte-identical` (success `#107c10`) + sub-line
"smoke test enforces sync".

## s6 — Recap + close
One-line recap, then title card: "Write it naturally. It speaks it right."
with footer `mhuot/explainer-video-skill · tts_pronounce.py`. Fade to close.

All numeric timing (scene data-start/duration, audio data-start, JS S1..S6)
comes from `production/assets/audio/durations.json` per the derivation
formula; the three surfaces must agree.
