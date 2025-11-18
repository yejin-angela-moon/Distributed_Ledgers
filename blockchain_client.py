"""Entry point that assembles a block from mempool transactions and mines it.

This file is now a thin orchestrator that uses the `client` package for
I/O, hashing, merkle and mining helpers.
"""
from src.file_io import load_json
from src.mempool import select_transactions
from src.merkle import compute_merkle_root
from src.miner import mine_block
from src.hashing import tx_hash


def main():
    # Load data files
    blockchain = load_json("blockchain.json")
    recent_block = blockchain[-1]
    recent_block_header = recent_block["header"]
    recent_block_header_hash = recent_block_header["hash"]
    print(f"Most recent block header hash: {recent_block_header_hash}")

    block_limit = 100
    genesis_time = 1697412600

    timestamp_to_be_mined = recent_block_header["timestamp"]
    mempool = load_json("mempool.json")

    selected_txs = select_transactions(mempool, timestamp_to_be_mined, genesis_time, block_limit)
    print(selected_txs)
    print(f"Selected {len(selected_txs)} transactions for the new block.")

    keys = load_json("keys.json")

    merkle_root = compute_merkle_root(selected_txs)
    print(f"Merkle root: {merkle_root}")

    block_header = {
        "height": recent_block_header["height"] + 1,
        "previous_block_header_hash": recent_block_header_hash,
        "timestamp": timestamp_to_be_mined + 10,
        "transactions_merkle_root": f"0x{merkle_root}",
        "transactions_count": len(selected_txs),
        "miner": keys[selected_txs[0]["sender"]] if selected_txs else None,
        "nonce": 0,
        "difficulty": (recent_block_header["height"] + 1) % 50,
    }

    block_hash = tx_hash(block_header)
    print(f"New block header hash: {block_hash}")
    block_header["hash"] = block_hash

    print(block_header)

    # Mine the block (Proof-of-work)
    mined_block_header = mine_block(block_header)
    print("\nFinal mined block header:")
    print(mined_block_header)


if __name__ == "__main__":
    main()

