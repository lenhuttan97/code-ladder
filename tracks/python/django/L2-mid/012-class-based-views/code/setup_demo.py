# module: a throwaway in-memory database for the example scripts
import os

os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
os.environ["DATABASE_PATH"] = ":memory:"

import django
from django.core.management import call_command

django.setup()
call_command("migrate", verbosity=0)
