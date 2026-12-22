def read_lines():
    for number in range(1, 4):
        print(f"  reading line {number}")
        yield f"line {number}"


print("call the function")
lines = read_lines()
print("ask for one line")
print("got", next(lines))
print("ask for the rest")
for line in lines:
    print("got", line)
