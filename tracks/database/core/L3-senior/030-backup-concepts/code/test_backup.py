import os
import sqlite3
import tempfile
import unittest

from full_backup import restore_and_check, take_backup
from point_in_time import recover
from shop_db import create, summary
from we_do_restore_chain import BACKUPS, restore_chain
from you_do import backup_with_vacuum, to_delete, worst_case


class BackupTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = folder.name
        _, self.live = create(self.folder)
        self.addCleanup(self.live.close)
        self.backup = os.path.join(self.folder, "backup.db")
        self.restored = os.path.join(self.folder, "restored.db")

    def test_restore_matches(self):
        restore_and_check(self.backup, self.restored, take_backup(self.live, self.backup))

    def test_wrong_content_is_detected(self):
        take_backup(self.live, self.backup)
        with self.assertRaisesRegex(RuntimeError, "expected"):
            restore_and_check(self.backup, self.restored, (99, 0))

    def test_damaged_file_is_detected(self):
        expected = take_backup(self.live, self.backup)
        os.truncate(self.backup, 5000)
        with self.assertRaises((RuntimeError, sqlite3.DatabaseError)):
            restore_and_check(self.backup, self.restored, expected)

    def test_recover_just_before_the_mistake(self):
        self.assertEqual(summary(recover("10:04")), (3, 600))

    def test_chain(self):
        self.assertEqual(restore_chain(BACKUPS, "wed"), ["wed"])
        with self.assertRaises(ValueError):
            restore_chain([("mon", "incremental")], "mon")

    def test_exercises(self):
        self.assertEqual(worst_case(60, [10, 25, 5]), (60, 40))
        backup_with_vacuum(self.live, self.backup)
        backup_with_vacuum(self.live, self.backup)
        restore_and_check(self.backup, self.restored, (3, 300))
        self.assertEqual(to_delete(["2026-12-03", "2026-12-01", "2026-12-02"], 2), ["2026-12-01"])
        with self.assertRaises(ValueError):
            to_delete(["2026-12-01"], 0)


if __name__ == "__main__":
    unittest.main()
