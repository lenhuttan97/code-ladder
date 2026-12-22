import tempfile
import unittest
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

from images import half_size, read_ppm, write_ppm
from resize_folder import resize_folder
from sample_images import make_samples


class ResizeTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def test_average_of_a_block(self):
        pixels = bytes([0, 0, 0, 100, 0, 0, 20, 8, 0, 40, 0, 255])
        self.assertEqual(half_size(2, 2, pixels), (1, 1, bytearray([40, 2, 63])))

    def test_odd_size(self):
        self.assertEqual(half_size(3, 3, bytes(27))[:2], (1, 1))

    def test_pixels_that_look_like_spaces(self):
        write_ppm(self.folder / "a.ppm", 2, 1, b"      ")
        self.assertEqual(read_ppm(self.folder / "a.ppm"), (2, 1, b"      "))

    def test_truncated_file(self):
        (self.folder / "a.ppm").write_bytes(b"P6\n9 9\n255\nabc")
        with self.assertRaisesRegex(ValueError, "truncated"):
            read_ppm(self.folder / "a.ppm")

    def test_same_files_from_threads_and_processes(self):
        make_samples(self.folder, 3, 16)
        (self.folder / "bad.ppm").write_text("nope")
        for name, pool_class in (("t", ThreadPoolExecutor), ("p", ProcessPoolExecutor)):
            with pool_class(2) as pool:
                done, errors = resize_folder(self.folder, self.folder / name, pool)
            self.assertEqual((len(done), list(errors)), (3, ["bad.ppm"]))
        for path in (self.folder / "t").iterdir():
            self.assertEqual(path.read_bytes(), (self.folder / "p" / path.name).read_bytes())
        self.assertEqual(len(list((self.folder / "t").iterdir())), 3)


if __name__ == "__main__":
    unittest.main()
