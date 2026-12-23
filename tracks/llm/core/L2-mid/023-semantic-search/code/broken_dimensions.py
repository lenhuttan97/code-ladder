from db import connect, literal

with connect() as conn:
    other = [0.1] * 768  # a vector from a different model
    conn.execute("INSERT INTO docs VALUES (99, 'store', 'thử', %s)", (literal(other),))
