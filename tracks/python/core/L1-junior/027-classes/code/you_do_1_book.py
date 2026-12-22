class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def is_long(self):
        return self.pages > 300


print(Book("Truyện ngắn", 120).is_long())
print(Book("Tiểu thuyết", 450).is_long())
