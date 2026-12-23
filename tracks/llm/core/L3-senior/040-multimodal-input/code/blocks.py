# module: turn files into content blocks, and estimate what an image costs
import base64
import math
import struct

IMAGE_TYPES = {b"\x89PNG": "image/png", b"\xff\xd8\xff": "image/jpeg", b"GIF8": "image/gif", b"RIFF": "image/webp"}


def media_type(data):
    """Read the type from the first bytes; a file name can lie."""
    for start, name in IMAGE_TYPES.items():
        if data.startswith(start):
            return name
    raise ValueError("not a PNG, JPEG, GIF or WebP image")


def image_block(data):
    source = {"type": "base64", "media_type": media_type(data), "data": base64.standard_b64encode(data).decode()}
    return {"type": "image", "source": source}


def pdf_block(data):
    source = {"type": "base64", "media_type": "application/pdf", "data": base64.standard_b64encode(data).decode()}
    return {"type": "document", "source": source}


def png_size(data):
    return struct.unpack(">II", data[16:24])


def visual_tokens(width, height):
    """One token per 28x28 patch, for an image small enough not to be downscaled."""
    return math.ceil(width / 28) * math.ceil(height / 28)
