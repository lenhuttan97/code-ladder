import setup_demo  # noqa: F401
from django.contrib.auth import authenticate
from django.contrib.auth.models import Group, Permission, User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

lan = User.objects.create_user("lan", password="con-meo-an-ca-kho")
algorithm, iterations, *_ = lan.password.split("$")
print("stored as:", algorithm, "| contains the password:", "con-meo" in lan.password)
print("right:", authenticate(username="lan", password="con-meo-an-ca-kho"), "| wrong:", authenticate(username="lan", password="x"))

for password in ("123", "password1234"):
    try:
        validate_password(password)
        print(password, "accepted")
    except ValidationError as error:
        print(password, "refused:", len(error.messages), "reason(s)")

editors = Group.objects.create(name="editors")
editors.permissions.add(Permission.objects.get(codename="publish_note"))
print("before:", lan.has_perm("notes.publish_note"))
lan.groups.add(editors)
print("same object:", lan.has_perm("notes.publish_note"), "| fetched again:", User.objects.get(pk=lan.pk).has_perm("notes.publish_note"))
