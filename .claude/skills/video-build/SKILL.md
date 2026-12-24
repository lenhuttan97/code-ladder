---
name: video-build
description: Use when a code-ladder storyboard is approved and the video must be built, rendered and checked — voice, word timings, scenes, silences, crossfades, render, loudness, subtitles — or when a rendered video has hard cuts, long silences, missing sound, clipped first words, blank frames or failed loudness.
---

# video-build — approved storyboard → checked MP4 (Steps 12–22)

Process owner: `docs/specs/2026-12-19-video-skills.md` ("Quy trình"). This is
the SDD **Implement** phase; it ends at the ⛔ of Step 22. Before Step 12,
`PLAN-<fmt>.md` must show Step 11 `done`. Update the plan row after every step;
only the lead sets `done`, with the evidence line.

Names used below:

```sh
REPO=$(git rev-parse --show-toplevel); REPO=${REPO%/video-engine}   # video-engine/ is its own Git repository
HF="node $REPO/.claude/skills/hyperframes/scripts/plugin-cli.mjs"   # = npx hyperframes
PROD=$REPO/video-engine/productions/<group>/<track>/<nnn>-<slug>
P=$PROD/<fmt>                                    # the HyperFrames project
OUTDIR=$REPO/video-engine/out/<group>/L<n>-<level>   # same level folder name as in tracks/, e.g. out/llm/L0-beginner
OUT=$OUTDIR/<group>-<track>-<nnn>-<slug>-<fmt>       # final name, no extension
mkdir -p $OUTDIR
cd $REPO/video-engine/tools                      # uv commands run here
```

Never write a render directly in `video-engine/out/`. Sample renders (scene
gallery, trial cuts) go to `video-engine/out/demo/`. When you work in a
worktree, copy the final files to the same subfolder of the main checkout.

## Fast path: Steps 12–16 from the storyboard

When every scene of the video is written in `STORYBOARD-<fmt>.md` (slots with
`at` anchors), one command does Steps 12–15, then `xfade` is Step 16:

```sh
uv run python -m video_tools.build_project $PROD <fmt>   # voice, timings, scenes, index.html, real durations
uv run python -m video_tools.xfade $P                    # once after each build
```

It can run again after any storyboard change: `index.html` is generated, never
edited by hand, and unchanged lines keep their recording. Column `khop` is the
share of script words whisper heard; under 70 % read `assets/transcript.json`.
Use the manual steps below only for a project with hand-made scenes.

## Steps

| Step | Do | Done when (go on) | Not met |
|---|---|---|---|
| 12 | Voice: `cd $REPO/video-engine/voice && uv run python tts.py $PROD/assets/voice-<fmt>.txt $P/assets/voice.wav --voice "Hải Đăng"`. Then add a 0.2 s lead-in: `ffmpeg -i voice.wav -af adelay=200:all=1 voice-lead.wav` and use `voice-lead.wav`. | wav exists; length in the Step 3 range | script too long: back to `video-script` Step 3 |
| 13 | Word timings: copy `$PROD/assets/transcript.json` aside first (transcribe overwrites it), then `cd $P && $HF transcribe assets/voice-lead.wav --model small --language vi`. Keep the script's spelling, take only the times; save the result as `$P/assets/words.json` (`[{id,text,start,end}]`). | word count = script word count; the old `transcript.json` restored (`git checkout -- assets/transcript.json` if tracked) | misread words: re-record the line (Step 12) |
| 14 | Scenes: copy each needed scene from `$REPO/video-engine/scenes/hyperframes/<scene>/` into `$P/<scene>/`. **A scene already customized in this project is never overwritten**: `git merge-file -p <ours> <old source> <new source>`, keep ours for texts/sizes/timings, theirs for colors/wide layout; `node --check` each script. For 16:9 set each scene root to `data-width="1920" data-height="1080"`. Fill host `data-variable-values`; captions host gets `{"captions": "<JSON string of [{id,text,start,end}]>"}` (short video only). Long video: no captions host at all. Intro host: `{"intro-mode": "short"}` 1.5 s or `"long"` 3.6 s. Every scene's inner `#<scene>-clip` `data-duration` = its host's. Voice is `<audio id="voice" ... src="assets/voice-lead.wav">` (`retime` needs that id). No `<audio id="bgm">`. | `$HF check --json` → `ok: true` | restore the backup, fix one scene at a time |
| 15 | Back up `cp $P/index.html $P/index.pre-retime.html`. Cut silences: `uv run python -m video_tools.retime $P --tail 0.8 --last-tail 2.5` (long video, no captions host: add `--words $P/assets/words.json`). It writes `assets/voice-retimed.wav` and `assets/words-retimed.json`. | `ffmpeg -nostats -i <voice-retimed.wav> -af silencedetect=n=-45dB:d=1 -f null -` shows no gap except intended ones | raise `--tail` / `--last-tail` |
| 16 | Back up `cp $P/index.html $P/index.pre-xfade.html`. Crossfades: `uv run python -m video_tools.xfade $P` — **once, after Step 15** (a second run is refused). | prints `N diem cat hoa canh`, N = scenes − 1 − (intro) | `cp $P/index.pre-xfade.html $P/index.html`, re-run |
| 17 | `cd $P && $HF check --json`; `$HF snapshot --at <every cut start + 0.2, middle of every scene> --no-end -o <dir>`; lead opens the contact sheet. | `ok: true`; no `dead_stretch`, `text_box_overflow`, `line_unread` warnings (`outside_safe_zone` is only noted); lead sees two scenes blended at each cut, no overlapped text, no empty frame | back to Step 14 (scene) or `video-storyboard` Step 8 (layout) |
| 18 | `cd $P && $HF render -o $OUT-raw.mp4` | `ffprobe` shows 1080×1920 (short) / 1920×1080 (long) and the root duration | quote the error |
| 19 | `uv run python -m video_tools.frame_check $OUT-raw.mp4 --format <tiktok\|youtube>` | prints `OK` | back to Step 17 |
| 20 | `uv run python -m video_tools.loudness master $OUT-raw.mp4 $OUT.mp4`, then delete `$OUT-raw.mp4` | prints `[DAT]` (I −14 ±1 LUFS, TP ≤ −1.5 dBTP) | report the line verbatim; never hand-tune gain. Lead: lower the loudest SFX `data-volume` (or fix the tool with a test), re-render from Step 18 |
| 21 | Long video only: `uv run python -m video_tools.srt $P/assets/words-retimed.json $OUT.srt` and no captions host in `index.html`. Short video: set `skipped`. | cue count > 0; last cue ends before the video ends | re-run after any retime |
| 22 ⛔ | Lead checks independently (below), then sends Q the numbers and the file paths. | all checks pass; Q approves; `lesson.md` → `status: recorded` | back to the step that failed |

## Step 22: the lead's own checks

```sh
F=$OUT.mp4
uv run python -c "from pathlib import Path; from video_tools.loudness import measure_loudness; print(measure_loudness(Path('$F')))"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $F
ffmpeg -nostats -i $F -af silencedetect=n=-45dB:d=1 -f null - 2>&1 | grep silence_     # first silence ends ≥ 0.2 s; no others unless intended
ffmpeg -nostats -ss <cut> -t 0.45 -i $F -af volumedetect -f null - 2>&1 | grep max_volume   # whoosh at each cut
ffmpeg -v error -ss <t> -i $F -frames:v 1 -vf scale=300:-1 <png>                         # frames at every cut + intro
```

Report numbers, not "looks fine". A worker's "done" is not evidence.

## Delegating a step to a worker

Workers run free models: give one step at a time with absolute paths, the exact
command, the "done when" line and "if it fails: stop and send the error
verbatim". Back up any file the step edits first. Write long instructions to a
task file and send its path with `hc send`. Wait with `hc wait`, read with
`hc read`, then verify with the step's own command before setting `done`.
Three failures of one step → Sonnet subagent.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| Hard cut, no sound at the cut | Step 16 skipped | `xfade` |
| Silence > 1 s between lines | Step 15 skipped or wrong order | `cp index.pre-retime.html index.html` (no backup: back to Step 14), `retime`, then `xfade` |
| Content vanishes before the cut, empty frame | inner clip shorter than host | clip `data-duration` = host |
| First word clipped | no 0.2 s lead-in | `adelay=200` (Step 12) |
| Customized scene lost its changes | scene copied over | `git merge-file` (Step 14) |
| `transcript.json` changed in git | transcribe overwrote it | restore it (Step 13) |
| `[NGUONG]` | mix peaks; tool limit | report; do not lower gain by hand |
| Long video with burned captions | captions host kept | remove host, export `.srt` |

Broken outputs (wrong order, hand-tuned gain): rename to `.bad`, ask Q before deleting.

Done = Step 22 approved; files `$OUT.mp4` (+ `$OUT.srt` for long); the video
has a row in `INDEX.md`, "Video đã render" (add it after Step 20, update its
status after Step 22).
