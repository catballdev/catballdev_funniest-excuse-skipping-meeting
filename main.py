"""Write the competition entry to the grader output directory.

Reads line.txt located next to this file and writes its exact bytes to
entry.txt inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
Deterministic, minimal, and standard-library only.
"""

from pathlib import Path
import os

def _write_entry(out_dir: Path, entry_bytes: bytes) -> Path:
    """Write bytes to out_dir/entry.txt and make the file world-readable.

    Returns the path written.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(entry_bytes)
    os.chmod(out_path, 0o644)
    return out_path


def main() -> None:
    # Read the source file next to this script as raw bytes
    src = Path(__file__).resolve().parent / "line.txt"
    entry_bytes = src.read_bytes()

    # Delegate writing and file mode handling to the helper
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    _write_entry(out_dir, entry_bytes)


if __name__ == "__main__":
    main()
