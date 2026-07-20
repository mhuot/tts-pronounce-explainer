"""Generate generic per-scene explainer narration WAVs with Kokoro.

After its model files are cached, Kokoro-82M inference runs locally without a
network connection. This template writes one 24 kHz WAV per scene plus a
``durations.json`` manifest from which composition timing can be derived.

Replace every placeholder in ``SCENE_NARRATIONS`` before running. Budget
approximately 2.55 words/second at speed 1.1. Write acronyms naturally
(``ECG``, ``NASA``); the sibling ``tts_pronounce.py`` decides word vs
letter-by-letter pronunciation from its lexicon at synthesis time. Unknown
acronyms are spelled letter by letter and reported after the run — classify
them in an optional ``pronunciation.local.json`` beside this script. Avoid
ALL-CAPS emphasis; an all-caps word reads as an acronym.
"""

import json
from collections.abc import Mapping
from pathlib import Path

import numpy as np
import soundfile
from kokoro import KPipeline

from tts_pronounce import load_local_lexicon, prepare_for_tts

OUTPUT_DIRECTORY = (
    Path(__file__).resolve().parent.parent / "production" / "assets" / "audio"
)
SAMPLE_RATE_HZ = 24_000
VOICE_NAME = "af_heart"
SPEECH_SPEED = 1.1
LOCAL_LEXICON_PATH = Path(__file__).with_name("pronunciation.local.json")

# Explainer arc: hook → context → steps 1..3 → recap (script.md, LOCKED).
SCENE_NARRATIONS: list[tuple[str, str]] = [
    (
        "s1_hook",
        "Your narration script says ECG. Should the voice read it as a word, "
        "or spell it out letter by letter?",
    ),
    (
        "s2_context",
        "In this explainer pipeline, every video is source code, and "
        "narration is synthesized locally by Kokoro TTS. Until now, writers "
        "had to spell acronyms phonetically in every script.",
    ),
    (
        "s3_step1",
        "Now a pronunciation lexicon decides. NASA stays a word. ECG is "
        "spelled out. And tricky names get a custom spoken form — like SaaS.",
    ),
    (
        "s4_step2",
        "Anything the lexicon doesn't know falls back to the safe default: "
        "spelled letter by letter, and reported after the run, so you can "
        "classify it in a small project overlay.",
    ),
    (
        "s5_step3",
        "The module is plain standard-library Python. One shared source "
        "file, copied byte for byte into each skill that speaks — and a "
        "smoke test keeps every copy in sync.",
    ),
    (
        "s6_recap",
        "So write scripts naturally. The pipeline says each acronym the "
        "right way — and any fix is one line and a re-render.",
    ),
]


def synthesize_scene(
    pipeline: KPipeline,
    scene_id: str,
    narration_text: str,
    lexicon_overlay: Mapping[str, str],
) -> tuple[float, list[str]]:
    """Synthesize one scene's narration; return (duration seconds, unknown acronyms)."""
    narration_text = narration_text.strip()
    if not narration_text:
        raise ValueError(f"narration is empty for {scene_id}")
    if narration_text.startswith("<") and narration_text.endswith(">"):
        raise ValueError(f"replace the narration placeholder for {scene_id}")

    pronounced = prepare_for_tts(narration_text, lexicon_overlay)
    audio_chunks = [
        chunk_audio
        for _graphemes, _phonemes, chunk_audio in pipeline(
            pronounced.text, voice=VOICE_NAME, speed=SPEECH_SPEED
        )
    ]
    if not audio_chunks:
        raise RuntimeError(f"Kokoro produced no audio for {scene_id}")

    scene_audio = np.concatenate([np.asarray(chunk) for chunk in audio_chunks])
    output_path = OUTPUT_DIRECTORY / f"{scene_id}.wav"
    soundfile.write(output_path, scene_audio, SAMPLE_RATE_HZ)
    duration_seconds = len(scene_audio) / SAMPLE_RATE_HZ
    print(f"{scene_id}: {duration_seconds:.2f}s -> {output_path.name}")
    return duration_seconds, pronounced.unknown


def main() -> None:
    """Generate all scene WAVs and the durations manifest."""
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    lexicon_overlay = load_local_lexicon(LOCAL_LEXICON_PATH)
    pipeline = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")
    scene_durations: dict[str, float] = {}
    unknown_acronyms: set[str] = set()
    for scene_id, narration_text in SCENE_NARRATIONS:
        duration_seconds, unknown = synthesize_scene(
            pipeline, scene_id, narration_text, lexicon_overlay
        )
        scene_durations[scene_id] = duration_seconds
        unknown_acronyms.update(unknown)
    manifest_path = OUTPUT_DIRECTORY / "durations.json"
    manifest_path.write_text(
        json.dumps(scene_durations, indent=2) + "\n", encoding="utf-8"
    )
    total_seconds = sum(scene_durations.values())
    print(f"total narration: {total_seconds:.2f}s -> {manifest_path}")
    if unknown_acronyms:
        tokens = ", ".join(sorted(unknown_acronyms))
        print(f"WARNING: unknown acronyms spelled letter-by-letter: {tokens}")
        print(
            "         classify them in tools/pronunciation.local.json "
            "(or the skill's shared lexicon) and re-run before deriving timing."
        )


if __name__ == "__main__":
    main()
