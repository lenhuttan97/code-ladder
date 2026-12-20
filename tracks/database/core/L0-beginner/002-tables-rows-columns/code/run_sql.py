import sqlite3
import re
import sys


def collapse_ws(s):
    """Thu gon khoang trang trong cau lenh SQL de in header gọn."""
    return re.sub(r'\s+', ' ', s).strip()


def split_statements(script):
    """Cat script thanh tung cau lenh; khong cat o dau ; nam trong chuoi."""
    buffer = ""
    for piece in script.split(";"):
        buffer += piece + ";"
        if sqlite3.complete_statement(buffer):
            yield buffer.rstrip(";").strip()
            buffer = ""
    if buffer.rstrip(";").strip():
        yield buffer.rstrip(";").strip()


def run_sql(path):
    """Mo co so du lieu SQLite trong bo nho boi sqlite3 (truong trinh Python)
    chay tung lenh trong file .sql, in header '-- <cau lenh>' truoc tung
    ket qua SELECT, va in NULL thanh tu 'NULL' thay cho o trong."""
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    had_error = False
    with open(path, encoding="utf-8") as f:
        script = f.read()
    for stmt in split_statements(script):
        if not stmt:
            continue
        try:
            cur.execute(stmt)
            conn.commit()
        except sqlite3.Error as e:
            print("-- ERROR:", e, file=sys.stderr)
            had_error = True
            continue
        if cur.description is not None:
            print("-- " + collapse_ws(stmt))
            rows = cur.fetchall()
            for row in rows:
                print(" | ".join("NULL" if c is None else str(c) for c in row))
    conn.close()
    if had_error:
        sys.exit(1)


if __name__ == "__main__":
    run_sql(sys.argv[1])
