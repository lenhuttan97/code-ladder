from pathlib import Path


class Notes:
    """Bộ nhớ ngoài: ghi chú nằm trên đĩa, không chiếm context cho tới khi đọc."""

    def __init__(self, folder: Path):
        self.folder = folder.resolve()

    def _path(self, name: str) -> Path:
        path = (self.folder / name).resolve()
        if path.parent != self.folder:  # tên do mô hình chọn, không tin được
            raise ValueError(f"tên ghi chú không hợp lệ: {name}")
        return path

    def write(self, name: str, text: str) -> None:
        self._path(name).write_text(text, encoding="utf-8")

    def read(self, name: str) -> str:
        path = self._path(name)
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def names(self) -> list[str]:
        return sorted(p.name for p in self.folder.iterdir())
