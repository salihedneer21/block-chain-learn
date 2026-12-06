# Phase 07 — Consensus & Distributed Systems

> **Days 34–37** · Prereqs: Phase 06 (you'll plug BFT into minichain)

## Why this matters

Consensus is the core idea: how mutually distrusting machines agree on one history. Every
chain picks a point in a design space with hard limits (FLP, `3f+1`, CAP). Once you know the
space, you can judge any chain's claims about finality, safety and throughput.

## Outcomes

- Prove the classic bounds and explain what each protocol gives up.
- Implement Raft and a Tendermint-style BFT protocol; swap BFT proof-of-stake into minichain.
- Analyze Nakamoto consensus quantitatively (selfish mining, fork rates).

## Topics

1. **Foundations:** system models (synchronous, asynchronous, **partially synchronous**/GST);
   failure models (crash, omission, **Byzantine**); **safety vs liveness**; **FLP impossibility**;
   CAP/PACELC; the Byzantine Generals and **`n ≥ 3f+1`**; quorum intersection; state machine
   replication; Lamport and vector clocks; why timestamps are hard
2. **Crash fault tolerance:** Paxos (concept); **Raft** (leader election, log replication, the
   safety argument, membership changes)
3. **Classic BFT:** **PBFT** (pre-prepare/prepare/commit, view change, O(n²) messages);
   **Tendermint/CometBFT** (propose/prevote/precommit, locking, instant finality);
   **HotStuff** (linear view change, pipelining → DiemBFT, Aptos); **Streamlet** (the simplest
   one to teach and implement)
4. **Nakamoto consensus:** longest/most-work chain, probabilistic finality, honest-majority
   assumption; the Backbone analysis (common prefix, chain quality, chain growth); **selfish
   mining** (Eyal–Sirer; γ = network advantage); GHOST and uncles; the security-vs-latency tradeoff
5. **Proof of stake:** stake as Sybil resistance; validator sets; **nothing-at-stake**;
   **long-range attacks** and **weak subjectivity**; **slashing**; randomness (RANDAO, VRFs);
   **Ethereum Gasper** = LMD-GHOST fork choice + **Casper FFG** finality (justified/finalized
   checkpoints, 2/3 supermajority links, inactivity leak); single-slot-finality research;
   Cardano **Ouroboros** (VRF leader election); **Solana**: stake-weighted leader schedule +
   **Tower BFT**, with PoH as a clock, and the **Alpenglow** redesign (Votor/Rotor; check
   rollout status); liquid staking and delegation risks
6. **DAG-based & modern BFT:** Narwhal (DAG mempool) + Bullshark/Tusk; Mysticeti (Sui);
   Avalanche's Snow protocols (repeated random sampling)
7. **Other Sybil resistance:** proof of space/time (Chia), PoA, delegated PoS; PoW variants:
   SHA-256d, Ethash (memory-hard), **RandomX** (Monero; CPU-oriented), Equihash (Zcash)
8. **Finality & accountability:** probabilistic vs economic vs deterministic finality;
   accountable safety (who to slash); a first look at data availability
9. **Randomness beacons:** RANDAO, VRFs, VDFs, threshold BLS (drand)

## Key terms

synchrony · partial synchrony · GST · crash fault · Byzantine fault · safety · liveness · FLP ·
CAP · quorum · state machine replication · leader election · view change · PBFT · Tendermint ·
HotStuff · Streamlet · finality · probabilistic finality · common prefix · selfish mining ·
GHOST · proof of stake · validator · slashing · equivocation · nothing-at-stake ·
long-range attack · weak subjectivity · LMD-GHOST · Casper FFG · checkpoint · justification ·
inactivity leak · VRF · RANDAO · Tower BFT · Alpenglow · DAG consensus · Snow · accountable safety

## Projects

### ★ P07.1 Raft (Rust)
- Leader election, log replication, persistence; a **deterministic network simulator** (drop, delay, reorder, partition)
- **Accept:** linearizability checks pass across 1,000 randomized fault schedules. The raft.github.io visualization scenarios behave the same way

### ★ P07.2 BFT proof-of-stake for minichain
- Implement Streamlet first (a warm-up), then **Tendermint-style** consensus with 4 validators (f = 1): signed votes, locking rules, timeouts, round changes
- Plug it in through the `Consensus` trait from Phase 06
- Add **stake-weighted voting** and **slashing for equivocation** (submit double-sign evidence in a tx)
- **Accept:** instant finality; liveness with 1 crashed node; safety with 1 Byzantine node that double-votes (it gets slashed)

### ★ P07.3 Selfish-mining simulator
- Reproduce Eyal–Sirer revenue curves for α ∈ [0, 0.5] and γ ∈ {0, 0.5, 1}, and find the profitability threshold
- **Ship:** plot + explanation artifact

### ☆ P07.4 Fork-rate Monte Carlo: block interval × propagation delay → stale rate. Explain why 10 min worked for Bitcoin
### ☆ P07.5 Gasper toy: LMD-GHOST + FFG checkpoints; show finalization and a slashable surround vote

## Read / watch

- Lamport, Shostak, Pease, *The Byzantine Generals Problem* (1982); FLP (1985), via an intuition-level summary
- Ongaro & Ousterhout, *In Search of an Understandable Consensus Algorithm* (Raft) + raft.github.io; optional: MIT 6.5840 Raft labs
- Castro & Liskov, *PBFT* (1999); Buchman, Kwon, Milosevic, *The latest gossip on BFT consensus* (Tendermint, 2018); Yin et al., *HotStuff* (2019); Chan & Shi, *Streamlet* (2020)
- Eyal & Sirer, *Majority is not Enough* (2014); Garay, Kiayias, Leonardos, *The Bitcoin Backbone Protocol*
- Buterin et al., *Combining GHOST and Casper* (2020); Ben Edgington, *Upgrading Ethereum* (annotated consensus spec)
- **Tim Roughgarden, *Foundations of Blockchains* lectures (YouTube): core viewing**
- Elaine Shi, *Foundations of Distributed Consensus and Blockchains* (free book)
- Kleppmann, *Designing Data-Intensive Applications*, ch. 5, 8, 9

## Checkpoint

1. Prove `n ≥ 3f+1` for BFT using quorum intersection.
2. Under a network partition, which property does Nakamoto consensus give up? Which does Tendermint give up?
3. What does FLP say, and how do real protocols get around it?
4. Explain nothing-at-stake and long-range attacks, and how slashing and weak subjectivity answer them.
5. Why does selfish mining pay off, and what is γ?
6. How does Gasper combine a fork-choice rule with a finality gadget?
7. Is Proof of History a consensus protocol? If not, what is it?

## Day plan

| Day | Focus | Ship |
|---|---|---|
| D34 | Foundations, Raft | P07.1 |
| D35 | PBFT, Tendermint, HotStuff, Streamlet | P07.2 (Streamlet) |
| D36 | Nakamoto analysis, selfish mining | P07.3, P07.2 (Tendermint) |
| D37 | PoS, Gasper, Ouroboros, Solana, DAG BFT | P07.2 (stake + slashing), checkpoint |
