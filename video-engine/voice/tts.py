"""Vietnamese voice-over with VieNeu-TTS, on CPU.

Usage (from video-engine/voice/):
    uv run python tts.py --list-voices
    uv run python tts.py <script.txt> <out.wav> [--voice "Hải Đăng"] [--temperature 0.8]
"""

import argparse
import sys
from pathlib import Path

from vieneu import Vieneu


def main() -> int:
    parser = argparse.ArgumentParser(description="Text file to Vietnamese speech (.wav).")
    parser.add_argument("text_file", nargs="?", type=Path, help="UTF-8 text to read aloud")
    parser.add_argument("out_wav", nargs="?", type=Path, help="output .wav path")
    parser.add_argument("--voice", default="Hải Đăng", help="preset voice name (default: Hải Đăng)")
    parser.add_argument("--temperature", type=float, default=0.8,
                        help="lower: steadier, flatter; higher: livelier, more slips (default 0.8)")
    parser.add_argument("--list-voices", action="store_true", help="print preset voices and exit")
    args = parser.parse_args()

    if not args.list_voices and (args.text_file is None or args.out_wav is None):
        parser.error("text_file and out_wav are required")

    if args.text_file is not None:
        text = args.text_file.read_text(encoding="utf-8").strip()
        if not text:
            parser.error(f"{args.text_file} is empty")

    tts = Vieneu()

    if args.list_voices:
        for label, _name in tts.list_preset_voices():
            print(label)
        return 0

    # infer() splits long text into chunks itself (max_chars=256).
    audio = tts.infer(text, voice=args.voice, temperature=args.temperature)
    args.out_wav.parent.mkdir(parents=True, exist_ok=True)
    tts.save(audio, args.out_wav)
    print(f"{args.out_wav}: {len(audio) / 48_000:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
