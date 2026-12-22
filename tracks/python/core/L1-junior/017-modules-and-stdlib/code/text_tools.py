def clean_name(name):
    words = name.split()
    return " ".join(words).title()


if __name__ == "__main__":
    print(clean_name("  lan   anh "))
