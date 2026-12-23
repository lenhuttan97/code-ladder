# module: a tiny made-up language, so we can check every sentence the model writes
import itertools
import random

import torch

TIMES = ["sáng", "trưa", "chiều", "tối"]
PEOPLE = ["bà", "bố", "mẹ", "em", "cô", "chú"]
PEOPLE_ACTIONS = {"nấu": ["cơm", "cháo", "canh"], "đọc": ["sách", "báo", "thư"], "tưới": ["rau", "hoa"], "quét": ["sân", "lá"]}
ANIMAL_ACTIONS = {
    "mèo": [("bắt", "chuột"), ("uống", "sữa")],
    "chó": [("gặm", "xương"), ("sủa", "khách")],
    "gà": [("mổ", "thóc"), ("bới", "giun")],
    "vịt": [("mò", "cá"), ("rỉa", "lông")],
}
PLACES = ["nhà", "vườn", "hiên", "bếp"]


def all_sentences():
    """Every correct sentence: time, subject, verb, object, "ở", place, "."."""
    doers = [(who, verb, thing) for who in PEOPLE for verb, things in PEOPLE_ACTIONS.items() for thing in things]
    doers += [(who, verb, thing) for who, actions in ANIMAL_ACTIONS.items() for verb, thing in actions]
    return [(time, *doer, "ở", place, ".") for time, doer, place in itertools.product(TIMES, doers, PLACES)]


def split(seed=0):
    sentences = all_sentences()
    random.Random(seed).shuffle(sentences)
    cut = int(len(sentences) * 0.8)
    return sentences[:cut], sentences[cut:]


WORDS = sorted({word for sentence in all_sentences() for word in sentence})
TO_ID = {word: i for i, word in enumerate(WORDS)}


def stream(sentences, length, seed=0):
    """A long token stream made of randomly chosen sentences."""
    chooser = random.Random(seed)
    ids = []
    while len(ids) < length:
        ids.extend(TO_ID[word] for word in chooser.choice(sentences))
    return torch.tensor(ids)
