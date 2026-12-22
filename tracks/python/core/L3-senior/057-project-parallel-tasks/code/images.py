"""Tiny image tools for the binary PPM format (P6, 3 bytes per pixel)."""
from pathlib import Path


def read_ppm(path):
    data = Path(path).read_bytes()
    parts = data.split(maxsplit=4)
    if len(parts) < 4 or parts[0] != b"P6" or parts[3] != b"255":
        raise ValueError(f"{Path(path).name} is not a supported PPM file")
    width, height = int(parts[1]), int(parts[2])
    pixels = data[len(data) - width * height * 3:]
    if len(data) < width * height * 3 or len(pixels) != width * height * 3:
        raise ValueError(f"{Path(path).name} is truncated")
    return width, height, pixels


def write_ppm(path, width, height, pixels):
    Path(path).write_bytes(b"P6\n%d %d\n255\n" % (width, height) + bytes(pixels))


def half_size(width, height, pixels):
    """Every new pixel is the average of a 2 x 2 block."""
    new_width, new_height = width // 2, height // 2
    result = bytearray(new_width * new_height * 3)
    position = 0
    row_bytes = width * 3
    for y in range(new_height):
        top = 2 * y * row_bytes
        for x in range(new_width):
            a = top + 6 * x
            b = a + row_bytes
            for channel in range(3):
                result[position] = (pixels[a + channel] + pixels[a + channel + 3]
                                    + pixels[b + channel] + pixels[b + channel + 3]) // 4
                position += 1
    return new_width, new_height, result
