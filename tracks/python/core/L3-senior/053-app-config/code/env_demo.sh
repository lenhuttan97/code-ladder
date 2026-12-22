show='import os; print(repr(os.environ.get("PORT")))'
python3 -c "$show"
PORT=9000 python3 -c "$show"
