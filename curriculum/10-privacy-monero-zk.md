# Phase 10 — Privacy: Monero, Zcash & Zero-Knowledge Proofs

> **Days 50–55** · Prereqs: Phase 03 (Ed25519, Pedersen, Schnorr), Phase 05

## Why this matters

Bitcoin is pseudonymous, not anonymous: chain analysis firms deanonymize users every day.
Privacy coins and zero-knowledge proofs are where the most advanced applied cryptography in
the industry lives. ZK also powers rollups, private identity and verifiable computation.

## Outcomes

- Explain and implement Monero's building blocks: stealth addresses, ring signatures with key images, RingCT.
- Compare privacy models (rings, shielded pools, CoinJoin) by anonymity set and trust assumptions.
- Understand how a SNARK works from circuit to proof, and write a working ZK circuit with an on-chain verifier.

## Topics

1. **Privacy on transparent chains:** chain-analysis heuristics (common-input ownership, change
   detection, address reuse, round amounts, timing, wallet fingerprints); network-level
   deanonymization; CoinJoin (WabiSabi, JoinMarket); PayJoin (BIP78/77); **silent payments** (BIP352)
2. **Monero foundations:** CryptoNote heritage (2013); Ed25519 recap; **private spend key +
   private view key**; standard, sub- and integrated addresses
3. **Stealth addresses:** one-time output keys `P = Hs(r·A)·G + B`, tx pubkey `R = r·G`;
   scanning with the view key; view tags; view-only wallets and audits
4. **Ring signatures:** Schnorr → SAG → **LSAG** → MLSAG → **CLSAG**; **key images**
   `I = x·Hp(P)` (linkable, so double spends are detected); decoy selection (gamma distribution
   over output age); ring size 16; known weaknesses (EAE/poisoned outputs, timing analysis, the
   2017 cofactor key-image bug)
5. **RingCT:** **Pedersen commitments** `C = a·G + b·H` hide amounts; balance proof via
   pseudo-output commitments (inputs − outputs − fee·H = 0); **range proofs** (Borromean →
   **Bulletproofs** → **Bulletproofs+**) and why they're required (negative amounts would
   print money)
6. **Network & PoW:** Dandelion++, Tor/I2P; **RandomX** (random-program PoW tuned for CPUs);
   **tail emission** (0.6 XMR/block forever); dynamic block size with a penalty; 2-min blocks;
   10-block lock
7. **Monero's future:** **FCMP++** (full-chain membership proofs: the anonymity set becomes
   *every* output, replacing rings) and the **Carrot** addressing scheme; the Seraphis/Jamtis
   research history. Check the upgrade's current status
8. **BTC ↔ XMR atomic swaps:** adaptor signatures + cross-curve DLEQ proofs (secp256k1 ↔ ed25519); the COMIT `xmr-btc-swap` protocol
9. **Zcash:** shielded pools (Sprout → Sapling → **Orchard**); notes, **note commitments**,
   commitment trees, **nullifiers**; viewing keys; trusted setups (Powers of Tau) vs
   **Halo 2** (no trusted setup); unified addresses
10. **ZK fundamentals:** interactive proofs; completeness, soundness, zero-knowledge; sigma
    protocols (Schnorr identification); **Fiat–Shamir**; arithmetic circuits → **R1CS** → **QAP**;
    polynomial commitments (KZG, FRI, IPA); **Groth16 vs PLONK vs STARKs** (setup, proof size,
    verifier cost, post-quantum); recursion and folding (Nova); zkVMs (RISC Zero, SP1); uses:
    zk-rollups, private payments, identity
11. **Other designs:** Mimblewimble (Grin, Litecoin MWEB); Tornado Cash (mechanism, sanctions
    and court rulings); Aztec, Penumbra; regulatory reality (exchange delistings)

## Key terms

pseudonymity · anonymity set · chain analysis · common-input heuristic · CoinJoin · PayJoin ·
silent payments · CryptoNote · view key · spend key · subaddress · stealth address ·
one-time address · view tag · ring signature · LSAG · CLSAG · key image · decoy · RingCT ·
Pedersen commitment · range proof · Bulletproofs+ · Dandelion++ · RandomX · tail emission ·
FCMP++ · Carrot · adaptor signature · DLEQ proof · shielded pool · note · nullifier ·
commitment tree · trusted setup · zero-knowledge · soundness · Fiat–Shamir · arithmetic circuit ·
R1CS · QAP · polynomial commitment · KZG · FRI · Groth16 · PLONK · STARK · recursion · zkVM

## Projects

### ★ P10.1 Monero stagenet lab
- `monerod --stagenet`, `monero-wallet-cli`/`monero-wallet-rpc`: receive, send, build a **view-only wallet**
- Decode a tx (`get_transactions` with `decode_as_json`): ring members, key images, output keys, commitments

### ★ P10.2 Stealth addresses from scratch (Ed25519 math)
- Keys → one-time outputs to a recipient → scan with the view key → derive the one-time spend key → subaddresses

### ★ P10.3 Ring signatures with key images
- SAG → **LSAG**; show that signatures verify, the signer is indistinguishable within the ring, and two spends of the same key give the **same key image**
- ☆ Upgrade to CLSAG

### ★ P10.4 Toy RingCT
- Pedersen-committed amounts; balance check with pseudo-outputs; a naive bit-decomposition range proof
- Then read the Bulletproofs overview (☆ implement the inner-product argument)

### ★ P10.5 A ZK circuit with an on-chain verifier
- Circom + snarkjs (Groth16) or Noir: prove **Merkle membership + nullifier** without revealing the leaf
- A minimal private-withdrawal contract that verifies proofs on `anvil` (educational only)

### ☆ P10.6 Chain-analysis notebook: cluster Bitcoin addresses with heuristics, then show CoinJoin breaking them
### ☆ P10.7 Schnorr adaptor signatures + a written walkthrough of the xmr-btc-swap protocol
### ☆ P10.8 Toy SNARK pipeline: `x³ + x + 5 = 35` → R1CS → QAP → check the divisibility (Vitalik's example)

## Read / watch

- ***Zero to Monero* 2nd ed. (koe, Alonso, Noether): core reading, ch. 1–7**
- *Mastering Monero* (SerHack): an accessible first pass
- CryptoNote v2 whitepaper; Monero docs and Moneropedia; Monero Research Lab papers
- Bünz et al., *Bulletproofs* (2018): overview sections; the FCMP++ and Carrot specs (status)
- Zcash protocol spec (selected sections) and Zcash docs
- Justin Thaler, *Proofs, Arguments, and Zero-Knowledge* (free), ch. 1–4
- Vitalik: *QAP: from Zero to Hero*, *zk-SNARKs: Under the Hood*, *STARKs* parts 1–3
- RareSkills ZK Book; Berkeley ZK MOOC; Circom, snarkjs and Noir docs
- Meiklejohn et al., *A Fistful of Bitcoins* (2013); Möser et al., *An Empirical Analysis of Traceability in the Monero Blockchain* (2018)

## Checkpoint

1. Derive how a recipient finds their output in a Monero tx using only the view key.
2. The signer is hidden in a ring, so why can't an output be spent twice?
3. How do Pedersen commitments prove inputs = outputs + fee without revealing amounts? Why are range proofs necessary?
4. What ring-signature weaknesses does FCMP++ address?
5. Compare Monero and Zcash: anonymity set, trusted setup, privacy by default vs opt-in.
6. What are R1CS and QAP, and what exactly does a SNARK prove?
7. How does a Zcash nullifier play the same role as a Monero key image?

## Day plan

| Day | Focus | Ship |
|---|---|---|
| D50 | Transparent-chain privacy, Monero setup | P10.1 |
| D51 | Stealth addresses | P10.2 |
| D52 | Ring signatures, key images | P10.3 |
| D53 | RingCT, range proofs, FCMP++/RandomX/Dandelion++ reading | P10.4 |
| D54 | ZK fundamentals, R1CS/QAP | P10.8 ☆ or reading |
| D55 | Circuits + verifier | P10.5, checkpoint |
