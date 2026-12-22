"""Halve every .ppm file of a folder with a process pool."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

from images import half_size, read_ppm, write_ppm


def resize_one(source, target):
    """Runs in a worker: read, resize and write, so that no pixel crosses a process border."""
    temporary = Path(target).with_suffix(".part")
    write_ppm(temporary, *half_size(*read_ppm(source)))
    os.replace(temporary, target)


def resize_folder(source_folder, target_folder, pool):
    """Return (names done, {name: error}). One bad file does not stop the others."""
    target_folder = Path(target_folder)
    target_folder.mkdir(parents=True, exist_ok=True)
    futures = {
        pool.submit(resize_one, path, target_folder / path.name): path.name
        for path in sorted(Path(source_folder).glob("*.ppm"))
    }
    done, errors = [], {}
    for future in as_completed(futures):
        if error := future.exception():
            errors[futures[future]] = error
        else:
            done.append(futures[future])
    return sorted(done), errors


def main():
    source_folder, target_folder = sys.argv[1:]
    with ProcessPoolExecutor() as pool:
        done, errors = resize_folder(source_folder, target_folder, pool)
    print(f"resized {len(done)} files")
    for name, error in sorted(errors.items()):
        print(f"skipped {name}: {error}")
    return 1 if errors else 0


if __name__ == "__main__" and len(sys.argv) == 3:
    sys.exit(main())
