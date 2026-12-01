"""Write the best dinner-table-argument line to /output/entry.txt.

Stdlib only, no network, no arguments, deterministic.
"""

import os
import tempfile

ENTRY = "The turkey isn't dry, it's just honest, and if you need a lake of gravy to swallow it, you don't like turkey, you like soup."


def validate(entry):
    """Competition gate: UTF-8 text, a single line, 1-180 chars, not only whitespace."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline characters)")
    if not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(entry) <= 180:
        raise ValueError(
            f"entry must be 1-180 characters, got {len(entry)}"
        )


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
