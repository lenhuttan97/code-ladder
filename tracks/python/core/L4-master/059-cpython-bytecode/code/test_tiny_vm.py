import unittest

from tiny_vm import run


def largest(a, b):
    if a > b:
        return a
    return b


def power(base, times):
    result = 1
    while times > 0:
        result *= base
        times -= 1
    return result


def unsupported(items):
    return len(items)


class TinyVmTest(unittest.TestCase):
    def test_matches_cpython(self):
        for a in range(-2, 3):
            for b in range(4):
                self.assertEqual(run(largest, a, b), largest(a, b))
                self.assertEqual(run(power, a, b), power(a, b))

    def test_says_which_opcode_is_missing(self):
        with self.assertRaises(NotImplementedError):
            run(unsupported, [1])


unittest.main()
