# Phase 00 — Setup & the Learning System

> **Day 0** · ~1 day · Prereqs: none

## Goals

- A toolchain that won't cost you a day of setup in the middle of a phase.
- The learning loop running from the start: journal, glossary, notes, daily pushes.
- Your first security habit: **verifying software you download**.

## Install now (Phases 01–05)

| Tool | Why | Install (macOS) | Check |
|---|---|---|---|
| Python 3.12+ via `uv` | Phases 01–05 | `uv python install 3.12` | `uv run --python 3.12 python -V` |
| pytest + hypothesis | Tests and property tests | `uv add --dev pytest hypothesis` (per project) | `pytest --version` |
| Rust (rustup) | Side track now, main language from Phase 06 | `curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs \| sh` | `rustc -V && cargo -V` |
| Docker | Multi-node testnets | already installed | `docker run --rm hello-world` |
| Wireshark + tcpdump | See real packets | `brew install --cask wireshark` | open Wireshark |
| jq | Read JSON-RPC output | `brew install jq` | `jq --version` |
| Bitcoin Core | Regtest/signet node | **download from bitcoincore.org and verify it** (below) | `bitcoind -version` |
| Editor | VS Code or Zed, plus rust-analyzer and the Python extension | | |

## Install later (at the start of each phase, because versions move fast)

| Phase | Tools |
|---|---|
| 08 | Foundry (`forge`, `cast`, `anvil`), a browser wallet on a test profile |
| 09 | Solana CLI (Anza), Anchor via `avm`, LiteSVM: follow solana.com/docs installation |
| 10 | Monero CLI (`monerod`, `monero-wallet-rpc`) from getmonero.org (verify hashes), Circom + snarkjs or Noir (`nargo`) |
| 11 | Polar (Lightning regtest GUI) or Docker LND/Core Lightning |
| 12 | Slither, Aderyn, Echidna/Medusa, cargo-fuzz |

## The first security exercise: verify Bitcoin Core

Don't just `brew install`. Do it the way a node operator does:

1. Download the release archive for `arm64-apple-darwin` plus `SHA256SUMS` and `SHA256SUMS.asc`
   from bitcoincore.org.
2. `shasum -a 256 --check SHA256SUMS --ignore-missing` must show your file `OK`.
3. Import a few builder keys (from the `guix.sigs` repo's `builder-keys/`) and run
   `gpg --verify SHA256SUMS.asc SHA256SUMS`. Several good signatures is what you want.
4. Write `notes/00-setup/verifying-downloads.md`: what each step protects against (corrupted
   download, compromised mirror, malicious build) and what it does **not** protect against.

## Rust side track (Day 1 → Day 25, 45 min/day)

| Days | Material |
|---|---|
| 1–7 | The Rust Book ch. 1–8 + Rustlings (variables → collections) |
| 8–14 | Book ch. 9–13 (errors, generics, traits, lifetimes, tests, closures/iterators) + Rustlings |
| 15–21 | Book ch. 15–16 (smart pointers, concurrency) + Tokio tutorial (async, TCP) |
| 22–25 | Port `bytekit` (P01.1) to Rust as a warm-up crate with `cargo test` |

## Day 0 tasks

- [ ] Read `README.md` and `docs/LEARNING-METHOD.md`
- [ ] Install the "now" toolchain; verify Bitcoin Core (above)
- [ ] Create a GitHub remote for this repo and push
- [ ] **Baseline essay** (`journal/day-00-baseline.md`): without googling, write what you think a
      blockchain, Bitcoin, mining, a wallet, a smart contract and a "node" are. We'll compare it
      with your Day-77 understanding. It makes a great before/after artifact.
- [ ] Set up spaced repetition: Anki, or `notes/flashcards.md` with Q/A pairs
- [ ] First journal entry, then commit and push

## Done when

All "now" tools answer their check command, Bitcoin Core is verified, the baseline essay is
written, and the repo is on GitHub.
