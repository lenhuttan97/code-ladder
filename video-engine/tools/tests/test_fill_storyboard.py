import unittest

from video_tools.fill_storyboard import fill

HEAD = "---\nformat: youtube\nlevel: L0\n---\n\n"



class FillStoryboardTest(unittest.TestCase):
    def test_adds_missing_lines_and_renumbers(self):
        text, problems, seconds = fill(HEAD + (
            "## Scene 1 — Hook\n\n- type: hook\n- voiceover: Một hai ba bốn.\n- slots: {\"hook.text\": \"x\"}\n\n"
            "## Scene 9 — Ý\n\n- type: board\n- voiceover: Đây là mèo.\n"
            "- slots: {\"board.layout\": \"rows\", \"board.items\": [{\"t\": \"Mèo\", \"at\": \"là mèo\"}]}\n"))
        assert problems == []
        assert "## Scene 2 — Ý" in text
        assert "- transition_in: cut" in text and "- transition_in: xfade" in text
        assert "- camera: drift" in text and "- layout: .is-wide" in text
        assert '- beats: "là mèo" → Mèo' in text
        assert seconds > 0
        assert fill(text)[0] == text

    def test_reports_wrong_anchor_order_and_sound(self):
        _, problems, _ = fill(HEAD + (
            "## Scene 1 — Ý\n\n- type: board\n- voiceover: Chó rồi mèo.\n- sound: sfx__ui__click__v1 @ \"cá\"\n"
            "- slots: {\"board.items\": [{\"t\": \"M\", \"at\": \"mèo\"}, {\"t\": \"C\", \"at\": \"chó\"}]}\n"))
        assert len(problems) == 2

    def test_keeps_measured_duration(self):
        text, _, _ = fill(HEAD + "## Scene 1 — H\n\n- type: hook\n- duration: 7.77s\n- voiceover: Một.\n- slots: {}\n")
        assert "- duration: 7.77s" in text


if __name__ == "__main__":
    unittest.main()
