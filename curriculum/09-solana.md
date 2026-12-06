# Phase 09 — Solana

> **Days 44–49** · Prereqs: Phases 03 (Ed25519), 06–08 · Language: Rust + TypeScript

## Why this matters

Solana makes the opposite bet from Bitcoin and Ethereum: one global state, very fast leaders,
parallel execution and hardware-heavy validators. Its account model (stateless programs,
accounts declared up front) and its pipeline (no public mempool, QUIC, erasure-coded block
propagation) look nothing like anything you've built so far.

## Outcomes

- Explain Solana's pipeline from wallet to finalized block, and its consensus (Tower BFT → Alpenglow).
- Build and sign a Solana transaction byte by byte with no SDK.
- Write native and Anchor programs with PDAs and CPIs, test them, and ship a full-stack dApp.

## Topics

1. **Design philosophy:** single shard, scale with hardware, low latency. Tradeoffs: validator
   cost, the 2021–2022 outages and what fixed them
2. **Proof of History:** a sequential SHA-256 chain as a verifiable clock; ticks, entries, slots
   (~400 ms), epochs (432,000 slots); **why verification parallelizes and generation doesn't**;
   what PoH is *not* (it isn't consensus or Sybil resistance)
3. **Consensus & leaders:** the stake-weighted leader schedule (fixed per epoch); **Tower BFT**
   (votes as transactions, exponentially growing lockouts); commitment levels
   (processed / confirmed / finalized); **Alpenglow** (Votor voting + Rotor dissemination):
   what it replaces and why. Check what's live on mainnet today
4. **Network pipeline:** **Gulf Stream** (no public mempool: txs go to upcoming leaders); the
   **TPU over QUIC** with stake-weighted QoS; **Turbine** (shreds, Reed–Solomon erasure coding,
   fanout trees); repair; gossip (CRDS); banking stage and scheduler; Jito bundles (MEV on Solana)
5. **Runtime:** **Sealevel** parallel execution (txs declare read/write accounts, so
   non-conflicting txs run in parallel); SVM and sBPF bytecode; **compute units**; priority fees
   and **local fee markets**; rent and rent exemption; the **1232-byte tx limit** (IPv6 MTU
   minus headers); versioned txs and **address lookup tables**; durable nonces
6. **Accounts model:** every account has lamports, data, owner, executable, rent epoch.
   Programs are stateless and own their data accounts. System Program; signer/writable flags;
   **PDAs** (off-curve addresses from seeds + bump); **CPIs** (`invoke`, `invoke_signed`);
   realloc; closing accounts
7. **Tokens:** SPL Token (mints, token accounts, authorities), Associated Token Accounts,
   **Token-2022** extensions (transfer fees, transfer hooks, confidential transfers, metadata);
   NFTs (Metaplex Core; compressed NFTs via concurrent Merkle trees)
8. **Development:** native Rust programs (entrypoint, Borsh instruction data, manual
   validation); **Anchor** (`#[derive(Accounts)]` constraints, IDL, `#[account]`); Pinocchio
   (zero-copy, low compute units); testing with **LiteSVM**/Mollusk and `solana-test-validator`;
   clients with **@solana/kit** and the Anchor TS client; wallet adapter; Solana Playground
9. **Ecosystem & ops:** validator clients (**Agave** by Anza, **Firedancer**/Frankendancer by
   Jump, Jito-Solana); RPC providers; Geyser plugins; staking and delegation; the **SIMD**
   improvement process
10. **Security pitfalls** (deep dive in Phase 12): missing signer/owner checks, account
    substitution and type cosplay, arbitrary CPI, PDA bump canonicalization, reinitialization,
    revived closed accounts, duplicate mutable accounts, overflow

## Key terms

Proof of History · tick · entry · slot · epoch · leader schedule · Tower BFT · lockout ·
Alpenglow · Votor · Rotor · commitment level · Gulf Stream · TPU · QUIC · stake-weighted QoS ·
Turbine · shred · erasure coding · Sealevel · SVM · sBPF · compute unit · priority fee ·
local fee market · rent exemption · lamport · account · owner · program · PDA · bump · CPI ·
invoke_signed · address lookup table · versioned transaction · durable nonce · SPL Token ·
ATA · Token-2022 · Anchor · IDL · Agave · Firedancer · SIMD

## Projects

### ★ P09.1 `poh`: Proof of History in Rust
- Generator (SHA-256 chain, entries mixing in tx hashes) + **parallel verifier** (rayon)
- Benchmark hashes/s and the verification speedup per core
- **Ship:** an artifact explaining why verification parallelizes and generation can't

### ★ P09.2 A raw transaction with no SDK
- Build a legacy message by hand: header, compact-u16 arrays, **account ordering rules**, recent blockhash, compiled instructions; sign with Ed25519; send with raw JSON-RPC `sendTransaction` to `solana-test-validator`
- Also decode a real mainnet tx byte by byte

### ★ P09.3 Native program (no Anchor)
- A counter with PDA storage, Borsh instructions and manual account validation; LiteSVM tests, including negative cases

### ★ P09.4 Anchor escrow
- Alice offers token A for token B; a vault PDA holds the deposit; `make / take / refund` with CPIs to the Token program
- **Accept:** negative tests for wrong signer, wrong mint, double-take and refund-after-take all fail as expected

### ★ P09.5 Full-stack dApp
- React/Next.js + wallet adapter + @solana/kit (or the Anchor client) for the escrow on **devnet**

### ☆ P09.6 Token-2022 mint with transfer-fee + transfer-hook extensions
### ☆ P09.7 Sealevel scheduler sim: conflict graph → parallel lanes; measure throughput vs "hot account" contention
### ☆ P09.8 Turbine sim: shred → Reed–Solomon → fanout tree with packet loss → recovery
### ☆ P09.9 Indexer: stream your program's account updates (WebSocket/Geyser) into SQLite + an API

## Read / watch

- Solana whitepaper (Yakovenko, 2017): Proof of History
- solana.com/docs: core concepts (accounts, transactions, fees, programs, PDAs, CPIs)
- Anatoly Yakovenko's "8 innovations" blog series (PoH, Tower BFT, Turbine, Gulf Stream, Sealevel…)
- Anchor docs; Solana Cookbook; RareSkills Solana course
- Helius blog deep dives (Turbine, Sealevel, QUIC, priority fees, Alpenglow, Firedancer)
- Alpenglow whitepaper (Anza, 2025) and its SIMD
- `sealevel-attacks` repo (coral-xyz)

## Checkpoint

1. Why can PoH be verified in parallel but not generated in parallel?
2. Trace a tx from wallet to finalized: Gulf Stream, TPU/QUIC, banking stage, PoH entry, Turbine, votes.
3. Why must Solana txs list every account up front? What does that enable, and what does it cost?
4. What is a PDA, why is it off-curve, and how does a program "sign" for it?
5. Where does the 1232-byte limit come from, and how do lookup tables help?
6. Local fee markets vs Ethereum's global fee market: when does each work better?
7. Name 5 Solana-specific vulnerability classes and the Anchor constraint that prevents each.

## Day plan

| Day | Focus | Ship |
|---|---|---|
| D44 | Architecture, PoH, leaders, Tower BFT / Alpenglow | P09.1 |
| D45 | Network pipeline, tx format | P09.2 |
| D46 | Accounts, PDAs, CPIs | P09.3 |
| D47 | Anchor | P09.4 |
| D48 | Tokens, frontend | P09.5 |
| D49 | Security pitfalls, ecosystem, stretch | checkpoint |
