from dataclasses import FrozenInstanceError, dataclass


@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int = 0

    def __post_init__(self):
        if self.major < 0 or self.minor < 0:
            raise ValueError("version numbers cannot be negative")

    @property
    def is_stable(self):
        return self.major >= 1


release = Version(1, 2)
print("newest:", max(Version(1, 2), Version(1, 10), Version(0, 9)))
print("in a set:", len({release, Version(1, 2)}), "| stable:", release.is_stable)

for action in (lambda: setattr(release, "minor", 3), lambda: Version(-1)):
    try:
        action()
    except (FrozenInstanceError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")
