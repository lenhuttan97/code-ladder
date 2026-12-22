# module: a tiny multi-version store. Updating a row adds a version instead of overwriting.
from dataclasses import dataclass


class WriteConflict(Exception):
    pass


@dataclass
class Version:
    value: object
    created_by: int
    deleted_by: int | None = None


class Transaction:
    def __init__(self, store, number, snapshot):
        self.store, self.number, self.snapshot = store, number, snapshot

    def _sees(self, number):
        return number == self.number or number in self.snapshot

    def read(self, key):
        for version in reversed(self.store.rows.get(key, [])):
            deleted = version.deleted_by is not None and self._sees(version.deleted_by)
            if self._sees(version.created_by) and not deleted:
                return version.value
        return None

    def write(self, key, value):
        versions = self.store.rows.setdefault(key, [])
        if versions:
            newest = versions[-1]
            if not self._sees(newest.created_by):
                raise WriteConflict(f"{key} was changed by transaction {newest.created_by}")
            newest.deleted_by = self.number
        versions.append(Version(value, created_by=self.number))

    def commit(self):
        self.store.committed.add(self.number)
        self.store.active.remove(self)


class Store:
    def __init__(self):
        self.rows, self.committed, self.active, self.last_number = {}, set(), [], 0

    def begin(self):
        self.last_number += 1
        transaction = Transaction(self, self.last_number, frozenset(self.committed))
        self.active.append(transaction)
        return transaction

    def vacuum(self):
        """Drop versions that no active or future transaction can see."""
        removed = 0
        for key, versions in self.rows.items():
            kept = [v for v in versions if not self._dead(v)]
            removed += len(versions) - len(kept)
            self.rows[key] = kept
        return removed

    def _dead(self, version):
        return version.deleted_by in self.committed and all(
            version.deleted_by in t.snapshot for t in self.active
        )
