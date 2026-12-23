from similarity import cosine, load

query = load("e5")["queries"][0]
document = load("nomic")["docs"][0]
print(cosine(query, document))
