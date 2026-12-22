import dis


def opcodes(function):
    return [i.opname for i in dis.get_instructions(function)]


def folded():
    return 60 * 60 * 24


def with_list(items):
    return [item * 2 for item in items]


if __name__ == "__main__":
    print("1.", folded.__code__.co_consts, opcodes(folded))
    print("2.", "MAKE_FUNCTION" in opcodes(with_list), "FOR_ITER" in opcodes(with_list))
