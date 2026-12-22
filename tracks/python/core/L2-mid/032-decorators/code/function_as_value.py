def shout(text):
    return text.upper() + "!"


def twice(function):
    def wrapper(text):
        return function(function(text))

    return wrapper


very_loud = twice(shout)
print(very_loud("xin chào"))
