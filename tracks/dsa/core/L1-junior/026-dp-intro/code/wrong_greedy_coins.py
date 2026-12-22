amount, used = 6, []
for coin in [4, 3, 1]:
    while amount >= coin:
        amount -= coin
        used.append(coin)
print(used)
