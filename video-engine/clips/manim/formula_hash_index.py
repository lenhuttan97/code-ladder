"""Formula clip: index = hash(key) % n, built from Text (no LaTeX installed).

Render (transparent VP9 WebM, plays with alpha in the HyperFrames browser):
    uv run manim -qh --transparent --format webm formula_hash_index.py HashIndex
"""

from manim import DOWN, FadeIn, Scene, Text, VGroup, Write, config

MONO = "DejaVu Sans Mono"
TEXT, BRAND, OK = "#E8EEF7", "#FF8A3D", "#3DDC84"  # kit: --text, java --brand, --ok


class HashIndex(Scene):
    def construct(self):
        parts = VGroup(
            Text("index", font=MONO, color=TEXT),
            Text("=", font=MONO, color=TEXT),
            Text("hash(key)", font=MONO, color=BRAND),
            Text("%", font=MONO, color=TEXT),
            Text("n", font=MONO, color=OK),
        ).arrange(buff=0.25)
        parts.scale_to_fit_width(config.frame_width * 0.9)  # fill the clip: the scene box is small on 9:16
        example = Text("3106 % 16 = 2", font=MONO, color=TEXT)
        example.scale_to_fit_width(config.frame_width * 0.6).next_to(parts, DOWN, buff=0.8)

        for part in parts:
            self.play(FadeIn(part, shift=DOWN * 0.2), run_time=0.4)
        self.wait(0.6)
        self.play(Write(example), run_time=1.0)
        self.wait(2.0)
