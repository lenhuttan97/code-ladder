from pathlib import Path

from images import write_ppm


def make_samples(folder, count, size):
    for number in range(count):
        row = bytes(value for x in range(size) for value in (x % 256, number * 20 % 256, 128))
        write_ppm(Path(folder) / f"photo{number:02}.ppm", size, size, row * size)
