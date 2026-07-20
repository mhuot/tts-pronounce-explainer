# Self-review — explainer-v2.mp4 (2026-07-20)

## v2 revision (owner request: de-jargon "vendored")

- s5 narration: "One canonical file, vendored byte for byte…" → "One shared
  source file, copied byte for byte…"; s5 title "One canonical copy" → "One
  shared source file"; node sub-label "vendored copy" → "its own exact copy".
- s5 WAV re-measured 10.53 s → 10.32 s; timing re-derived from s5 onward
  (S6 50.49 → 50.28, TOTAL 59.00 → 58.80). Scenes 1–4 and 6 durations
  identical (deterministic Kokoro), untouched.
- Re-validated: lint 0 errors, check passed (contrast 20/20 AA), s5 snapshot
  and v2 render frames (t=45, t=52) viewed clean.
- v2 measured: duration 58.837 s (plan 58.80, ✓ ±0.1), max_volume −6.5 dB.

# v1 self-review — explainer-v1.mp4 (2026-07-20)

## Plan vs. measured

| Check | Plan | Measured | Verdict |
| --- | --- | --- | --- |
| Duration | 59.00 s | 59.029 s (ffprobe) | ✓ within ±0.1 s |
| Video | 1920×1080 H.264 30 fps | h264, 1920×1080, 30/1 | ✓ |
| Audio | AAC narration, track 7 only | aac stream present, audible | ✓ |
| Peak level | < 0 dB | max_volume −6.5 dB, mean −29.3 dB | ✓ |
| Size / bitrate | — | 3.87 MB @ 524 kb/s | sane for 59 s |

## Validation ladder

- `lint`: 0 errors, 1 warning (`timeline_track_too_dense`, stylistic — single-file
  composition matches the skill's own skeleton pattern; accepted)
- `check`: 0 runtime / 0 layout (9 samples) / 0 motion errors; contrast 20/20 WCAG AA
- Fonts alias deterministically: Segoe UI → Roboto, SF Mono/Menlo → JetBrains Mono

## Frame QA (viewed, from the rendered MP4 + pre-render snapshots)

- t=3: hook question + first option, clean center composition
- t=15 / 17.5: pipeline flow fully drawn; phonetic "before" line struck through
- t=24 / 28.3: lexicon cards land in narration order (NASA/ECG, then SaaS)
- t=30 / 38.5: scene 4 header first, then XQJ → X Q J, WARNING line, overlay JSON card
- t=45 / 49: canonical fan-out drawn; `cmp ✓ byte-identical` badge with sub-line
- t=54.7 / 57: recap + repo footer; fade-out starts 58.1
- No clipping, no unintended overlap, no contrast issues in any viewed frame

## Dogfood note

The narration for this video was itself processed by `tts_pronounce.py`
(the subject of the video): ECG/TTS/AI spoken letter-by-letter, NASA as a
word, SaaS as "sass". The run reported **zero unknown acronyms**, so no
`pronunciation.local.json` overlay was needed.

## Known limitations

- Narration-only (no music) per decision log.
- Master is not loudness-normalized for YouTube (−14 LUFS derivative can be
  produced later per SKILL.md packaging stage if publication is requested).
