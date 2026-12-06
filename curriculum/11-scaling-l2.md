# Phase 11 — Scaling: Lightning, Rollups & Bridges

> **Days 56–59** · Prereqs: Phases 05 (timelocks, HTLCs, Taproot), 08, 10 (ZK basics)

## Why this matters

Base layers are deliberately slow and expensive, because that's what keeps them decentralized.
Real throughput comes from layers on top: payment channels (Lightning), rollups (Ethereum's
scaling strategy) and bridges that connect everything. Bridges are also where billions have
been stolen.

## Outcomes

- Explain exactly how Lightning keeps channel partners honest (revocation, penalties, timelocks).
- Build a payment channel and an HTLC atomic swap from scratch.
- Compare optimistic and ZK rollups and analyze any bridge's trust model.

## Topics

1. **Framing:** the scalability trilemma; what "inherits L1 security" really means; exit
   guarantees; data availability as the real bottleneck
2. **Payment channels:** unidirectional → bidirectional; 2-of-2 funding output; **commitment
   transactions**; **revocation secrets** and **penalty transactions**; `to_self_delay` (CSV);
   HTLCs for multi-hop payments; anchor outputs; cooperative vs force close; **watchtowers**
3. **Lightning Network:** BOLT specs (2 channel lifecycle, 3 tx formats, 4 **Sphinx onion
   routing**, 7 gossip, 11 invoices, 12 **offers**); pathfinding and reliability (probabilistic,
   multi-part payments); liquidity, LSPs, splicing, dual-funded channels; Taproot channels;
   PTLCs; **LN-Symmetry/eltoo** (needs `SIGHASH_ANYPREVOUT`); attacks (channel jamming,
   replacement cycling, time dilation); implementations (LND, Core Lightning, Eclair, LDK)
4. **Other Bitcoin layers & proposals:** statechains; **Ark**; Chaumian ecash (**Cashu**,
   **Fedimint**); sidechains (Liquid federation; drivechains BIP300/301); **BitVM** (optimistic
   verification on Bitcoin); covenant proposals (**CTV** BIP119, **APO** BIP118, **OP_CAT** BIP347,
   CSFS) and what each would enable (vaults, congestion control, eltoo)
5. **Rollups:** **optimistic** (fraud proofs, challenge windows, interactive bisection;
   Arbitrum BoLD, OP Stack fault proofs) vs **ZK** (validity proofs; zkEVM types 1–4);
   sequencers (centralized, shared, **based**), forced inclusion and escape hatches; DA:
   calldata → **blobs** → **PeerDAS** → danksharding; alt-DA (Celestia, EigenDA); validiums;
   the **L2BEAT stages** framework
6. **Bridges & interoperability:** lock-and-mint, burn-and-mint, liquidity networks,
   **light-client bridges**, IBC (Cosmos), messaging protocols; trust models; hacks and their root
   causes (**Ronin** 2022: compromised validator keys; **Wormhole** 2022: signature-verification
   bypass; **Nomad** 2022: bad initialization → anyone could replay); **HTLC atomic swaps**
7. **History & variants:** state channels, Plasma (why it stalled), app-specific rollups

## Key terms

trilemma · payment channel · funding transaction · commitment transaction · revocation key ·
penalty transaction · to_self_delay · HTLC · force close · watchtower · BOLT · Sphinx · onion
routing · invoice · BOLT12 offer · MPP · LSP · splicing · PTLC · eltoo · ANYPREVOUT · channel
jamming · replacement cycling · statechain · Ark · ecash · Fedimint · Cashu · sidechain ·
drivechain · BitVM · covenant · CTV · OP_CAT · rollup · optimistic rollup · fraud proof ·
challenge period · bisection · ZK rollup · validity proof · zkEVM · sequencer · based rollup ·
forced inclusion · data availability · blob · PeerDAS · validium · bridge · light-client
bridge · IBC · atomic swap

## Projects

### ★ P11.1 Lightning lab
- Polar (or Docker LND/CLN) with 4 nodes on regtest: open channels, route a multi-hop payment, **decode a BOLT11 invoice by hand**
- Force-close and watch the CSV delay and the sweep; decode the commitment tx with your Phase 05 tools

### ★ P11.2 A payment channel from scratch (`pybtc`, regtest)
- 2-of-2 P2WSH funding → off-chain commitment updates with **revocation keys** → cooperative close
- **Cheat:** broadcast an old state, then publish the **penalty tx** that takes everything

### ★ P11.3 HTLC atomic swap
- Bitcoin regtest ↔ minichain (add hashlock + timelock support to your chain) *or* ↔ an EVM HTLC contract on anvil
- Demonstrate both the claim path and the refund path

### ★ P11.4 Mini optimistic rollup
- An off-chain sequencer batches txs and posts batch data + state roots to an L1 contract (anvil)
- A verifier recomputes the batch and submits a **single-step fraud proof** inside the challenge window; the sequencer's bond is slashed

### ☆ P11.5 Interactive bisection fraud-proof game over an execution trace
### ☆ P11.6 A Lightning app with LDK or LND's gRPC (e.g. a paywall)
### ☆ P11.7 Toy Cashu-style ecash mint with blind signatures

## Read / watch

- *Mastering the Lightning Network* (Antonopoulos, Osuntokun, Pickhardt)
- BOLT specs (github.com/lightning/bolts); Poon & Dryja, *The Bitcoin Lightning Network* (2016)
- Bitcoin Optech topics: covenants, eltoo, PTLCs, splicing, channel jamming, replacement cycling
- Vitalik: *An Incomplete Guide to Rollups*; *Different types of layer 2s*
- L2BEAT (risk analysis, stages); Arbitrum BoLD and OP Stack fault-proof docs
- Robin Linus, *BitVM* whitepaper (2023)
- rekt.news bridge post-mortems (Ronin, Wormhole, Nomad)

## Checkpoint

1. What stops your channel partner from broadcasting an old state? Walk through revocation.
2. Why must HTLC timelocks decrease along a route?
3. Optimistic vs ZK rollups: who must stay online, how long do withdrawals take, what's trusted?
4. Why is data availability, not computation, the rollup bottleneck?
5. Classify three bridge designs by trust model; explain one major hack's root cause.
6. What would CTV or APO enable for Bitcoin layer 2s?

## Day plan

| Day | Focus | Ship |
|---|---|---|
| D56 | Channel theory, Lightning | P11.1 |
| D57 | Revocation, penalties | P11.2 |
| D58 | HTLC swaps, Bitcoin L2 landscape | P11.3 |
| D59 | Rollups, DA, bridges | P11.4, checkpoint |
