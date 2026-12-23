import unittest

from video_tools.frame_check import (
    FrameStats,
    histogram_mode,
    measure,
    mean_abs_diff,
    frame_changed,
    analyze_frames,
)

W, H = 1080, 1920  # TikTok 9:16
TOTAL = W * H
BG = 249  # cream #FAF9F5 gray


def gray_buffer(value: int, w: int = W, h: int = H) -> bytes:
    return bytes([value]) * (w * h)


def non_bg_box(value: int, x0: int, y0: int, x1: int, y1: int, w: int = W, h: int = H, bg: int = BG) -> bytes:
    buf = bytearray(bytes([bg]) * (w * h))
    for y in range(y0, y1):
        for x in range(x0, x1):
            buf[y * w + x] = value
    return bytes(buf)


class TestFrameCheck(unittest.TestCase):
    def test_cream_frame_is_blank(self):
        stats = measure(gray_buffer(BG), W, H, BG)
        self.assertTrue(stats.blank)
        self.assertEqual(stats.coverage, 0.0)

    def test_bg_is_frame_mode(self):
        # fram mau kem (249) voi chut diem den (100): mode = 249, diem den la khong nen
        buf = gray_buffer(BG)
        b = bytearray(buf)
        for i in range(0, TOTAL, 50):
            b[i] = 100
        mode = histogram_mode(bytes(b), W, H)
        self.assertEqual(mode, BG)
        stats = measure(bytes(b), W, H, mode)
        self.assertFalse(stats.blank)
        self.assertGreater(stats.coverage, 0.0)

    def test_full_coverage(self):
        # day du toan bo vung an toan moi (y 240-1380, x 120-960) -> coverage 1.0
        buf = bytearray(bytes([BG]) * TOTAL)
        for y in range(240, 1380):
            for x in range(120, 960):
                buf[y * W + x] = 100
        stats = measure(bytes(buf), W, H, BG, fmt="tiktok")
        self.assertFalse(stats.blank)
        self.assertGreaterEqual(stats.coverage, 0.99)

    def test_content_outside_safe_zone_not_counted(self):
        stats = measure(non_bg_box(100, 0, 0, W, 200, bg=BG), W, H, BG)
        self.assertFalse(stats.blank)
        self.assertEqual(stats.coverage, 0.0)

    def test_small_text_change_is_not_still(self):
        # mo ta chu xuat hien: 1 hang toan bo chieu rong o y=300 (trong vung an toan) -> ty le > 0.0005
        a = gray_buffer(BG)
        b = bytearray(a)
        for x in range(W):
            b[300 * W + x] = 100
        self.assertTrue(frame_changed(a, bytes(b), W, H, fmt="tiktok"))

    def test_compression_noise_is_still(self):
        # tat ca cac pixel sai <= 8 -> khong thay doi
        a = gray_buffer(BG)
        b = bytearray(a)
        for i in range(0, TOTAL, 7):
            b[i] = BG - 8
        self.assertFalse(frame_changed(a, bytes(b), W, H))

    def test_short_low_coverage_during_reveal_ok(self):
        # coverage thap trong it hon max_still_s giay -> khong bao loi
        full = non_bg_box(255, 0, 0, W, H, bg=BG)
        low = non_bg_box(100, 300, 400, 600, 700, bg=BG)
        frames = [(0, full), (1, low)]
        msgs = analyze_frames(frames, W, H, max_still_s=3)
        coverage_msgs = [m for m in msgs if "coverage" in m]
        self.assertEqual(coverage_msgs, [])

    def test_long_low_coverage_fails(self):
        # coverage thap chay dai hon max_still_s giay -> bao loi
        low = non_bg_box(100, 300, 400, 400, 500, bg=BG)
        frames = [(i, low) for i in range(6)]
        msgs = analyze_frames(frames, W, H, max_still_s=3)
        coverage_msgs = [m for m in msgs if "coverage" in m]
        self.assertGreaterEqual(len(coverage_msgs), 1)

    def test_blank_frame_reported(self):
        frames = [(0, gray_buffer(BG)), (1, gray_buffer(10))]
        msgs = analyze_frames(frames, W, H, max_still_s=3)
        self.assertGreaterEqual(len([m for m in msgs if "trang" in m.lower()]), 1)

    def test_caption_only_change_is_still(self):
        # thay doi o dong chu phu de (y 1450, ngoai vung an toan moi) -> khong coi la thay doi van dong
        a = gray_buffer(BG)
        b = bytearray(a)
        for x in range(W):
            b[1450 * W + x] = 100
        self.assertFalse(frame_changed(a, bytes(b), W, H, fmt="tiktok"))

    def test_large_flat_card_is_content_not_background(self):
        # the card colour is the most frequent one in the frame, yet the frame is full
        buf = bytearray(b"".join(bytes([20 + 20 * y // H]) * W for y in range(H)))
        for y in range(240, 1380):
            buf[y * W + 120:y * W + 960] = bytes([65]) * 840
        card = bytes(buf)
        self.assertEqual(histogram_mode(card, W, H), 65)
        self.assertLess(measure(card, W, H, 65).coverage, 0.6)  # the frame mode alone misses the card
        frames = [(s, card) for s in range(6)]
        msgs = analyze_frames(frames, W, H, max_still_s=3)
        self.assertFalse(any("coverage" in m for m in msgs), msgs)

    def test_parallel_result_equals_serial_result(self):
        blank, card = gray_buffer(BG), non_bg_box(60, 120, 240, 960, 1380)
        frames = [(s, card if s % 5 == 0 else blank) for s in range(8)]
        serial = analyze_frames(frames, W, H, max_still_s=3, workers=1)
        self.assertEqual(analyze_frames(frames, W, H, max_still_s=3, workers=2), serial)
        self.assertTrue(serial)

    def test_wide_text_beside_picture_passes_but_title_alone_fails(self):
        def wide(*boxes):
            buf = bytearray(bytes([20]) * (1920 * 1080))
            for x0, y0, x1, y1 in boxes:
                for y in range(y0, y1):
                    buf[y * 1920 + x0:y * 1920 + x1] = bytes([200]) * (x1 - x0)
            return [(s, bytes(buf)) for s in range(7)]

        title = (160, 380, 900, 640)
        picture = (1000, 150, 1700, 850)
        split = analyze_frames(wide(title, picture), 1920, 1080, max_still_s=4, fmt="youtube")
        self.assertFalse(any("coverage" in m for m in split), split)
        alone = analyze_frames(wide(title), 1920, 1080, max_still_s=4, fmt="youtube")
        self.assertTrue(any("coverage" in m for m in alone), alone)

    def test_vertical_gradient_alone_is_not_content(self):
        gradient = b"".join(bytes([20 + 60 * y // H]) * W for y in range(H))
        frames = [(s, gradient) for s in range(6)]
        msgs = analyze_frames(frames, W, H, max_still_s=3)
        self.assertTrue(any("coverage" in m for m in msgs), msgs)

    def test_top_third_content_fails_coverage(self):
        # noi dung chi o mot phan tren (mo thay ~1/3 khung) -> coverage duoi 0.60
        buf = bytearray(bytes([BG]) * TOTAL)
        # mo phong noi dung o mot phan tren vung an toan: 2 hang tren cung cua vung an toan
        for y in range(288, 500):
            for x in range(120, 888):
                buf[y * W + x] = 100
        stats = measure(bytes(buf), W, H, BG, fmt="tiktok")
        self.assertFalse(stats.blank)
        self.assertLess(stats.coverage, 0.60)

    def test_new_layout_zone_bounds(self):
        # vung an toan moi: y 240-1380, x 120-960; dong chu phu y 1400-1520 ngoai vung
        # day du mot phan vung (y 240-600) -> khong trang, coverage < 0.60
        buf = bytearray(bytes([BG]) * TOTAL)
        for y in range(240, 600):
            for x in range(120, 960):
                buf[y * W + x] = 100
        # dong chu phu y=1450 cung thay doi nhung khong duoc dem
        for x in range(120, 960):
            buf[1450 * W + x] = 100
        stats = measure(bytes(buf), W, H, BG, fmt="tiktok")
        self.assertFalse(stats.blank)
        self.assertGreater(stats.coverage, 0.0)
        self.assertLess(stats.coverage, 0.60)

    def test_caption_band_change_not_still(self):
        # chi thay doi o dong chu phu (y 1450) -> khong coi la van dong chinh
        a = gray_buffer(BG)
        b = bytearray(a)
        for x in range(W):
            b[1450 * W + x] = 100
        self.assertFalse(frame_changed(a, bytes(b), W, H, fmt="tiktok"))

    def test_full_list_passes_coverage(self):
        # noi dung day du vung an toan (tru dong chu) -> coverage >= 0.60
        buf = bytearray(bytes([BG]) * TOTAL)
        for y0, y1, x0, x1 in [(288, 840, 120, 888), (840, 1040, 120, 780)]:
            for y in range(y0, y1):
                for x in range(x0, x1):
                    buf[y * W + x] = 100
        stats = measure(bytes(buf), W, H, BG, fmt="tiktok")
        self.assertFalse(stats.blank)
        self.assertGreaterEqual(stats.coverage, 0.60)


if __name__ == "__main__":
    unittest.main()
