"""Draw receipt.png and write invoice.pdf with the standard library only, so the lesson ships no binary files."""
import struct
import zlib

# 3x5 bitmap font: each string is 5 rows of 3 pixels
FONT = {
    " ": "000000000000000", "0": "111101101101111", "1": "010110010010111", "2": "111001111100111",
    "3": "111001111001111", "4": "101101111001001", "5": "111100111001111", "6": "111100111101111",
    "7": "111001001001001", "8": "111101111101111", "9": "111101111001111", "A": "010101111101101",
    "B": "110101110101110", "C": "111100100100111", "D": "110101101101110", "E": "111100111100111",
    "F": "111100111100100", "I": "111010010010111", "K": "101101110101101", "L": "100100100100111",
    "M": "101111111101101", "N": "101111111111101", "O": "111101101101111", "P": "111101111100100",
    "R": "110101110101101", "T": "111010010010010", "X": "101101010101101",
}
LINES = ["MINI MART", "", "2 BREAD  30000", "1 MILK   25000", "3 APPLE  45000", "", "TOTAL   100000"]


def receipt_png(lines=LINES, scale=6):
    width = (max(map(len, lines)) * 4 + 4) * scale
    height = (len(lines) * 7 + 4) * scale
    pixels = [bytearray([255] * width) for _ in range(height)]
    for row, line in enumerate(lines):
        for column, char in enumerate(line):
            for i, bit in enumerate(FONT[char]):
                if bit == "1":
                    x, y = (2 + column * 4 + i % 3) * scale, (2 + row * 7 + i // 3) * scale
                    for dy in range(scale):
                        pixels[y + dy][x : x + scale] = bytes(scale)

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    header = struct.pack(">IIBBBBB", width, height, 8, 0, 0, 0, 0)  # 8-bit greyscale
    body = zlib.compress(b"".join(b"\x00" + bytes(line) for line in pixels))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", body) + chunk(b"IEND", b"")


def invoice_pdf(lines=LINES):
    text = " ".join(f"({line}) Tj 0 -16 Td" for line in lines)
    stream = f"BT /F1 12 Tf 40 760 Td {text} ET".encode()
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
        b"<< /Length %d >>\nstream\n%s\nendstream" % (len(stream), stream),
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Courier >>",
    ]
    out, offsets = bytearray(b"%PDF-1.4\n"), []
    for number, content in enumerate(objects, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n%s\nendobj\n" % (number, content)
    table = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
    out += b"".join(b"%010d 00000 n \n" % offset for offset in offsets)
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objects) + 1, table)
    return bytes(out)
