"""One primary and its replicas. Each server is a separate SQLite database."""
import sqlite3


def new_server():
    conn = sqlite3.connect(":memory:", isolation_level=None)
    conn.execute("CREATE TABLE profiles (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
    return conn


class Cluster:
    def __init__(self, replica_count=1, synchronous=False):
        self.primary = new_server()
        self.replicas = [new_server() for _ in range(replica_count)]
        self.applied = [0] * replica_count
        self.log = []
        self.synchronous = synchronous

    def write(self, sql, args=()):
        """Commit on the primary and return the log position of this write."""
        self.primary.execute(sql, args)
        self.log.append((sql, args))
        if self.synchronous:
            for index in range(len(self.replicas)):
                self.catch_up(index)
        return len(self.log)

    def catch_up(self, index):
        """Replay the changes this replica has not applied yet, in order."""
        for sql, args in self.log[self.applied[index]:]:
            self.replicas[index].execute(sql, args)
        self.applied[index] = len(self.log)

    def lag(self, index):
        """Number of committed changes the replica has not applied."""
        return len(self.log) - self.applied[index]


def names(conn):
    return [name for (name,) in conn.execute("SELECT name FROM profiles ORDER BY id")]
