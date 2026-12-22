from compatibility import V1, check

print("registry says:", check(V1, V1))
message_before = {"id": 1, "total": 50000}
message_after = {"id": 2, "total": 5000000}
print("consumer adds up:", message_before["total"] + message_after["total"], "(dong and hundredths of a dong)")
