import contextlib
import io
import shutil
import sqlite3
import tempfile
import unittest
from pathlib import Path

from migrate import MIGRATIONS, current_version, migrate

HERE = Path(__file__).parent


def schema(conn):
    return sorted(row[0] for row in conn.execute("SELECT sql FROM sqlite_schema WHERE sql IS NOT NULL"))


class MigrateTest(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:", isolation_level=None)
        self.addCleanup(self.conn.close)
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        for script in MIGRATIONS.glob("*.sql"):
            shutil.copy(script, self.folder)
        silent = contextlib.redirect_stdout(io.StringIO())
        silent.__enter__()
        self.addCleanup(silent.__exit__, None, None, None)

    def test_every_step_can_be_reverted(self):
        for script in (HERE / "you_do").glob("*.sql"):
            shutil.copy(script, self.folder)
        for version in range(1, 6):
            before = schema(self.conn)
            migrate(self.conn, version, self.folder)
            self.assertNotEqual(schema(self.conn), before)
            migrate(self.conn, version - 1, self.folder)
            self.assertEqual(schema(self.conn), before)
            migrate(self.conn, version, self.folder)

    def test_failed_script_leaves_no_trace(self):
        (self.folder / "004_bad.up.sql").write_text("CREATE TABLE half (id INTEGER);\nALTER TABLE nope ADD COLUMN x;")
        migrate(self.conn, 3, self.folder)
        before = schema(self.conn)
        with self.assertRaises(sqlite3.OperationalError):
            migrate(self.conn, 4, self.folder)
        self.assertEqual(schema(self.conn), before)
        self.assertEqual(current_version(self.conn), 3)


if __name__ == "__main__":
    unittest.main()
