# Phase 13 — The Wider Ecosystem & Advanced Topics

> **Days 64–65** · Prereqs: everything so far

## Why this matters

There are hundreds of chains, but they're built from a small set of choices. With one
framework, you should be able to read an unfamiliar chain's docs and judge its design,
security and tradeoffs **in about an hour**.

## The chain-anatomy framework

Fill this in for every chain you study:

| Dimension | Questions to answer |
|---|---|
| Sybil resistance | PoW, PoS, PoSpace, PoA? Who can join and at what cost? |
| Consensus & finality | Nakamoto, BFT, DAG? Probabilistic or deterministic? Time to finality? |
| Execution model | UTXO, EUTXO, accounts or objects? Sequential or parallel? Which VM? |
| State & storage | State commitment (trie, tree)? State growth and rent? Light-client proofs? |
| Networking | Gossip, DHT, leader forwarding? Mempool design? |
| Data availability | On-chain, blobs, DA sampling, external DA? |
| Economics | Issuance, fees, burn, staking yield, MEV handling |
| Governance & upgrades | Who decides? Hard/soft forks, on-chain votes, foundations? |
| Privacy | Transparent, optional or default privacy? |
| Decentralization | Node cost, client diversity, Nakamoto coefficient, validator concentration |

## Chains to analyze (one anatomy card each)

- **Cosmos:** CometBFT, Cosmos SDK app-chains, **IBC**, interchain security
- **Polkadot:** relay chain + parachains → agile coretime; BABE/GRANDPA; Polkadot SDK (Substrate); XCM
- **Avalanche:** the Snow consensus family; subnets → sovereign L1s; C-Chain EVM
- **Cardano:** **EUTXO**, Ouroboros Praos, Plutus/Aiken, Hydra
- **Sui & Aptos:** the **Move** language; object model vs global storage; Mysticeti / AptosBFT; **Block-STM** optimistic parallel execution
- **TON:** masterchain + workchains, sharding, the actor model
- **NEAR:** Nightshade sharding
- **Celestia:** modular DA, **data availability sampling**, namespaced Merkle trees
- **Storage networks:** IPFS (content addressing), Filecoin (proof of replication / spacetime), Arweave
- **Bitcoin family:** Litecoin (scrypt, MWEB), Bitcoin Cash, Dogecoin (merged mining)
- **Ethereum L2 stacks:** OP Stack, Arbitrum Nitro, ZK Stack, Starknet (Cairo)

## Cross-cutting advanced topics

1. **Mechanism design & tokenomics:** issuance vs security budget, staking yield, fee burns, MEV redistribution, liquid staking risks
2. **Governance:** BIP/EIP/SIMD processes and rough consensus; on-chain governors; Snapshot; governance attacks
3. **Oracles & real-world assets:** push vs pull oracles (Chainlink, Pyth); stablecoin designs and regulation (EU MiCA, US GENIUS Act); tokenized RWAs
4. **Identity:** DIDs, verifiable credentials, ENS, Sign-In with Ethereum (EIP-4361)
5. **Intents & chain abstraction:** solvers (UniswapX, CoW), cross-chain intents, account abstraction across chains
6. **Post-quantum threat:** Shor breaks ECDSA/Schnorr; Grover only weakens hashes; which coins have exposed public keys (P2PK, address reuse, Taproot key paths); NIST PQC standards (ML-DSA, SLH-DSA, ML-KEM); Bitcoin's BIP-360 proposal (check status)
7. **Infrastructure & ops:** archive vs full nodes, RPC scaling, indexers (The Graph, custom), monitoring (Prometheus/Grafana), validator key management (remote signers, slashing protection)
8. **Law & compliance awareness:** securities questions, sanctions (the Tornado Cash saga), travel rule, licensing. Know what you don't know

## Key terms

app-chain · IBC · parachain · coretime · EUTXO · Move · resource · object model · Block-STM ·
sharding · data availability sampling · modular blockchain · content addressing · merged mining ·
Nakamoto coefficient · tokenomics · governance attack · oracle · RWA · DID · intent · solver ·
post-quantum · ML-DSA · SLH-DSA · indexer · remote signer

## Projects

### ★ P13.1 Anatomy cards + comparison matrix
- Eight one-page cards (pick 8 of the chains above) in `notes/13-ecosystem/`
- **Ship:** a comparison matrix and diagram as an artifact (`artifacts/13-chain-anatomy.html`)

### ★ P13.2 Build one thing on a new stack (pick one)
- A **Move** module on Sui or Aptos (e.g. a coin with a capability-gated mint), *or*
- A **Cosmos SDK** chain (Ignite) with a custom module and an IBC transfer between two local chains

### ☆ P13.3 Prometheus + Grafana dashboards for your Bitcoin node and minichain
### ☆ P13.4 Post-quantum toy: Lamport one-time signatures → a Merkle signature scheme (XMSS-lite). What would Bitcoin need to adopt something like it?

## Read / watch

- Each chain's whitepaper and docs (Cosmos, Polkadot, Avalanche, Cardano, Sui, Aptos, Celestia)
- Vitalik's blog: *Endgame*; the *Possible futures of the Ethereum protocol* series (2024)
- a16z crypto and Paradigm research; L2BEAT; Messari overviews
- NIST post-quantum standards (FIPS 203/204/205)

## Checkpoint

1. Given an unfamiliar chain's docs, produce an anatomy card in 60 minutes.
2. Move's resources vs Solidity's balance mappings: what bug classes disappear?
3. Which designs reach finality fastest, and what do they give up for it?
4. How would a large quantum computer affect Bitcoin? Which coins are most exposed?

## Day plan

| Day | Ship |
|---|---|
| D64 | Framework + 4 anatomy cards; start P13.2 |
| D65 | 4 more cards + comparison artifact; finish P13.2, checkpoint |
