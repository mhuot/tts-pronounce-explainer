# Research brief — TTS acronym-pronunciation layer explainer

Subject: PR #4 in `mhuot/explainer-video-skill` (merge commit `b5c5195`,
feature commit `3217648`), merged 2026-07-20. Every claim below is sourced
from the repository itself.

| # | Claim | Source |
| --- | --- | --- |
| 1 | Before the change, script authors had to spell acronyms phonetically in narration ("E C G", "A I") | SKILL.md diff, pre-change line: "Write acronyms spaced for TTS ('E C G', 'A I')" |
| 2 | Narration is synthesized locally by Kokoro TTS (voice `af_heart`, speed 1.1, 24 kHz WAV per scene) | `scripts/tts_generate.py`, SKILL.md Tool profiles |
| 3 | A lexicon of directives decides the spoken form: `"word"` (NASA), `"letters"` (ECG → E C G), literal replacement (`"NGINX": "engine X"`, `"SaaS": "sass"`), `/…/` misaki phoneme override | `shared/tts/tts_pronounce.py` DEFAULT_LEXICON + module docstring |
| 4 | Unknown all-caps tokens are deterministically spelled letter by letter (safe default) and reported after the run | `tts_pronounce.py` `_resolve`; `tts_generate.py` aggregated WARNING |
| 5 | Projects specialize via an optional `tools/pronunciation.local.json` overlay whose entries win over defaults | `load_local_lexicon` + `prepare_for_tts(overlay=...)` |
| 6 | The module is stdlib-only and idempotent; transforms survive re-runs | module imports (json/re/sys only); self-test "idempotent" case |
| 7 | One canonical file (`shared/tts/tts_pronounce.py`) is vendored byte-identically into each skill; the smoke test enforces sync via `cmp` and runs the 19-case `--self-test` | `smoke_test.sh` vendored-copy sync section |
| 8 | Both narration and on-screen text are now written naturally ("ECG", not "E C G") | SKILL.md post-change script-budget paragraph |
| 9 | The design premise: the entire video is source code; any fix is a one-line edit and a re-render | SKILL.md operating premise (Idan Shimon method credit) |

Conservative-claims note: no product/outcome promises are made; all claims
are mechanical facts about the code. Not a clinical/regulated subject.
