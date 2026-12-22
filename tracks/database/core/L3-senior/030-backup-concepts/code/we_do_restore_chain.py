"""Which backup files are needed to restore to a given day?"""

BACKUPS = [
    ("sun", "full"),
    ("mon", "incremental"),
    ("tue", "incremental"),
    ("wed", "full"),
    ("thu", "incremental"),
]


def restore_chain(backups, day):
    days = [name for name, _ in backups]
    chain = []
    for name, kind in reversed(backups[: days.index(day) + 1]):
        chain.append(name)
        if kind == "full":
            return chain[::-1]
    raise ValueError("no full backup before this day")


if __name__ == "__main__":
    print(restore_chain(BACKUPS, "tue"))
    print(restore_chain(BACKUPS, "thu"))
