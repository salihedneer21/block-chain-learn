# Phase 14 — Capstone

> **Days 66–77** (7–14 days) · Prereqs: everything

## Purpose

Prove you're at a professional level by building one serious, portfolio-grade system the way
professionals do: design doc, threat model, tests, CI, observability, demo and write-up.

## Requirements (every option)

- [ ] **Design doc:** problem, architecture diagram, alternatives considered, tradeoffs, ADRs
- [ ] **Threat model** and security considerations; a self-audit with findings fixed
- [ ] **Tests:** unit + integration + property/fuzz; **GitHub Actions CI** from day one
- [ ] **Observability:** structured logs, metrics
- [ ] **Demo:** a recorded walkthrough or GIF; README with quickstart
- [ ] **Write-up:** a blog-style post (artifact): what you built, what was hard, what you learned
- [ ] Optional: deploy to a public testnet

## Options (pick one)

**A. minichain v2: a production-shaped L1 (Rust)**
BFT proof-of-stake (from P07.2) with validator-set changes and slashing; libp2p networking;
WASM smart contracts with gas; state sync and snapshots; a light client with state proofs;
explorer; load tests (TPS, latency percentiles) and chaos tests.

**B. Bitcoin wallet engine**
Descriptor-based; Taproot + MuSig2 multisig; PSBT; **BIP157/158 light-client sync over your own
P2P stack**; coin selection (branch-and-bound); RBF/CPFP fee bumping; ☆ silent-payments
receiving. CLI + a simple GUI, on signet.

**C. BTC ↔ XMR atomic swap prototype** (hardest)
Adaptor signatures + cross-curve DLEQ proofs; Bitcoin regtest ↔ Monero stagenet. Study
`xmr-btc-swap` first.

**D. A Solana DeFi protocol**
An on-chain order book or concentrated-liquidity AMM in Anchor with Token-2022 support; full
test suite; your own audit report; devnet deployment + frontend.

**E. ZK private payments**
A shielded pool on the EVM (Noir or Circom): deposits, private transfers with note commitments
and nullifiers, a relayer for withdrawals. *Or* a ZK light client that proves a Bitcoin
header chain's PoW inside a zkVM (SP1 / RISC Zero).

**F. Lightning product**
An LSP-style service or a Lightning-native app on LDK: channel management, BOLT11/12,
watchtower integration.

**G. Open-source contribution track**
Get merged PRs and/or substantive reviews in real projects (Bitcoin Core via the PR Review Club,
rust-bitcoin, BDK, LDK, Anchor, Agave, Monero), with a write-up for each contribution.

## Timeline

| Days | Work |
|---|---|
| 1 | Pick an option; design doc, ADRs, milestones; CI skeleton |
| 2–8 | Build in vertical slices, with tests and CI green every day |
| 9–10 | Threat model, self-audit, fuzzing, fixes |
| 11–12 | Docs, demo, write-up, retrospective |

## Graduation checklist: "hero"

- [ ] From memory, explain how a Bitcoin tx is built, signed, relayed, mined and validated, down to the bytes
- [ ] Build a node with P2P, consensus, mempool, storage and reorg handling
- [ ] Write, test and audit EVM and Solana programs
- [ ] Explain the cryptography behind Monero and Zcash; write a ZK circuit
- [ ] Judge any new chain's design and security in an hour
- [ ] **Retrospective:** re-read `journal/day-00-baseline.md` and write `journal/day-77-retrospective.md`
- [ ] This repo is public, organized and tells the story: it's your portfolio

## After hero: where pros go next

- **Bitcoin:** Chaincode Labs seminars and BOSS program, Summer of Bitcoin, regular Bitcoin Core PR review
- **Ethereum:** Ethereum Protocol Fellowship; client teams; research forums (ethresear.ch)
- **Solana:** Turbin3 cohorts, the SIMD process, Firedancer/Agave contributions
- **Monero/ZK:** Monero Research Lab and FCMP++ work; 0xPARC; ZK Hack
- **Security:** competitive audits (Code4rena, Sherlock, Cantina), Immunefi bounties
