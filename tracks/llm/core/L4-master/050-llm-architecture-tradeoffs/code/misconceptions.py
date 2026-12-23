from costs import monthly
from policy import QUESTIONS, SECTIONS
from retrieval import recall_at

print("1. testing retrieval with questions copied from the document")
copied = [(text.split(",")[0], name) for name, text in SECTIONS.items()]
print(f"  copied wording: {recall_at(1, copied, SECTIONS):.0%}, customers' wording: {recall_at(1, QUESTIONS, SECTIONS):.0%}")

print("2. counting input tokens only")
print(f"  input only : ${monthly(100_000, 500, 0):.2f}")
print(f"  with output: ${monthly(100_000, 500, 500):.2f}")

print("3. a server is not free when it waits")
for busy in (1.0, 0.1):
    print(f"  ${1500 / (30e6 * busy) * 1e6:.0f} per million requests at {busy:.0%} of a 30M/month capacity")
