"""A tiny Git: init, commit, log. Real Git can read what it writes."""
import hashlib
import sys
import time
import zlib
from pathlib import Path


class MiniGit:
    def __init__(self, folder, clock=time.time):
        self.folder, self.git = Path(folder), Path(folder) / ".git"
        self.clock = clock

    def init(self):
        for name in ("objects", "refs/heads"):
            (self.git / name).mkdir(parents=True)
        (self.git / "HEAD").write_text("ref: refs/heads/main\n")

    def commit(self, message, author="Lan <lan@example.com>"):
        lines = [f"tree {self._write_tree(self.folder)}"]
        parent = self._read_branch()
        if parent:
            lines.append(f"parent {parent}")
        when = f"{int(self.clock())} +0000"
        lines += [f"author {author} {when}", f"committer {author} {when}", "", message, ""]
        new = self._write("commit", "\n".join(lines).encode())
        self._branch_file().write_text(new + "\n")
        return new

    def log(self):
        current = self._read_branch()
        while current:
            header, _, message = self._read(current).partition(b"\n\n")
            yield current, message.decode().strip()
            parents = [line[7:] for line in header.decode().splitlines() if line.startswith("parent ")]
            current = parents[0] if parents else None

    def _write(self, kind, content):
        data = f"{kind} {len(content)}\0".encode() + content
        name = hashlib.sha1(data).hexdigest()
        path = self.git / "objects" / name[:2] / name[2:]
        if not path.exists():
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(zlib.compress(data))
        return name

    def _read(self, name):
        data = zlib.decompress((self.git / "objects" / name[:2] / name[2:]).read_bytes())
        return data.partition(b"\0")[2]

    def _write_tree(self, folder):
        entries = []
        for path in folder.iterdir():
            if path.name == ".git":
                continue
            if path.is_dir():
                entries.append((path.name + "/", b"40000", path.name, self._write_tree(path)))
            else:
                entries.append((path.name, b"100644", path.name, self._write("blob", path.read_bytes())))
        content = b"".join(
            mode + b" " + name.encode() + b"\0" + bytes.fromhex(object_id)
            for _, mode, name, object_id in sorted(entries))
        return self._write("tree", content)

    def _branch_file(self):
        return self.git / (self.git / "HEAD").read_text().removeprefix("ref: ").strip()

    def _read_branch(self):
        path = self._branch_file()
        return path.read_text().strip() if path.exists() else None


def main(arguments):
    repo = MiniGit(".")
    match arguments:
        case ["init"]:
            repo.init()
        case ["commit", message]:
            print(repo.commit(message))
        case ["log"]:
            for name, message in repo.log():
                print(name[:7], message)
        case _:
            sys.exit("usage: mini_git.py init | commit <message> | log")


if __name__ == "__main__":
    main(sys.argv[1:])
