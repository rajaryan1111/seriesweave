"""Copy only pinned production files from a reviewed checkout to a new folder."""

import hashlib
import sys
from pathlib import Path


def stage(dest: Path):
    files = {}
    for line in Path("runtime.sha256").read_text().splitlines():
        pin, name = line.split("  ", 1)
        path = Path(name)
        if (
            path.is_absolute()
            or ".." in path.parts
            or path.is_symlink()
            or path.resolve() != Path.cwd() / path
            or path in files
        ):
            raise ValueError("Unsafe path")
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != pin:
            raise ValueError("Changed file: " + name)
        files[path] = raw
    if len(files) != 19:
        raise ValueError("Unexpected deployment inventory")
    dest.mkdir(mode=0o700)
    for path, raw in files.items():
        out = dest / path
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(raw)


if __name__ == "__main__":
    stage(Path(sys.argv[1]))
