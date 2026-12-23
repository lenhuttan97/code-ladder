from chunking import by_chars, documents

chunks = by_chars(documents()["giao-hang.md"], size=200, overlap=200)
