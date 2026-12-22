small, also_small = int("256"), int("256")
big, also_big = int("257"), int("257")
print("256:", small == also_small, small is also_small)
print("257:", big == also_big, big is also_big)
