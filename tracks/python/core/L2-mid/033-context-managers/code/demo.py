class Door:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        print(f"open {self.name}")
        return self

    def __exit__(self, error_type, error, traceback):
        print(f"close {self.name}, error: {error_type.__name__ if error_type else None}")
        return False


with Door("kitchen") as door:
    print(f"inside {door.name}")

try:
    with Door("garage"):
        raise ValueError("lights are off")
except ValueError as error:
    print("still raised:", error)
