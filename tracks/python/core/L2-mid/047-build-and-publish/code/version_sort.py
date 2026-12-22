versions = ["0.10.0", "0.9.0", "1.0.0", "1.0.0rc1"]
print("as text:    ", sorted(versions))


def key(version):
    number, _, candidate = version.partition("rc")
    return [int(part) for part in number.split(".")], candidate == "", candidate


print("as versions:", sorted(versions, key=key))
