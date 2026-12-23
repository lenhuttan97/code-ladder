# module: BM25 keyword search
import math
import re


def words(text):
    return re.findall(r"\w+", text.lower())


def rank(query, sections, k1=1.5, b=0.75):
    """Section names, best first."""
    docs = {name: words(text) for name, text in sections.items()}
    average = sum(map(len, docs.values())) / len(docs)

    def score(doc):
        total = 0.0
        for word in set(words(query)):
            containing = sum(word in other for other in docs.values())
            if word in doc:
                idf = math.log(1 + (len(docs) - containing + 0.5) / (containing + 0.5))
                count = doc.count(word)
                total += idf * count * (k1 + 1) / (count + k1 * (1 - b + b * len(doc) / average))
        return total

    return sorted(docs, key=lambda name: score(docs[name]), reverse=True)


def recall_at(k, questions, sections):
    """Share of questions whose answering section is among the top k."""
    return sum(gold in rank(question, sections)[:k] for question, gold in questions) / len(questions)
