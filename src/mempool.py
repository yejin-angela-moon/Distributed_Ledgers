"""Mempool utilities: selecting executable transactions."""
from typing import List, Dict, Any


def select_transactions(mempool: List[Dict[str, Any]], timestamp: int, genesis_time: int, limit: int) -> List[Dict[str, Any]]:
    """Select executable transactions by lock_time and sort by fee.

    - A transaction is executable if (timestamp - genesis_time) > tx['lock_time'].
    - Return up to `limit` transactions, highest fee first.
    """
    candidates: List[Dict[str, Any]] = []
    for tx in mempool:
        if (timestamp - genesis_time) > tx.get("lock_time", 0):
            candidates.append(tx)

    candidates.sort(key=lambda x: x.get("transaction_fee", 0), reverse=True)
    if len(candidates) > limit:
        return candidates[:limit]
    return candidates
