# Projects

All code lives here, one folder per project: `pNN-short-name/` (e.g. `p02-framed-chat/`).
Libraries that grow across phases keep one folder: `pybtc/` grows through Phases 03–05, and
`p06-minichain/` grows through Phases 06, 07, 11 and 12.

## Every project has

```
pNN-name/
  README.md     what it is · why it exists · how to run · how to test · what I learned
  src/ or crates/
  tests/        official test vectors first, then property and fuzz tests
  vectors/      (optional) test-vector files with their source noted
```

## Conventions

- **Python:** `uv init`, `pytest`, `hypothesis`; Python 3.12+; type hints
- **Rust:** a Cargo workspace per project; `cargo test`, `cargo clippy -- -D warnings`, `cargo fmt`
- **Solidity:** Foundry (`forge test -vvv`); fuzz and invariant tests for anything holding value
- **TypeScript:** pnpm; strict mode
- **Keys:** regtest/devnet keys only. Never commit real secrets (see `.gitignore`)

## Index

| ID | Project | Phase | Status |
|---|---|---|---|
| P00 | python-warmup | 00 | ⬜ |
| P01.1 | bytekit | 01 | ⬜ |
| P01.2 | merkle | 01 | ⬜ |
| P01.3 | field | 01 | ⬜ |
| P02.2 | framed-chat | 02 | ⬜ |
| P02.3 | gossip-sim | 02 | ⬜ |
| P02.4 | kademlia-lite | 02 | ⬜ |
| P03.x / P05.x | pybtc | 03–05 | ⬜ |
| P04.2 | regtest-lab | 04 | ⬜ |
| P04.3 | chainpeek | 04 | ⬜ |
| P05.5 | spvnode | 05 | ⬜ |
| P06 | minichain | 06–07 | ⬜ |
| P07.1 | raft | 07 | ⬜ |
| P08.1 | rlp-mpt | 08 | ⬜ |
| P08.2 | tiny-evm | 08 | ⬜ |
| P08.4 | mini-amm | 08 | ⬜ |
| P09.1 | poh | 09 | ⬜ |
| P09.4 | anchor-escrow | 09 | ⬜ |
| P10.x | monero-crypto (stealth, LSAG, RingCT) | 10 | ⬜ |
| P10.5 | zk-mixer | 10 | ⬜ |
| P11.2 | payment-channel | 11 | ⬜ |
| P11.4 | mini-rollup | 11 | ⬜ |
| P12 | ctf + audit | 12 | ⬜ |
| P14 | capstone | 14 | ⬜ |
