def typed(text):
    result = []
    for symbol in text:
        if symbol != "#":
            result.append(symbol)
        elif result:
            result.pop()
    return "".join(result)


print(typed("ab#c"))
print(typed("##a"))
