"""Merkle tree helpers."""
from typing import List, Dict, Any
from .hashing import tx_hash, merkle_hash


def merkle_leaves(txs: List[Dict[str, Any]]) -> List[str]:
    """Return the first layer of merkle leaves (pairwise hashed).

    If an odd leaf remains, it is paired with an empty value.
    """
    leaves: List[str] = []
    i = 0
    n = len(txs)
    while i < n:
        left = tx_hash(txs[i])
        if i + 1 < n:
            right = tx_hash(txs[i + 1])
        else:
            right = 0
        leaves.append(merkle_hash(left, right))
        i += 2
    return leaves


def compute_merkle_root(txs: List[Dict[str, Any]]) -> str:
    """Compute merkle root from a list of transactions.

    Returns the final hex digest string (without 0x prefix).
    """
    if not txs:
        return ""

    leaves = merkle_leaves(txs)
    # Build upper layers
    while len(leaves) > 1:
        new_leaves: List[str] = []
        i = 0
        n = len(leaves)
        while i < n:
            left = leaves[i]
            if i + 1 < n:
                right = leaves[i + 1]
            else:
                right = 0
            new_leaves.append(merkle_hash(left, right))
            i += 2
        leaves = new_leaves

    return leaves[0]
