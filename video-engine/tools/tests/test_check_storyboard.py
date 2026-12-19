import json
import math
import struct
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path

from video_tools.storyboard import Storyboard, Scene, parse_storyboard
from video_tools.check_storyboard import check_storyboard, Issue

FIXTURES = Path(__file__).resolve().parent / "fixtures"
CATALOG = json.loads((FIXTURES / "catalog.json").read_text(encoding="utf-8"))
INDEX = json.loads((FIXTURES / "index.json").read_text(encoding="utf-8"))
REPO = FIXTURES
LIBRARY_ROOT = FIXTURES / "library"


def sb(scenes, level="L1", fmt="tiktok"):
    return Storyboard(globals={"format": fmt, "level": level, "catalog_version": 1}, scenes=list(scenes))


def scene(number, title, type_, duration, slots=None, beats=None, sound=None):
    return Scene(
        number=number,
        title=title,
        type=type_,
        duration_s=float(duration),
        slots=dict(slots or {}),
        beats=list(beats or []),
        sound=list(sound or []),
    )


def codes(sb_, level="L1", fmt="tiktok", final=False, library_root=LIBRARY_ROOT, voice_wav=None):
    return [i.code for i in check_storyboard(sb_, CATALOG, INDEX, REPO, library_root, final=final, voice_wav=voice_wav)]


_CLICK_WAV = LIBRARY_ROOT / "sfx" / "sfx__ui__click__v1.wav"


def setUpModule():
    """Tạo fixture wav click trong kho test nếu chưa có (không phụ thuộc test_library).

    Viết bằng stdlib `wave` để không phụ thuộc ffmpeg, đảm bảo module này chạy
    độc lập bất kể thứ tự chạy test hay file wav có bị xóa.
    """
    _CLICK_WAV.parent.mkdir(parents=True, exist_ok=True)
    if not _CLICK_WAV.exists():
        _write_sine_wav(_CLICK_WAV, 0.5, 440.0)


def _write_sine_wav(path: Path, seconds: float, freq: float = 440.0) -> None:
    """Ghi một file WAV mono 16-bit 48 kHz chứa tín hiệu sine (không im lặng)."""
    sample_rate = 48000
    n_frames = int(sample_rate * seconds)
    amplitude = 3000
    frames = b"".join(
        struct.pack("<h", int(amplitude * math.sin(2 * math.pi * freq * i / sample_rate)))
        for i in range(n_frames)
    )
    with wave.open(str(path), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        wav.writeframes(frames)


def _voice_wav(seconds: float) -> Path:
    """Tạo file WAV có độ dài `seconds` giây qua ffmpeg lavfi, trả về đường dẫn."""
    tmp = Path(tempfile.mkdtemp())
    wav = tmp / "voice.wav"
    subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-y", "-f", "lavfi", "-i",
            f"sine=f=440:d={seconds}", "-ar", "48000", "-ac", "1", str(wav),
        ],
        capture_output=True,
        check=True,
    )
    return wav


def _probe_duration(path: Path) -> float:
    out = subprocess.run(
        [
            "ffprobe", "-hide_banner", "-v", "error", "-show_entries",
            "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path),
        ],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    return float(out)


class TestCheckStoryboard(unittest.TestCase):
    def test_unknown_scene_type(self):
        self.assertEqual(codes(sb([scene(1, "X", "nonexistent__type", 8, slots={})])).count("unknown_scene_type"), 1)

    def test_scene_not_allowed_for_level(self):
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "C",
                            "code",
                            8,
                            slots={"code.file": "Main.java", "code.highlight": "3", "code.lang": "java"},
                        )
                    ],
                    level="L0",
                )
            ).count("scene_not_allowed_for_level"),
            1,
        )

    def test_missing_required_slot(self):
        self.assertEqual(codes(sb([scene(1, "C", "code", 8, slots={})])).count("missing_required_slot"), 1)

    def test_unknown_asset_id(self):
        self.assertEqual(
            codes(sb([scene(1, "H", "hook", 8, slots={"hook.text": "X", "hook.icon": "nonexistent__asset__x__v1"})])).count(
                "unknown_asset_id"
            ),
            1,
        )

    def test_asset_file_missing(self):
        self.assertEqual(
            codes(sb([scene(1, "H", "hook", 8, slots={"hook.text": "X", "hook.icon": "asset__missing__file__v1"})])).count(
                "asset_file_missing"
            ),
            1,
        )

    def test_asset_not_monetizable(self):
        self.assertEqual(
            codes(
                sb([scene(1, "H", "hook", 8, slots={"hook.text": "X", "hook.icon": "asset__not-monetizable__v1"})])
            ).count("asset_not_monetizable"),
            1,
        )

    def test_asset_deprecated(self):
        self.assertEqual(
            codes(sb([scene(1, "H", "hook", 8, slots={"hook.text": "X", "hook.icon": "asset__deprecated__v1"})])).count(
                "asset_deprecated"
            ),
            1,
        )

    def test_new_asset_pending_warning(self):
        self.assertEqual(
            codes(sb([scene(1, "H", "hook", 8, slots={"hook.text": "X", "hook.icon": "NEW: mô tả tài sản mới"})])).count(
                "new_asset_pending"
            ),
            1,
        )

    def test_new_asset_pending_error_with_final(self):
        self.assertEqual(codes(sb([scene(1, "H", "hook", 8, slots={"hook.text": "X", "hook.icon": "NEW: mô tả tài sản mới"})]), final=True).count("new_asset_pending"), 1)

    def test_asset_list_new_is_pending_not_unknown(self):
        # NEW: bên trong danh sách asset[] -> new_asset_pending (warning), KHONG unknown_asset_id
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "A",
                            "analogy",
                            8,
                            slots={
                                "analogy.illustration": '["NEW: illus__object__locker__v1"]',
                                "analogy.label": "X",
                            },
                        )
                    ]
                )
            ).count("new_asset_pending"),
            1,
        )
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "A",
                            "analogy",
                            8,
                            slots={
                                "analogy.illustration": '["NEW: illus__object__locker__v1"]',
                                "analogy.label": "X",
                            },
                        )
                    ]
                )
            ).count("unknown_asset_id"),
            0,
        )

    def test_asset_list_new_is_error_with_final(self):
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "A",
                            "analogy",
                            8,
                            slots={"analogy.illustration": '["NEW: illus__object__locker__v1"]'},
                        )
                    ]
                ),
                final=True,
            ).count("new_asset_pending"),
            1,
        )

    def test_path_slot_missing_file(self):
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "C",
                            "code",
                            8,
                            slots={
                                "code.file": "nonexistent/Hello.java",
                                "code.highlight": "3",
                                "code.lang": "java",
                            },
                        )
                    ]
                )
            ).count("path_slot_missing_file"),
            1,
        )

    def test_scene_duration_out_of_range(self):
        self.assertEqual(
            codes(sb([scene(1, "T", "title", 14, slots={"title.kicker": "K", "title.title": "T"})])).count(
                "scene_duration_out_of_range"
            ),
            1,
        )

    def test_intro_short_and_long_durations_allowed(self):
        short = sb([scene(1, "I", "intro", 1.5, slots={"intro.mode": "short"})])
        long_ = sb([scene(1, "I", "intro", 3.6, slots={"intro.mode": "long"})], fmt="youtube")
        self.assertNotIn("scene_duration_out_of_range", codes(short))
        self.assertNotIn("scene_duration_out_of_range", codes(long_))
        self.assertNotIn("unknown_scene_type", codes(short))

    def test_sfx_too_dense(self):
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(1, "H1", "hook", 8, slots={"hook.text": "A"}, sound=["sfx__ui__click__v1 @ 7.0s"]),
                        scene(2, "H2", "hook", 8, slots={"hook.text": "B"}, sound=["sfx__ui__click__v1 @ 1.0s"]),
                    ]
                )
            ).count("sfx_too_dense"),
            1,
        )

    def test_empty_storyboard(self):
        issues = check_storyboard(sb([]), CATALOG, INDEX, REPO, LIBRARY_ROOT, final=False)
        self.assertEqual([i.code for i in issues].count("empty_storyboard"), 1)
        self.assertTrue(all(i.scene is None for i in issues if i.code == "empty_storyboard"))

    def test_valid_storyboard_has_no_issues(self):
        self.assertEqual(
            check_storyboard(
                sb(
                    [
                        scene(1, "H", "hook", 8, slots={"hook.text": "Java"}, sound=["sfx__ui__click__v1 @ 1.0s"]),
                        scene(2, "T1", "title", 12, slots={"title.kicker": "K", "title.title": "T1"}),
                        scene(
                            3,
                            "C1",
                            "code",
                            12,
                            slots={
                                "code.file": "Main.java",
                                "code.highlight": "3-5",
                                "code.lang": "java",
                                "code.output": "3",
                            },
                            sound=["bgm__lofi__under-voice__v1 @ 5.0s"],
                        ),
                        scene(
                            4,
                            "C2",
                            "code",
                            12,
                            slots={
                                "code.file": "Main.java",
                                "code.highlight": "8-9",
                                "code.lang": "java",
                                "code.output": "4",
                            },
                        ),
                        scene(5, "T2", "title", 12, slots={"title.kicker": "K", "title.title": "T2"}),
                    ],
                    fmt="tiktok",
                ),
                CATALOG,
                INDEX,
                REPO,
                LIBRARY_ROOT,
                final=False,
            ),
            [],
        )

    def test_parse_valid_storyboard(self):
        sb_ = parse_storyboard(FIXTURES / "valid.md")
        self.assertEqual(sb_.globals["format"], "tiktok")
        self.assertEqual(sb_.globals["level"], "L1")
        self.assertEqual(len(sb_.scenes), 1)
        s = sb_.scenes[0]
        self.assertEqual(s.number, 1)
        self.assertEqual(s.title, "Hook")
        self.assertEqual(s.type, "hook")
        self.assertEqual(s.duration_s, 8.0)
        self.assertEqual(s.slots, {"hook.text": "Java"})
        self.assertEqual(s.sound, ["sfx__ui__click__v1 @ 1.0s"])

    def test_issue_is_dataclass_with_level_scene_code_message(self):
        i = Issue(level="error", scene=2, code="unknown_scene_type", message="x")
        self.assertEqual(i.level, "error")
        self.assertEqual(i.scene, 2)
        self.assertEqual(i.code, "unknown_scene_type")
        self.assertEqual(i.message, "x")

    def test_sound_cue_anchor_word_does_not_crash(self):
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "H",
                            "hook",
                            10,
                            slots={"hook.text": "X"},
                            sound=['sfx__ui__click__v1 @ "class"'],
                        )
                    ],
                    fmt="youtube",
                )
            ),
            [],
        )

    def test_anchor_cues_skipped_in_density(self):
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(1, "H1", "hook", 8, slots={"hook.text": "A"}, sound=['sfx__ui__click__v1 @ "class"']),
                        scene(2, "H2", "hook", 8, slots={"hook.text": "B"}, sound=['sfx__ui__click__v1 @ "class"']),
                    ]
                )
            ).count("sfx_too_dense"),
            0,
        )

    def test_voice_length_mismatch_over_10_percent(self):
        voice = _voice_wav(10.0)
        # tong thoi luong 12s, chenh lech 2s/10s = 20% > 10% -> canh bao
        scenes = [
            scene(1, "H", "hook", 6.0, slots={"hook.text": "A", "hook.icon": "sfx__ui__click__v1"}),
            scene(2, "C", "code", 6.0, slots={"code.file": "Main.java", "code.highlight": "3", "code.lang": "java"}),
        ]
        self.assertEqual(codes(sb(scenes), voice_wav=voice).count("voice_length_mismatch"), 1)

    def test_voice_length_mismatch_within_10_percent(self):
        voice = _voice_wav(10.0)
        # tong thoi luong 9.5s, chenh lech 0.5s/10s = 5% <= 10% -> khong canh bao
        scenes = [
            scene(1, "H", "hook", 4.75, slots={"hook.text": "A"}),
            scene(2, "C", "code", 4.75, slots={"code.file": "Main.java", "code.highlight": "3", "code.lang": "java"}),
        ]
        self.assertEqual(codes(sb(scenes), voice_wav=voice).count("voice_length_mismatch"), 0)

    def test_voice_length_mismatch_no_voice(self):
        scenes = [
            scene(1, "H", "hook", 12.0, slots={"hook.text": "A"}),
        ]
        self.assertEqual(codes(sb(scenes)).count("voice_length_mismatch"), 0)

    def test_invalid_slots_json(self):
        sb_ = parse_storyboard(FIXTURES / "invalid_slots.md")
        codes_ = codes(sb_, library_root=LIBRARY_ROOT)
        self.assertEqual(codes_.count("invalid_slots_json"), 1)

    def test_asset_file_resolved_from_library_root(self):
        # Youtube (mien tiktok_too_short), mot scene hook de tap trung kiem tra tai san.
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "H",
                            "hook",
                            10,
                            slots={"hook.text": "X", "hook.icon": "sfx__ui__click__v1"},
                        )
                    ],
                    fmt="youtube",
                ),
                library_root=LIBRARY_ROOT,
            ),
            [],
        )

    def test_first_scene_not_hook(self):
        self.assertEqual(
            codes(
                sb([scene(1, "T", "title", 10, slots={"title.kicker": "K", "title.title": "T"})])
            ).count("first_scene_not_hook"),
            1,
        )

    def test_first_scene_is_hook_no_warning(self):
        self.assertEqual(
            codes(sb([scene(1, "H", "hook", 8, slots={"hook.text": "X"})])).count(
                "first_scene_not_hook"
            ),
            0,
        )

    def test_hook_too_long_tiktok(self):
        # hook 10s > 8s tiktok -> canh bao
        self.assertEqual(
            codes(sb([scene(1, "H", "hook", 10, slots={"hook.text": "X"})], fmt="tiktok")).count(
                "hook_too_long"
            ),
            1,
        )

    def test_hook_too_long_youtube(self):
        # hook 15s > 12s youtube -> canh bao
        self.assertEqual(
            codes(sb([scene(1, "H", "hook", 15, slots={"hook.text": "X"})], fmt="youtube")).count(
                "hook_too_long"
            ),
            1,
        )

    def test_hook_within_limit_tiktok(self):
        # hook 8s == gioi han tiktok -> khong canh bao
        self.assertEqual(
            codes(sb([scene(1, "H", "hook", 8, slots={"hook.text": "X"})], fmt="tiktok")).count(
                "hook_too_long"
            ),
            0,
        )

    def test_hook_within_limit_youtube(self):
        # hook 12s == gioi han youtube -> khong canh bao
        self.assertEqual(
            codes(sb([scene(1, "H", "hook", 12, slots={"hook.text": "X"})], fmt="youtube")).count(
                "hook_too_long"
            ),
            0,
        )

    def test_react_too_long(self):
        # react 4s > 3s -> canh bao
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "R",
                            "react",
                            4,
                            slots={"react.pose": "surprised", "react.caption": "Ồ!"},
                        )
                    ]
                )
            ).count("react_too_long"),
            1,
        )

    def test_react_ok(self):
        # react 3s <= 3s -> khong canh bao
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "R",
                            "react",
                            3,
                            slots={"react.pose": "surprised", "react.caption": "Ồ!"},
                        )
                    ]
                )
            ).count("react_too_long"),
            0,
        )

    def test_react_gap_from_start_youtube(self):
        # 5 manh title x 25s = 125s > 120s truoc react dau tien -> canh bao (youtube)
        scenes = [
            scene(i + 1, f"T{i}", "title", 25, slots={"title.kicker": "K", "title.title": "T"})
            for i in range(5)
        ]
        scenes.append(
            scene(
                6,
                "R",
                "react",
                3,
                slots={"react.pose": "surprised", "react.caption": "Ồ!"},
            )
        )
        self.assertEqual(codes(sb(scenes, fmt="youtube")).count("react_gap_too_long"), 1)

    def test_react_gap_between_youtube(self):
        # react, bo qua 5 manh title x 25s = 125s > 120s, react lai -> canh bao
        scenes = [
            scene(
                1,
                "R1",
                "react",
                2,
                slots={"react.pose": "surprised", "react.caption": "Ồ!"},
            )
        ]
        scenes += [
            scene(i + 2, f"T{i}", "title", 25, slots={"title.kicker": "K", "title.title": "T"})
            for i in range(5)
        ]
        scenes.append(
            scene(
                8,
                "R2",
                "react",
                2,
                slots={"react.pose": "happy", "react.caption": "Hay!"},
            )
        )
        self.assertEqual(codes(sb(scenes, fmt="youtube")).count("react_gap_too_long"), 1)

    def test_react_gap_ok_youtube(self):
        # hai react lien nhau, khoang cach ngan -> khong canh bao
        scenes = [
            scene(
                1,
                "R1",
                "react",
                2,
                slots={"react.pose": "surprised", "react.caption": "Ồ!"},
            ),
            scene(
                2,
                "R2",
                "react",
                2,
                slots={"react.pose": "happy", "react.caption": "Hay!"},
            ),
        ]
        self.assertEqual(codes(sb(scenes, fmt="youtube")).count("react_gap_too_long"), 0)

    def test_react_gap_not_tiktok(self):
        # react_gap chi ap dung youtube; tiktok khong canh bao
        scenes = [
            scene(i + 1, f"T{i}", "title", 25, slots={"title.kicker": "K", "title.title": "T"})
            for i in range(5)
        ]
        scenes.append(
            scene(
                6,
                "R",
                "react",
                3,
                slots={"react.pose": "surprised", "react.caption": "Ồ!"},
            )
        )
        self.assertEqual(codes(sb(scenes, fmt="tiktok")).count("react_gap_too_long"), 0)

    def test_code_without_output_not_followed_by_terminal(self):
        # code khong co code.output, ke tiep khong phai terminal -> canh bao
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "C",
                            "code",
                            10,
                            slots={
                                "code.file": "Main.java",
                                "code.highlight": "3",
                                "code.lang": "java",
                            },
                        ),
                        scene(2, "S", "summary", 10, slots={"summary.points": "[\"A\", \"B\"]"}),
                    ]
                )
            ).count("code_without_output"),
            1,
        )

    def test_code_with_output_ok(self):
        # code co code.output -> khong canh bao
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "C",
                            "code",
                            10,
                            slots={
                                "code.file": "Main.java",
                                "code.highlight": "3",
                                "code.lang": "java",
                                "code.output": "3",
                            },
                        ),
                        scene(2, "S", "summary", 10, slots={"summary.points": "[\"A\", \"B\"]"}),
                    ]
                )
            ).count("code_without_output"),
            0,
        )

    def test_code_without_output_but_terminal_after_ok(self):
        # code khong co code.output nhung ke tiep la terminal -> khong canh bao
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "C",
                            "code",
                            10,
                            slots={
                                "code.file": "Main.java",
                                "code.highlight": "3",
                                "code.lang": "java",
                            },
                        ),
                        scene(
                            2,
                            "T",
                            "terminal",
                            8,
                            slots={"terminal.command": "java Hello", "terminal.stdout": "Xin chào các bạn"},
                        ),
                    ]
                )
            ).count("code_without_output"),
            0,
        )

    def test_code_without_output_last_scene(self):
        # code khong co code.output, la cuoi cung (khong co ke tiep) -> canh bao
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "C",
                            "code",
                            10,
                            slots={
                                "code.file": "Main.java",
                                "code.highlight": "3",
                                "code.lang": "java",
                            },
                        )
                    ]
                )
            ).count("code_without_output"),
            1,
        )

    def test_scene_type_unknown_still_exists(self):
        self.assertEqual(
            codes(sb([scene(1, "X", "nonexistent__type", 8, slots={})])).count(
                "unknown_scene_type"
            ),
            1,
        )

    def test_tiktok_too_many_code_scenes(self):
        # 3 cảnh code trong tiktok > 2 -> canh bao
        scenes = [
            scene(
                i + 1,
                f"C{i}",
                "code",
                8,
                slots={
                    "code.file": "Main.java",
                    "code.highlight": "3",
                    "code.lang": "java",
                    "code.output": "3",
                },
            )
            for i in range(3)
        ]
        self.assertEqual(codes(sb(scenes, fmt="tiktok")).count("tiktok_too_much_code"), 1)

    def test_tiktok_two_code_scenes_ok(self):
        # 2 cảnh code trong tiktok <= 2 -> khong canh bao
        scenes = [
            scene(
                i + 1,
                f"C{i}",
                "code",
                8,
                slots={
                    "code.file": "Main.java",
                    "code.highlight": "3",
                    "code.lang": "java",
                    "code.output": "3",
                },
            )
            for i in range(2)
        ]
        self.assertEqual(codes(sb(scenes, fmt="tiktok")).count("tiktok_too_much_code"), 0)

    def test_tiktok_mistake_not_counted_toward_code_limit(self):
        # code + mistake (khong duoc dem nhu code scene theo quy tuc code + terminal)
        # -> tong dem = 1 code scene, khong qua 2 -> khong canh bao
        scenes = [
            scene(
                1,
                "C",
                "code",
                8,
                slots={
                    "code.file": "Main.java",
                    "code.highlight": "3",
                    "code.lang": "java",
                    "code.output": "3",
                },
            ),
            scene(
                2,
                "M",
                "mistake",
                8,
                slots={
                    "mistake.code_wrong": "Bad.java",
                    "mistake.error": "Sai",
                    "mistake.code_fix": "Good.java",
                },
            ),
        ]
        self.assertEqual(codes(sb(scenes, fmt="tiktok")).count("tiktok_too_much_code"), 0)

    def test_tiktok_code_too_long_lines(self):
        # code slot co file > 8 dong -> canh bao
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "C",
                            "code",
                            8,
                            slots={
                                "code.file": "code_long.java",
                                "code.highlight": "3",
                                "code.lang": "java",
                                "code.output": "3",
                            },
                        )
                    ],
                    fmt="tiktok",
                ),
                library_root=LIBRARY_ROOT,
            ).count("tiktok_code_too_long"),
            1,
        )

    def test_tiktok_code_lines_ok(self):
        # code slot co file 6 dong <= 8 -> khong canh bao
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "C",
                            "code",
                            8,
                            slots={
                                "code.file": "Main.java",
                                "code.highlight": "3",
                                "code.lang": "java",
                                "code.output": "3",
                            },
                        )
                    ],
                    fmt="tiktok",
                ),
                library_root=LIBRARY_ROOT,
            ).count("tiktok_code_too_long"),
            0,
        )

    def test_tiktok_terminal_scene(self):
        # terminal trong tiktok -> canh bao
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "T",
                            "terminal",
                            8,
                            slots={
                                "terminal.command": "java Hello",
                                "terminal.stdout": "Xin chào các bạn",
                            },
                        )
                    ],
                    fmt="tiktok",
                )
            ).count("tiktok_terminal"),
            1,
        )

    def test_tiktok_no_terminal_ok(self):
        # khong co terminal trong tiktok -> khong canh bao
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "C",
                            "code",
                            8,
                            slots={
                                "code.file": "Main.java",
                                "code.highlight": "3",
                                "code.lang": "java",
                                "code.output": "3",
                            },
                        )
                    ],
                    fmt="tiktok",
                )
            ).count("tiktok_terminal"),
            0,
        )

    def test_tiktok_terminal_not_youtube(self):
        # tiktok_terminal chi ap dung tiktok; youtube khong canh bao
        self.assertEqual(
            codes(
                sb(
                    [
                        scene(
                            1,
                            "T",
                            "terminal",
                            8,
                            slots={
                                "terminal.command": "java Hello",
                                "terminal.stdout": "Xin chào các bạn",
                            },
                        )
                    ],
                    fmt="youtube",
                )
            ).count("tiktok_terminal"),
            0,
        )

    def test_tiktok_too_short(self):
        # tong thoi luong 40s < 45s tiktok -> canh bao
        scenes = [
            scene(1, "H", "hook", 10, slots={"hook.text": "X"}),
            scene(2, "C", "code", 10, slots={"code.file": "Main.java", "code.highlight": "3", "code.lang": "java", "code.output": "3"}),
            scene(3, "S", "summary", 10, slots={"summary.points": "[\"A\", \"B\"]"}),
            scene(4, "Ct", "cta", 10, slots={"cta.next_lesson": "B"}),
        ]
        self.assertEqual(codes(sb(scenes, fmt="tiktok")).count("tiktok_too_short"), 1)

    def test_tiktok_not_too_short(self):
        # tong thoi luong 50s >= 45s -> khong canh bao
        scenes = [
            scene(1, "H", "hook", 10, slots={"hook.text": "X"}),
            scene(2, "C", "code", 10, slots={"code.file": "Main.java", "code.highlight": "3", "code.lang": "java", "code.output": "3"}),
            scene(3, "S", "summary", 15, slots={"summary.points": "[\"A\", \"B\"]"}),
            scene(4, "Ct", "cta", 15, slots={"cta.next_lesson": "B"}),
        ]
        self.assertEqual(codes(sb(scenes, fmt="tiktok")).count("tiktok_too_short"), 0)

    def test_tiktok_too_short_not_youtube(self):
        # tiktok_too_short chi ap dung tiktok; youtube khong canh bao
        scenes = [
            scene(1, "H", "hook", 10, slots={"hook.text": "X"}),
            scene(2, "C", "code", 10, slots={"code.file": "Main.java", "code.highlight": "3", "code.lang": "java", "code.output": "3"}),
            scene(3, "S", "summary", 10, slots={"summary.points": "[\"A\", \"B\"]"}),
            scene(4, "Ct", "cta", 10, slots={"cta.next_lesson": "B"}),
        ]
        self.assertEqual(codes(sb(scenes, fmt="youtube")).count("tiktok_too_short"), 0)


if __name__ == "__main__":
    unittest.main()
