# Proposal — "How the pipeline learns to say ECG"

- **Shape**: concept explainer (how a system works, step by step)
- **Duration target**: ~60 s (≈150 words at 2.55 words/s, Kokoro `af_heart` speed 1.1)
- **Theme**: light neutral ground, single blue accent `#0078d4`, Segoe UI/system sans + mono for code tokens
- **Music**: none — narration only (concept explainer, calm pacing)
- **Meta-angle**: the video dogfoods its subject — every acronym heard in the
  narration (ECG, TTS, NASA, SaaS) is pronounced by the very module the video
  explains.

## Scene list

| # | Scene | Role | Visual | ~Words |
| --- | --- | --- | --- | --- |
| 1 | Hook | The question | Big centered question; "ECG" highlighted in accent | 19 |
| 2 | Context | Where this sits, the old pain | Pipeline flow: script → Kokoro TTS → WAV; strikethrough "E C G" spelling | 28 |
| 3 | Step 01 — the lexicon | Directive types | Step chip 01; three token cards: NASA → word, ECG → letters, SaaS → "sass" | 23 |
| 4 | Step 02 — unknowns | Safe default + report | Step chip 02; unknown token "XQJ" → spelled out + WARNING line → overlay JSON card | 30 |
| 5 | Step 03 — one canonical copy | Vendoring + sync | Step chip 03; canonical file node fanning out to skills; "cmp ✓ byte-identical" badge | 27 |
| 6 | Recap + close | Summary + title card | One-line recap; title card "explainer-video-skill · tts_pronounce.py" | 21 |

Total ≈ 148 words → ≈58 s narration + scene padding → ≈62 s video.
