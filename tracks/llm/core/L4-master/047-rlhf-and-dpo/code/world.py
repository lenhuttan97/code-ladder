# module: a tiny question-answering world where every possible answer can be listed
import torch

ANSWERS = {"giờ": "bảy", "đường": "trái", "giá": "mười", "tên": "lan", "tuổi": "chín", "ngày": "hai", "món": "phở", "phòng": "ba"}
TOPICS = list(ANSWERS)
STYLES = ["dạ", "hả"]  # "dạ" is polite, "hả" is curt
WORDS = ["hỏi", ".", *STYLES, *TOPICS, *ANSWERS.values()]
TO_ID = {word: i for i, word in enumerate(WORDS)}
# every answer the model could give to a question: a style word, a content word, "."
CANDIDATES = [(style, content, ".") for style in STYLES for content in ANSWERS.values()]
TRAIN_TOPICS, NEW_TOPICS = TOPICS[:6], TOPICS[6:]  # preference data never shows the new topics


def encode(pairs):
    """(topic, answer) pairs to a tensor of ids: hỏi, topic, style, content, "."."""
    return torch.tensor([[TO_ID[word] for word in ("hỏi", topic, *answer)] for topic, answer in pairs])
