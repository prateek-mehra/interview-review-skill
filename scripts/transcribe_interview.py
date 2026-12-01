"""Transcribe an interview recording locally with mlx-whisper (Apple silicon).

Usage:
    python scripts/transcribe_interview.py <audio file> <slug> [--out interviews] [--model REPO]

Writes <out>/<slug>/transcript.txt (one "[hh:mm:ss] text" line per segment)
and <out>/<slug>/transcript.json (raw segments). Audio never leaves the machine.
"""
import argparse
import json
from pathlib import Path

import mlx_whisper

DEFAULT_MODEL = "mlx-community/whisper-large-v3-turbo"
# Biases the decoder toward technical spellings. Edit for non-engineering interviews.
PROMPT = (
    "Technical job interview. API, REST, gRPC, database, SQL, NoSQL, sharding, "
    "replication, cache, Redis, Kafka, queue, load balancer, microservices, "
    "CAP theorem, consistency, availability, latency, QPS, Python, algorithm."
)


def stamp(seconds: float) -> str:
    s = int(seconds)
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("audio", type=Path, help="recording (mp3, m4a, wav, ... anything ffmpeg reads)")
    p.add_argument("slug", help="folder name for this interview, e.g. company-r1")
    p.add_argument("--out", type=Path, default=Path("interviews"), help="parent folder (default: ./interviews)")
    p.add_argument("--model", default=DEFAULT_MODEL, help=f"MLX Whisper model (default: {DEFAULT_MODEL})")
    p.add_argument("--language", default="en", help="spoken language code (default: en)")
    args = p.parse_args()

    audio = args.audio.expanduser()
    if not audio.is_file():
        p.error(f"no such file: {audio}")
    out = args.out.expanduser() / args.slug
    out.mkdir(parents=True, exist_ok=True)

    result = mlx_whisper.transcribe(
        str(audio),
        path_or_hf_repo=args.model,
        language=args.language,
        initial_prompt=PROMPT,
        condition_on_previous_text=False,  # avoids repetition loops on long audio
        verbose=False,
    )
    segments = [
        {"start": round(s["start"], 2), "end": round(s["end"], 2), "text": s["text"].strip()}
        for s in result["segments"]
    ]
    (out / "transcript.json").write_text(json.dumps(segments, indent=1))
    (out / "transcript.txt").write_text(
        "\n".join(f"[{stamp(s['start'])}] {s['text']}" for s in segments) + "\n"
    )
    print(f"{len(segments)} segments -> {out / 'transcript.txt'}")


if __name__ == "__main__":
    main()
