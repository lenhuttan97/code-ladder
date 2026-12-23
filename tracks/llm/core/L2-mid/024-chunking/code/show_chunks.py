from chunking import by_chars, by_sections, documents

text = documents()["doi-tra.md"]
for chunk in by_chars(text, 100)[1:4]:
    print(repr(chunk))
print("---")
print(by_sections(text)[1])
