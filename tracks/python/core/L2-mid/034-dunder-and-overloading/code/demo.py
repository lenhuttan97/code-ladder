from money import Money

tea, cake = Money(30_000), Money(45_000)
print(tea + cake)
print(2 * tea, "|", tea * 2)
print([tea, cake])
print("equal:", tea == Money(30_000), "| cheaper:", tea < cake, "| max:", max(tea, cake))
print("in a set:", len({tea, Money(30_000), cake}))

for action in (lambda: tea + 5, lambda: tea + Money(1, "USD")):
    try:
        action()
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
