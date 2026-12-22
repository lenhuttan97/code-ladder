from importlib.metadata import PackageNotFoundError, version


def installed_version(name):
    try:
        return version(name)
    except PackageNotFoundError:
        return "chưa cài"


print(installed_version("khong-co-goi-nay"))
