import weakref


class Image:
    def __init__(self, name):
        self.name = name


strong, weak = {}, weakref.WeakValueDictionary()
image = Image("logo")
strong["logo"] = weak["logo"] = image

del image
print("strong cache keeps it:", "logo" in weak)
strong.clear()
print("weak cache lets it go:", "logo" in weak)
