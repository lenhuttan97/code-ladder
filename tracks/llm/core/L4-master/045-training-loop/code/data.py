# module: a short text written for this lesson, a character tokenizer and random batches
import torch

TEXT = """sáng nay trời mưa nhỏ, con mèo nằm ngủ bên cửa sổ.
bà nấu một nồi cháo nóng, cả nhà ngồi ăn bên bàn gỗ.
em đi học bằng xe đạp, đường làng còn đọng nước.
ở lớp, cô giáo dạy em đếm số và viết chữ thật đẹp.
giờ ra chơi, các bạn đá cầu dưới gốc cây bàng.
buổi trưa trời hửng nắng, con mèo ra sân phơi mình.
bố sửa lại hàng rào, mẹ tưới mấy luống rau cải.
chiều về, em giúp bà nhặt rau và quét sân.
con chó vàng chạy quanh, đuổi theo mấy chiếc lá khô.
tối đến, cả nhà nghe đài và kể chuyện ngày xưa.
bà kể chuyện cái giếng làng, nước trong và mát.
em nghe rồi ngủ lúc nào không hay, mèo ngủ cạnh em.
sáng hôm sau trời lại nắng, đường làng khô ráo.
em đạp xe đi học, vừa đi vừa hát một bài vui.
cô giáo khen em viết chữ đẹp, em vui cả buổi.
chiều tan học, em mua cho bà một bó hoa cúc nhỏ.
"""

CHARS = sorted(set(TEXT))
TO_ID = {char: i for i, char in enumerate(CHARS)}


def encode(text):
    return [TO_ID[char] for char in text]


def decode(ids):
    return "".join(CHARS[i] for i in ids)


def splits(train_share=0.9):
    ids = torch.tensor(encode(TEXT))
    cut = int(len(ids) * train_share)
    return ids[:cut], ids[cut:]


def get_batch(data, block_size, batch_size, generator):
    """Random windows of the text; the target is the same window shifted by one character."""
    starts = torch.randint(len(data) - block_size, (batch_size,), generator=generator)
    x = torch.stack([data[s : s + block_size] for s in starts])
    y = torch.stack([data[s + 1 : s + block_size + 1] for s in starts])
    return x, y
