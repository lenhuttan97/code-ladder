from chunking import by_chars, documents

chunks = by_chars(documents()["shipping.md"], size=200, overlap=200)
