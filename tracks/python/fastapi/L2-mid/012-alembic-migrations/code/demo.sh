dir=$(mktemp -d); cp -r project/. "$dir"; cd "$dir"
quiet() { "$@" 2>&1 | grep -v '^INFO.*\(Context\|DDL\|SQLiteImpl\)' | sed -E 's/^INFO +\[[^]]*\] //'; }
sql() { python3 -c "import sqlite3,sys; c=sqlite3.connect('shop.db'); print(c.execute(sys.argv[1]).fetchall()); c.commit()" "$1"; }
echo '$ alembic upgrade 0001'; quiet alembic upgrade 0001
sql "INSERT INTO customers (name) VALUES ('Lan'), ('Minh') RETURNING id" > /dev/null
echo '$ alembic upgrade head'; quiet alembic upgrade head
sql "SELECT * FROM customers"
echo '$ alembic current'; quiet alembic current
echo '$ alembic history'; quiet alembic history
echo '$ alembic check'; quiet alembic check
echo '$ alembic downgrade -1'; quiet alembic downgrade -1
sql "SELECT * FROM customers"
