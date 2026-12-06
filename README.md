# Blockchain: Zero → Hero

A project-driven path from zero to advanced blockchain engineering. It covers networking,
applied cryptography, Bitcoin down to the byte, building a blockchain from scratch,
consensus, Ethereum/EVM, Solana, Monero and zero-knowledge proofs, Lightning and rollups,
and security auditing.

**Rule #1: we build everything we learn, and everything lands in this repo.**
Rule #2: primary sources and official test vectors beat summaries, including AI summaries.

## The map

| Days | Phase | Theme | Headline project |
|---|---|---|---|
| 0 | [00](curriculum/00-setup.md) | Setup & learning system | Toolchain, journal, verified Bitcoin Core download |
| 1–3 | [01](curriculum/01-foundations.md) | Bytes, encodings, math | `bytekit`, Merkle trees, finite fields |
| 4–8 | [02](curriculum/02-networking.md) | Networking & P2P | Bitcoin-style framed protocol, gossip sim, Kademlia DHT |
| 9–14 | [03](curriculum/03-cryptography.md) | Applied cryptography | SHA-256, secp256k1, ECDSA, Schnorr, HD wallet, all from scratch |
| 15–17 | [04](curriculum/04-bitcoin-fundamentals.md) | How Bitcoin works | Whitepaper deep-read, 3-node regtest lab, explorer CLI |
| 18–25 | [05](curriculum/05-bitcoin-from-scratch.md) | Bitcoin from scratch | Your own library signs SegWit + Taproot txs; P2P SPV client |
| 26–33 | [06](curriculum/06-build-a-blockchain.md) | Build a blockchain | `minichain`: a full node in Rust on a 5-node Docker testnet |
| 34–37 | [07](curriculum/07-consensus.md) | Consensus & distributed systems | Raft, a BFT engine for minichain, selfish-mining sim |
| 38–43 | [08](curriculum/08-ethereum-evm.md) | Ethereum & the EVM | RLP + Merkle Patricia Trie, tiny EVM, AMM DEX |
| 44–49 | [09](curriculum/09-solana.md) | Solana | Proof of History in Rust, raw tx by hand, Anchor escrow dApp |
| 50–55 | [10](curriculum/10-privacy-monero-zk.md) | Privacy: Monero & ZK | Stealth addresses, ring signatures, toy RingCT, ZK circuit |
| 56–59 | [11](curriculum/11-scaling-l2.md) | Lightning, rollups, bridges | Payment channel from scratch, HTLC swap, mini rollup |
| 60–63 | [12](curriculum/12-security.md) | Security & auditing | CTF writeups, audit report, attacks on your own chain |
| 64–65 | [13](curriculum/13-ecosystem.md) | The wider ecosystem | Chain "anatomy cards" + one Move or Cosmos build |
| 66–77 | [14](curriculum/14-capstone.md) | Capstone | One portfolio-grade system |

```
Foundations ──► Networking ──► Cryptography ──► Bitcoin ──► Bitcoin from scratch
                                                                   │
            ┌──────────────────────────────────────────────────────┘
            ▼
     Build a blockchain ──► Consensus ──► Ethereum ──► Solana ──► Monero & ZK
                                                                   │
            ┌──────────────────────────────────────────────────────┘
            ▼
   L2s & bridges ──► Security ──► Ecosystem ──► Capstone
```

## Pace (honest version)

- **Standard:** 6 days/week, 5–7 focused hours/day, about 13 weeks.
- **Intense:** 7 days/week, about 8 h/day, compressing Phases 01, 04, 13 and the capstone.
  That's about 8–9 weeks.
- "A few days" won't reach this depth. Understanding comes from building, and building takes time.

Each phase marks projects **★ core** (required) or **☆ stretch** (do them if you're ahead, or come back later).

## How to use this repo

1. Read [docs/LEARNING-METHOD.md](docs/LEARNING-METHOD.md) once. It's the daily loop and the AI prompt playbook.
2. Every day: open the current phase file in `curriculum/`, follow its day plan, build, then journal and push.
3. Track progress in [docs/PROGRESS.md](docs/PROGRESS.md). Add terms to [docs/GLOSSARY.md](docs/GLOSSARY.md) in your own words.
4. Close each phase with its **checkpoint**: answer the questions from memory, out loud or in writing.

## Repo layout

```
curriculum/   the plan: one file per phase (topics, projects, reading, checkpoints)
docs/         learning method, progress tracker, glossary, resource library
projects/     all code: pNN-name/ folders with their own README, src, tests
notes/        your concept notes, one folder per phase (written in your own words)
artifacts/    diagrams, visual explainers, write-ups, captures (.pcapng), screenshots
journal/      daily log: YYYY-MM-DD.md (copy journal/TEMPLATE.md)
```

## Languages

| Language | Where | Why |
|---|---|---|
| Python 3.12+ | Phases 01–05, scripts, sims | Fastest path to byte-level clarity; huge crypto/Bitcoin test-vector ecosystem |
| Rust | Phase 06 onward, Solana | Production chains are built with it (Solana, Reth, Lighthouse, LDK, BDK, Monero's FCMP++ work) |
| Solidity | Phases 08, 12 | The EVM's lingua franca |
| TypeScript | Frontends and clients | Wallet integrations, @solana/kit, viem |
| Circom / Noir | Phase 10 | ZK circuits |

Rust starts as a **side track on Day 1** (45 min/day: Rustlings + The Rust Book), so you're ready for Phase 06.

## Safety rules (non-negotiable)

- Learn on **regtest / signet / testnet4 / devnet / stagenet / anvil** only. No mainnet funds.
- **Never** paste a real seed phrase or private key anywhere, including an AI chat.
- From-scratch crypto code is for learning. Never use it to protect real value.
- Never commit secrets: `.env`, wallet files and keys are in `.gitignore`.
