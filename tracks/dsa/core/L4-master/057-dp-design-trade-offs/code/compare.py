import random

from lcs import lcs_one_row, lcs_table, lcs_top_down, read_back

print("short:", lcs_top_down("database", "table"), lcs_one_row("database", "table"), read_back("database", "table"))

rng = random.Random(1)
a, b = ("".join(rng.choices("ACGT", k=300)) for _ in range(2))
length, states = lcs_top_down(a, b)
print(f"random text: {states:,} of {301 * 301:,} states visited, one row keeps 301 numbers")

length, states = lcs_top_down(a, a)
print(f"equal texts: {states:,} of {301 * 301:,} states visited")
print("same answers:", lcs_top_down(a, b)[0] == lcs_table(a, b)[-1][-1] == lcs_one_row(a, b))
