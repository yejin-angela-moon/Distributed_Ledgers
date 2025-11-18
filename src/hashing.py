"""Hashing utilities used by the client code.

Provides tx_hash (used for transaction and header hashing) and
merkle_hash (pairwise hashing for merkle tree construction).
"""
from hashlib import sha256
from typing import Any


def tx_hash(records: Any) -> str:
    """Deterministic hash for a record-like object.

    The function concatenates sorted field values (excluding 'hash') and
    returns a hex string prefixed with '0x'.
    """
    # If records is a dict-like mapping
    try:
        fields = records.keys()
        sorted_fields = sorted(fields)
        string_to_hash = ""
        for field in sorted_fields:
            if field == "hash":
                continue
            value = records[field]
            string_to_hash += str(value) + ","
    except Exception:
        # Fallback: stringify whole record
        string_to_hash = str(records)

    return f'0x{sha256(string_to_hash.encode()).hexdigest()}'


def merkle_hash(leaf1: Any, leaf2: Any) -> str:
    """Hash two leaves deterministically.

    Normalizes non-string leaves to strings (empty string for falsy zero/None)
    so pairing with 0 (as in the original script) is handled safely.
    """
    l1 = "" if leaf1 in (None, 0) else str(leaf1)
    l2 = "" if leaf2 in (None, 0) else str(leaf2)

    # Deterministic ordering
    if l1 < l2:
        concat = l1 + l2
    else:
        concat = l2 + l1

    return sha256(concat.encode()).hexdigest()
