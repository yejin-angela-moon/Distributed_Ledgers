"""Small helpers for file I/O used by the client entrypoint."""
import json
from typing import Any


def load_json(path: str) -> Any:
    """Load JSON from path and return parsed data.

    Keeps behavior minimal: raises IOError/JSONDecodeError to the caller.
    """
    with open(path, "r") as fh:
        return json.load(fh)
