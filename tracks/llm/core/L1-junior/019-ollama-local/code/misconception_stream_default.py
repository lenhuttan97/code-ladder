import json

# Hai dòng đầu của một response khi quên "stream": false
body = '{"message":{"content":"Chào"},"done":false}\n{"message":{"content":" bạn"},"done":false}\n'
try:
    json.loads(body)
except json.JSONDecodeError as problem:
    print("json.loads hỏng:", problem.msg, "ở dòng", problem.lineno)
