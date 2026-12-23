#!/usr/bin/env bash
# djnew.sh <lesson folder> <app> [drf]: create the shared Django skeleton
D=$(cd "$(dirname "$0")/../.." && pwd)/tracks/python/django/L2-mid; C=$D/$1/code; app=$2
mkdir -p $C/config $C/$app/migrations; cp $(dirname $0)/run_dj.sh $C/run.sh; chmod +x $C/run.sh
printf 'django==6.1.4\n' > $C/requirements.txt; [ "$3" = drf ] && echo 'djangorestframework==3.18.3' >> $C/requirements.txt
touch $C/config/__init__.py $C/$app/__init__.py $C/$app/migrations/__init__.py
cat > $C/manage.py <<'P'
#!/usr/bin/env python
import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)
P
cat > $C/config/settings.py <<P
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get("SECRET_KEY", "only-for-local-learning")
DEBUG = os.environ.get("DEBUG", "1") == "1"
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]

INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
$([ "$3" = drf ] && printf '    "rest_framework",\n')
    "$app",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
]

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

ROOT_URLCONF = "config.urls"
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": os.environ.get("DATABASE_PATH", BASE_DIR / "db.sqlite3"),
    }
}
LANGUAGE_CODE = "vi"
TIME_ZONE = "Asia/Ho_Chi_Minh"
USE_TZ = True
P
sed -i '/^$/N;/^\n    "'$app'"/s/^\n//' $C/config/settings.py
echo 'urlpatterns = []' > $C/config/urls.py
cat > $C/setup_demo.py <<'P'
# module: a throwaway in-memory database for the example scripts
import os

os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
os.environ["DATABASE_PATH"] = ":memory:"

import django
from django.core.management import call_command

django.setup()
call_command("migrate", verbosity=0)
P
