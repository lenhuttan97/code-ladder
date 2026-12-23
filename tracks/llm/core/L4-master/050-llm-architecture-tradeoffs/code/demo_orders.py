from orders import CASES, failures

wrong = failures()
print(f"regex: {len(CASES) - len(wrong)}/{len(CASES)} right, $0")
for message, got in wrong:
    print(f"  missed: {message!r} -> {got}")
