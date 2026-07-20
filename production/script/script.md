# Script — LOCKED 2026-07-20 (v2)

Revision v2 (owner request): s5 reworded to drop the jargon "vendored" /
"canonical" — now "one shared source file, copied byte for byte". Timing
re-derived from the re-measured s5 WAV.

Written naturally per the skill: acronyms as normally spelled (ECG, TTS,
NASA, SaaS); `tools/tts_pronounce.py` derives every spoken form at synthesis
time. 148 words ≈ 58 s at 2.55 words/s.

## s1_hook (19 words)
Your narration script says ECG. Should the voice read it as a word, or spell it out letter by letter?

## s2_context (28 words)
In this explainer pipeline, every video is source code, and narration is synthesized locally by Kokoro TTS. Until now, writers had to spell acronyms phonetically in every script.

## s3_step1 (23 words)
Now a pronunciation lexicon decides. NASA stays a word. ECG is spelled out. And tricky names get a custom spoken form — like SaaS.

## s4_step2 (30 words)
Anything the lexicon doesn't know falls back to the safe default: spelled letter by letter, and reported after the run, so you can classify it in a small project overlay.

## s5_step3 (28 words)
The module is plain standard-library Python. One shared source file, copied byte for byte into each skill that speaks — and a smoke test keeps every copy in sync.

## s6_recap (21 words)
So write scripts naturally. The pipeline says each acronym the right way — and any fix is one line and a re-render.
