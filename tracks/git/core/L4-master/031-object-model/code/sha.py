import hashlib


def object_id(kind, content):
    return hashlib.sha1(f"{kind} {len(content)}\0".encode() + content).hexdigest()


if __name__ == "__main__":
    print("git id:  ", object_id("blob", b"tea\n"))
    print("raw sha1:", hashlib.sha1(b"tea\n").hexdigest())
