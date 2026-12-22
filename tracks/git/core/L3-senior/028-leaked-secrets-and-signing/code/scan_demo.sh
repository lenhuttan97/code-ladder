source ./repo.inc
git init -q shop && cd shop
commit app.py 'print("hi")' "Start"
python3 "$here/find_secrets.py" . && echo "clean"
commit db.py 'URL = "postgresql://app:hunter22@db/shop"' "Add database"
commit deploy.sh 'export KEY=AKIAIOSFODNN7EXAMPLE' "Add deploy"
git rm -q deploy.sh && git commit -q -m "Remove deploy"
python3 "$here/find_secrets.py" . || echo "exit code $?"
