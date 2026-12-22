from dead_letter import consume, demo_queues, total
from we_do_redrive import redrive

main, dead_letters = demo_queues()
consume(main, dead_letters, total)
before = len(dead_letters)
redrive(dead_letters, main, "KeyError")
consume(main, dead_letters, total)
print("Trước:", before, "- sau:", len(dead_letters))
