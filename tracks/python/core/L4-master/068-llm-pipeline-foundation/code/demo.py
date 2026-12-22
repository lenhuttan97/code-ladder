from evaluate import evaluate
from examples import EXAMPLES
from fake_models import KeywordModel
from pipeline import run

for result in run(KeywordModel(), ["  Where is   my parcel? ", "", "where is my parcel?", "I want a refund"]):
    print(result)

accuracy, recall, pairs = evaluate(KeywordModel(), EXAMPLES)
print(f"accuracy {accuracy:.0%}")
print("recall  ", {label: f"{value:.0%}" for label, value in recall.items()})
print("mistakes", {f"{right} -> {got}": count for (right, got), count in pairs.items() if right != got})
