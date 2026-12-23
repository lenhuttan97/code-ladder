from batching import continuous_batching, static_batching

lengths = [5, 90, 10, 8, 100, 6, 12, 9, 7, 80, 11, 5]  # tokens to generate per request
for name, run in (("static", static_batching), ("continuous", continuous_batching)):
    steps, used = run(lengths, slots=4)
    print(f"{name:10}: {steps} forward passes, {used:.0%} of the slots do useful work")
