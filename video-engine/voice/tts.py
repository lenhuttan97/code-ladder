"""Vietnamese voice-over with VieNeu-TTS, on CPU.

Usage (from video-engine/voice/):
    uv run python tts.py --list-voices
    uv run python tts.py <script.txt> <out.wav> [--voice "Hải Đăng"] [--temperature 0.8]
    uv run python tts.py <script.txt> <out-dir> --lines
        one wav per non-empty line, named by its text, so unchanged lines are not recorded again
"""

import argparse
import hashlib
import sys
from pathlib import Path

from vieneu import Vieneu


def line_wav_name(line: str, voice: str) -> str:
    """Same rule as video_tools.build_project.line_wav_name: keep both in step."""
    return hashlib.sha1(f"{voice}|{line}".encode()).hexdigest()[:16] + ".wav"


def main() -> int:
    parser = argparse.ArgumentParser(description="Text file to Vietnamese speech (.wav).")
    parser.add_argument("text_file", nargs="?", type=Path, help="UTF-8 text to read aloud")
    parser.add_argument("out_wav", nargs="?", type=Path, help="output .wav path")
    parser.add_argument("--voice", default="Hải Đăng", help="preset voice name (default: Hải Đăng)")
    parser.add_argument("--temperature", type=float, default=0.8,
                        help="lower: steadier, flatter; higher: livelier, more slips (default 0.8)")
    parser.add_argument("--lines", action="store_true", help="out_wav is a folder: one wav per line")
    parser.add_argument("--list-voices", action="store_true", help="print preset voices and exit")
    args = parser.parse_args()

    if not args.list_voices and (args.text_file is None or args.out_wav is None):
        parser.error("text_file and out_wav are required")

    if args.text_file is not None:
        text = args.text_file.read_text(encoding="utf-8").strip()
        if not text:
            parser.error(f"{args.text_file} is empty")

    if args.lines:
        args.out_wav.mkdir(parents=True, exist_ok=True)
        lines = {line_wav_name(ln.strip(), args.voice): ln.strip() for ln in text.splitlines() if ln.strip()}
        missing = {name: ln for name, ln in lines.items() if not (args.out_wav / name).exists()}
        if missing:
            tts = Vieneu()
            for name, line in missing.items():
                tts.save(tts.infer(line, voice=args.voice, temperature=args.temperature), args.out_wav / name)
        print(f"{args.out_wav}: {len(missing)} recorded, {len(lines) - len(missing)} kept")
        return 0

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
