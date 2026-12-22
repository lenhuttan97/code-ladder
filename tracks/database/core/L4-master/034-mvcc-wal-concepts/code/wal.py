# module: a tiny key-value store that logs every change before touching its data pages.
import copy


class Crash(Exception):
    pass


class LoggedStore:
    def __init__(self):
        self.log = []
        self.disk = {}
        self.memory = {}

    def transfer(self, source, target, amount, crash_before_commit=False):
        for key, change in ((source, -amount), (target, amount)):
            value = self.memory[key] + change
            self.log.append(("set", key, value))
            self.memory[key] = value
        if crash_before_commit:
            raise Crash
        self.log.append(("commit",))

    def checkpoint(self):
        """Only call this between transactions: copy memory to disk, then start a new log."""
        self.disk = copy.deepcopy(self.memory)
        self.log.clear()

    def recover(self):
        """After a crash, memory is gone. Rebuild it from disk plus the committed log records."""
        self.memory = copy.deepcopy(self.disk)
        pending = {}
        for record in self.log:
            if record[0] == "commit":
                self.memory.update(pending)
                pending = {}
            else:
                _, key, value = record
                pending[key] = value
