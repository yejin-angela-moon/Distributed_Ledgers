"""Mining / proof-of-work helper."""
from typing import Dict, Any
from .hashing import tx_hash


def mine_block(header: Dict[str, Any]) -> Dict[str, Any]:
    """Simple proof-of-work: find a nonce such that the header hash has
    a number of leading zeros specified by header['difficulty'].
    """
    nonce = 0
    difficulty = int(header.get("difficulty", 0))
    target_prefix = "0" * difficulty

    print(f"Mining block with difficulty {difficulty} (need {difficulty} leading zeros)...")

    while True:
        header["nonce"] = nonce
        header_hash = tx_hash(header)

        hash_without_prefix = header_hash[2:]
        if hash_without_prefix.startswith(target_prefix):
            print(f"Found valid hash after {nonce} attempts!")
            print(f"Nonce: {nonce}")
            print(f"Hash: {header_hash}")
            header["hash"] = header_hash
            return header

        nonce += 1

        if nonce % 10000 == 0:
            print(f"Tried {nonce} nonces, current hash: {header_hash}")
