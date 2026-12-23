#!/usr/bin/env bash
# One video, two commands. Each stops at the first step that fails and says which one.
#   video.sh build  <group>/<track> <nnn>-<slug> <tiktok|youtube>   Steps 5, 10, 12-17: voice, scenes, crossfades, check, review sheets
#   video.sh render <group>/<track> <nnn>-<slug> <tiktok|youtube>   Steps 18-22: render, frame check, loudness, subtitles, measurements
set -euo pipefail

[ $# -eq 4 ] || { sed -n '2,4p' "$0"; exit 2; }
MODE=$1 TRACK=$2 SLUG=$3 FMT=$4
REPO=$(cd "$(dirname "$0")/../.." && pwd)
HF=(node "$REPO/.claude/skills/hyperframes/scripts/plugin-cli.mjs")
PROD=$REPO/video-engine/productions/$TRACK/$SLUG
P=$PROD/$FMT
LEVEL=$(basename "$(dirname "$(ls -d "$REPO"/tracks/"$TRACK"/L*/"$SLUG")")")
OUTDIR=$REPO/video-engine/out/${TRACK%%/*}/$LEVEL
NAME=${TRACK//\//-}-$SLUG-$FMT
OUT=$OUTDIR/$NAME
REVIEW=$REPO/video-engine/out/review/$NAME
STEP=start
trap 'echo "FAILED at step: $STEP"' ERR
step() { STEP=$1; echo "== $1"; }
cd "$REPO/video-engine/tools"

build() {
  [ -d "$P" ] || { step "5 scaffold"; uv run python -m video_tools.scaffold "$TRACK" "$SLUG" "$FMT" "$REPO"; }
  step "10 storyboard"
  uv run python -m video_tools.fill_storyboard "$PROD/STORYBOARD-$FMT.md"
  uv run python -m video_tools.check_storyboard "$PROD/STORYBOARD-$FMT.md"
  step "12-15 build_project (voice takes some minutes)"
  uv run python -m video_tools.build_project "$PROD" "$FMT"
  step "16 xfade"
  uv run python -m video_tools.xfade "$P"
  step "17 check"
  mkdir -p "$REVIEW"
  (cd "$P" && "${HF[@]}" check --json) > "$REVIEW/check.json" || true
  python3 - "$REVIEW/check.json" <<'PY'
import json, sys
text = open(sys.argv[1], encoding="utf-8").read()
report = json.loads(text[text.index("{"):])
seen = {}
def walk(node):
    if isinstance(node, dict):
        if "severity" in node and "code" in node:
            seen.setdefault((node["severity"], node["code"]), str(node.get("message", ""))[:160])
        for value in node.values():
            walk(value)
    elif isinstance(node, list):
        for value in node:
            walk(value)
walk(report)
for (severity, code), message in sorted(seen.items()):
    print(f"{severity} {code}: {message}")
print("check ok:", report.get("ok"))
sys.exit(0 if report.get("ok") else 1)
PY
  step "17 review sheets"
  (cd "$P" && "${HF[@]}" snapshot --review -o "$REVIEW/frames") | tail -3
  echo "BUILD OK $NAME. Look at every sheet: $REVIEW/frames"
}

render() {
  mkdir -p "$OUTDIR"
  step "18 render"
  (cd "$P" && "${HF[@]}" render --quiet -o "$OUT-raw.mp4")
  step "19 frame_check"
  uv run python -m video_tools.frame_check "$OUT-raw.mp4" --format "$FMT"
  step "20 loudness"
  uv run python -m video_tools.loudness master "$OUT-raw.mp4" "$OUT.mp4"
  rm "$OUT-raw.mp4"
  if [ "$FMT" = youtube ]; then
    step "21 srt"
    uv run python -m video_tools.srt "$P/assets/words.json" "$OUT.srt"
  fi
  step "22 measurements"
  ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 "$OUT.mp4"
  echo "silences over 1 s (only the last one, and a 'hold', are intended):"
  ffmpeg -nostdin -nostats -i "$OUT.mp4" -af silencedetect=n=-45dB:d=1 -f null - 2>&1 | grep -o 'silence_.*' || echo none
  echo "RENDER OK $OUT.mp4"
}

case $MODE in
  build) build ;;
  render) render ;;
  *) sed -n '2,4p' "$0"; exit 2 ;;
esac
