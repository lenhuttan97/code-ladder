"""Check a script: spoken Vietnamese runs at roughly 200 syllables a minute."""
SYLLABLES_PER_MINUTE = 200


def minutes(script):
    return len(script.split()) / SYLLABLES_PER_MINUTE


def too_many_terms(script, terms, limit=3):
    used = [term for term in terms if term in script]
    return used if len(used) > limit else []


if __name__ == "__main__":
    script = "Hai người cùng dùng một giỏ hàng . " * 100
    print(f"{minutes(script):.1f} minutes")
    print(too_many_terms("def frame bytecode closure object", ["frame", "bytecode", "closure", "object"]))
