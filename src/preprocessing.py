"""Dataset inspection and validation helpers.

Implement format-specific parsing only after the actual RDD2022 annotations
have been inspected. Do not assume the source annotations are already YOLO.
"""

from pathlib import Path


def count_files(folder: str | Path, suffixes: tuple[str, ...] = (".jpg", ".jpeg", ".png")) -> int:
    """Count files with selected image suffixes in a folder recursively."""
    root = Path(folder)
    if not root.exists():
        raise FileNotFoundError(f"Folder does not exist: {root}")
    return sum(1 for path in root.rglob("*") if path.is_file() and path.suffix.lower() in suffixes)
