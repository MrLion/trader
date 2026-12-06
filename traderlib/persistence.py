"""Shared single-file persistence helpers."""

import json
import os
import tempfile
from pathlib import Path


def atomic_write_json(filepath: Path, data: dict) -> None:
    """Write JSON atomically using temp file + rename.

    Prevents data corruption if process crashes during write.
    Replaces a single file atomically; does not lock concurrent writers.
    """
    filepath = Path(filepath)
    dir_name = filepath.parent

    # Write to temp file in same directory (atomic rename requires same filesystem)
    fd, temp_path = tempfile.mkstemp(dir=dir_name, suffix='.tmp')
    try:
        with os.fdopen(fd, 'w') as f:
            json.dump(data, f, indent=2)
        # Atomic rename - replaces target file only if write succeeds
        os.replace(temp_path, filepath)
    except Exception:
        # Clean up temp file on any error
        try:
            os.unlink(temp_path)
        except FileNotFoundError:
            pass
        raise

