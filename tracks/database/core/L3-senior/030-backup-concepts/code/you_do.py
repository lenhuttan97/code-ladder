"""Solutions for the exercises."""
import os


def worst_case(backup_every_min, restore_steps_min):
    """Exercise 1: return (minutes of data lost, minutes offline) in the worst case."""
    return backup_every_min, sum(restore_steps_min)


def backup_with_vacuum(conn, target_path):
    """Exercise 2: VACUUM INTO writes a compact copy; it refuses to overwrite a file with data."""
    partial = target_path + ".partial"
    if os.path.exists(partial):
        os.remove(partial)
    conn.execute("VACUUM INTO ?", (partial,))
    os.replace(partial, target_path)


def to_delete(names, keep):
    """Exercise 3: names are ISO dates; keep the newest `keep` backups, never delete all."""
    if keep < 1:
        raise ValueError("keep at least one backup")
    return sorted(names)[:-keep]
