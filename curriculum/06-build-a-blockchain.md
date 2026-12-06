# Phase 06 — Build Your Own Blockchain (`minichain`, in Rust)

> **Days 26–33** · Prereqs: Phases 02–05 + the Rust side track

## Why this matters

Building a chain end to end forces every decision you've studied so far: data model,
consensus, networking, storage, mempool, APIs. Afterwards, every real chain's design reads
like a list of choices you've made yourself.

## Outcomes

- A working multi-node blockchain: PoW, signed transactions, mempool, P2P sync, reorgs, persistence, RPC, wallet.
- A pluggable consensus interface (Phase 07 swaps in BFT proof-of-stake).
- Measured data on how block time and latency affect stale blocks and 51% attacks.

## Architecture (Cargo workspace)

```
projects/p06-minichain/
  crates/
    primitives/   hashes, Ed25519 keys, addresses (bech32m or base58check)
    types/        Block, Header, Tx; canonical serialization + hashing
    consensus/    trait Consensus { validate_header, fork_choice, produce } → PoW now, BFT in Phase 07
    state/        accounts (balance, nonce), state root, apply/undo for reorgs
    mempool/      validation, per-sender nonce queues, feerate ordering, eviction, replace-by-fee
    p2p/          tokio TCP, P02.2-style framing, handshake, gossip, sync, peer scoring
    storage/      sled or RocksDB: blocks, block index, state, undo data (atomic batches)
    rpc/          JSON-RPC (jsonrpsee or axum)
    node/         binary that wires it all together (clap config, tracing logs)
    wallet-cli/   keygen, build + sign offline, broadcast, balance
  explorer/       minimal web UI
  docker/         5-node compose file + tc netem chaos scripts
  docs/adr/       Architecture Decision Records
```

## Design decisions: write ADRs *before* coding

| Decision | Recommendation (justify yours) |
|---|---|
| Data model | **Account model** with nonces. You just built UTXO-world in Python, so this doubles your coverage and prepares you for Ethereum and Solana |
| Signatures | **Ed25519** (`ed25519-dalek`): same curve as Solana and Monero |
| Hash | SHA-256 or BLAKE3. Document the domain separation |
| Serialization | Canonical binary (Borsh or hand-rolled). Reject non-canonical encodings |
| Block time & difficulty | ~10 s target; per-block LWMA *or* Bitcoin-style epochs. Compare both in a sim |
| Fork choice | Most cumulative work; deterministic tie-break |
| Replay protection | `chain_id` + per-account nonce inside the signed payload |
| Networking | Raw tokio TCP with your own framing (libp2p is a ☆ milestone) |
| Monetary policy | Block reward + halving; fees to the producer (or burned: your call, with reasoning) |

## Milestones (each one has tests)

| # | Milestone | Acceptance |
|---|---|---|
| M0 | Rust readiness: tokio echo server, `thiserror` parser, `proptest` | Side track done |
| M1 | Types, canonical serialization, genesis, chain linking | Flipping any byte → validation fails (property test) |
| M2 | PoW, compact target, difficulty adjustment, timestamp rules (MTP, future limit) | Sim: hashrate ×4 → block time recovers; bad timestamps rejected |
| M3 | Accounts, signed txs, state transition `apply_block`, **undo log**, state root | Invalid sig / bad nonce / overspend rejected; apply→undo restores the exact root |
| M4 | Mempool + block producer: nonce ordering, feerate priority, limits, RBF; coinbase reward | Stress test with 10k txs; nonce gaps handled |
| M5 | P2P: handshake (version, chain_id, genesis, best height), peer manager, tx/block gossip, **headers-first sync**, misbehavior bans | A fresh node syncs from genesis; a malformed-message fuzz test can't crash the node |
| M6 | Block tree, fork choice, **reorgs** (undo + reapply, orphaned txs back to the mempool) | Partition → both sides mine → heal → all nodes converge on one tip |
| M7 | Persistence and crash safety (atomic writes), `--reindex` | Kill -9 mid-block → consistent state on restart |
| M8 | JSON-RPC (`getBlock`, `getTx`, `getBalance`, `sendRawTx`, `getPeers`, `getMempool`) + wallet CLI | Wallet signs offline, the node accepts the tx |
| M9 | Explorer UI: blocks, txs, accounts, mempool, peers | Screenshot artifact |
| M10 | 5-node Docker testnet + chaos (latency, loss, partitions) + **51% double-spend** | Recorded demo: a confirmed tx gets reversed by a majority attacker |
| ☆ M11 | Light client: header sync + Merkle proofs for txs and state | |
| ☆ M12 | WASM smart contracts (wasmi/wasmtime) with gas metering | Deploy and call a counter contract |
| ☆ M13 | Replace TCP with rust-libp2p (gossipsub + Kademlia discovery) | |

**Useful crates:** tokio, serde, borsh, sha2/blake3, ed25519-dalek, sled/rocksdb, jsonrpsee/axum,
clap, tracing, thiserror/anyhow, proptest, criterion.

## Key terms

account model · state transition function · state root · undo log · canonical serialization ·
replay protection · chain_id · nonce · fork choice · block tree · reorg depth · LWMA ·
mempool eviction · headers-first sync · peer scoring · atomic batch · crash consistency · ADR

## Read / watch

- *The Rust Programming Language* (through ch. 16), the Tokio tutorial, *Rust for Rustaceans* (selected chapters)
- Ivan Kuznetsov (Jeiwan), *Building Blockchain in Go*: an architecture reference to translate into Rust
- Bitcoin Core `validation.cpp`: `ConnectBlock`, `DisconnectBlock`, `ActivateBestChain`, `CBlockIndex`
- Ethereum yellow paper §4 (world state, accounts) for the account model
- zawy12's difficulty-algorithm notes (LWMA) on GitHub

## Checkpoint

1. Exactly what data must you store to undo a block?
2. How does your node choose between two tips with equal work?
3. What stops a signed tx from being replayed twice, or on another chain?
4. Show your measurements: how did block time and latency affect the stale rate?
5. What happens if the node crashes halfway through applying a block?
6. How could a malicious peer waste your node's resources during sync? List your mitigations.

## Day plan

| Day | Ship |
|---|---|
| D26 | ADRs, workspace layout, M1 |
| D27 | M2 |
| D28 | M3 |
| D29 | M4 |
| D30–31 | M5 |
| D32 | M6, M7 |
| D33 | M8, M10 demo (M9 can slip), checkpoint |

> Behind schedule? Cut M9 and run the M10 attack demo after Phase 07. Never cut M6 (reorgs).
