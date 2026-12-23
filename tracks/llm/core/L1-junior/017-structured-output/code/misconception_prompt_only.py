import json

# Một kiểu trả lời thường gặp khi chỉ dặn "hãy trả về JSON" (viết sẵn để minh họa)
answer = 'Dưới đây là JSON:\n```json\n{"category": "shipping"}\n```'
try:
    json.loads(answer)
except json.JSONDecodeError as problem:
    print("json.loads hỏng:", problem.msg, "ở vị trí", problem.pos)
