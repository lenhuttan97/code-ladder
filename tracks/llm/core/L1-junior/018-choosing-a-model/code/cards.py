import json

cards = json.load(open("model_cards.json", encoding="utf-8"))["models"]
print(f"{'mô hình':24} {'tham số':7} {'context':>8} {'lượng tử':8} giấy phép")
for name, card in cards.items():
    print(f"{name:24} {card['parameters']:7} {card['context']:8} {card['quantization']:8} {card['license']}")
