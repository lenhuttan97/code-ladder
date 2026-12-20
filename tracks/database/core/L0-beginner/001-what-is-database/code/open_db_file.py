import sqlite3
import tempfile
import os


def main():
    """Tao mot file CSDL .db, ghi du lieu, dong ket noi, mo lai de xoa rang du lieu duoc luu."""
    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = os.path.join(tmpdir, "thuvien.db")

        # Lan 1: mo file, tao bang, chen du lieu, dong.
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("CREATE TABLE sach (id INTEGER, tieu_de TEXT, gia INTEGER)")
        cur.execute("INSERT INTO sach VALUES (1, 'Lap trinh Python', 120000)")
        conn.commit()
        conn.close()

        # Lan 2: mo lai cung mot file, doc du lieu de kiem tra du lieu van con.
        conn = sqlite3.connect(db_path)
        cur = conn.cursor()
        cur.execute("SELECT * FROM sach")
        for row in cur.fetchall():
            print(" | ".join("" if c is None else str(c) for c in row))
        conn.close()


if __name__ == "__main__":
    main()
