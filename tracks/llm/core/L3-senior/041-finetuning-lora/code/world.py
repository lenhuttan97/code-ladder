# module: a tiny question-answering world, and a new answer format to fine-tune
import torch

ANSWERS = {"giờ": "bảy", "đường": "trái", "giá": "mười", "tên": "lan", "tuổi": "chín", "ngày": "hai", "món": "phở", "phòng": "ba"}
TOPICS = list(ANSWERS)
TUNE_TOPICS, HELD_OUT = TOPICS[:5], TOPICS[5:]  # fine-tuning never sees the held-out topics
OLD = ("dạ", ".")  # base format:  hỏi <topic> dạ <content> .
NEW = ("đáp", "!")  # wanted format: hỏi <topic> đáp <content> !
WORDS = ["hỏi", *OLD, *NEW, *TOPICS, *ANSWERS.values()]
TO_ID = {word: i for i, word in enumerate(WORDS)}


def encode(topics, style):
    """Rows of ids: hỏi, topic, opener, content, closer."""
    opener, closer = style
    return torch.tensor([[TO_ID[w] for w in ("hỏi", t, opener, ANSWERS[t], closer)] for t in topics])
