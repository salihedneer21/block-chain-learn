# Phase 08 — Ethereum & the EVM

> **Days 38–43** · Prereqs: Phases 03, 06, 07

## Why this matters

Ethereum turned blockchains into general-purpose computers: a global state machine with
programmable money. DeFi, NFTs, rollups and account abstraction are all built on the EVM.
You'll learn it from below (RLP, tries, opcodes, gas) and from above (Solidity, DeFi, MEV).

## Outcomes

- Encode and prove Ethereum state with RLP and Merkle Patricia Tries.
- Run real contract bytecode on an EVM interpreter you wrote.
- Write, fuzz-test and deploy Solidity, including an AMM you can explain mathematically.

## Topics

1. **Architecture:** world state; accounts (EOA vs contract: nonce, balance, storageRoot,
   codeHash); account model vs UTXO; the execution/consensus layer split (Engine API); client
   diversity (Geth, Nethermind, Besu, Erigon, Reth | Prysm, Lighthouse, Teku, Nimbus, Lodestar, Grandine)
2. **Encoding & data structures:** **RLP**; the **Merkle Patricia Trie** (branch/extension/leaf
   nodes, hex-prefix encoding); state, storage, transaction and receipt tries; logs and bloom
   filters; **SSZ** and merkleization (consensus layer); Verkle/binary trees and statelessness (future)
3. **Transactions:** legacy + **EIP-155** replay protection; EIP-2718 typed envelopes; EIP-2930
   access lists; **EIP-1559** (base-fee burn, priority fee, elastic blocks); **EIP-4844** blob
   transactions (KZG commitments, the blob gas market); **EIP-7702** (EOAs delegating to code).
   Signing: secp256k1 `v,r,s`; address = last 20 bytes of `keccak256(pubkey)`
4. **The EVM:** 256-bit stack machine; memory, storage, calldata, returndata, transient storage
   (EIP-1153); gas, warm/cold access (EIP-2929), refunds; `CALL / DELEGATECALL / STATICCALL`;
   `CREATE / CREATE2`; precompiles; revert semantics; the 63/64 gas rule; contract size limit
5. **Solidity:** types; **storage layout** and packing; mapping slots (`keccak256(key ‖ slot)`);
   events and custom errors; modifiers, inheritance, interfaces, libraries; `receive`/`fallback`;
   **ABI encoding** (selectors, dynamic types); Yul/inline assembly basics; awareness of Vyper
6. **Standards & patterns:** ERC-20, ERC-721, ERC-1155, ERC-4626 vaults; **EIP-712** typed
   signatures and ERC-2612 permit; **proxies** (transparent, UUPS, beacon; ERC-1967 slots and
   storage collisions); **ERC-4337** account abstraction (UserOps, bundlers, EntryPoint,
   paymasters); Safe multisig
7. **Tooling:** **Foundry** (`forge test/fuzz/invariant`, `cast`, `anvil`, `chisel`); viem;
   OpenZeppelin Contracts; Etherscan verification; tracing with `cast run`
8. **DeFi primitives:** AMMs (constant product `x·y = k`, price impact, slippage, LP shares,
   impermanent loss; Uniswap v3 concentrated liquidity and ticks; v4 hooks); lending
   (collateral factors, liquidations, utilization curves); stablecoins (fiat-backed, crypto-backed,
   algorithmic failure: Terra/UST); oracles (Chainlink, TWAPs and manipulation); flash loans;
   liquid staking and restaking
9. **MEV & block building:** searchers, sandwiches, back-runs, liquidations; proposer-builder
   separation, MEV-Boost relays, builders; ePBS; private order flow; censorship concerns
10. **Consensus layer (links to Phase 07):** beacon chain, validators (32 ETH minimum, max
    effective balance 2048 since EIP-7251), 12 s slots, 32-slot epochs, attestations,
    committees, sync committees, withdrawals
11. **Roadmap preview:** rollup-centric scaling, blobs → PeerDAS → full danksharding

## Key terms

world state · EOA · contract account · nonce · RLP · Merkle Patricia Trie · SSZ · receipt ·
log · EIP-155 · EIP-1559 · base fee · priority fee · blob · KZG · EIP-7702 · gas · opcode ·
storage slot · calldata · DELEGATECALL · CREATE2 · precompile · ABI · function selector ·
ERC-20 · ERC-4626 · EIP-712 · permit · proxy · UUPS · ERC-4337 · UserOperation · bundler ·
paymaster · AMM · constant product · slippage · impermanent loss · oracle · TWAP ·
flash loan · MEV · PBS · builder · relay · attestation · epoch · slot

## Projects

### ★ P08.1 `rlp-mpt` (Python)
- RLP encode/decode; Merkle Patricia Trie insert/get/root
- **Accept:** passes the `ethereum/tests` RLP and trie vectors; recompute a real block's `transactionsRoot` from RPC data

### ★ P08.2 `tiny-evm` (Rust or Python)
- About 60 opcodes: arithmetic, comparison, bitwise, PUSH/DUP/SWAP, MLOAD/MSTORE, SLOAD/SSTORE, JUMP/JUMPI/JUMPDEST, CALLDATALOAD, RETURN/REVERT, LOG; gas accounting
- **Accept:** passes the *EVM From Scratch* challenge test suite; runs solc-compiled bytecode of a simple contract with the same result as `cast run`/evm.codes

### ★ P08.3 ERC-20 from scratch + Foundry testing
- No OpenZeppelin; unit, **fuzz** and **invariant** tests (`totalSupply == Σ balances`); then diff your design against OZ's

### ★ P08.4 `mini-amm`: constant-product DEX
- Pair + router + LP tokens, 0.3% fee, TWAP oracle; invariant test: `k` never decreases
- Deploy to Sepolia; a minimal viem frontend that quotes and swaps

### ★ P08.5 Raw EIP-1559 transaction by hand
- Your own RLP + secp256k1 (P03) → sign → send to `anvil` → confirm with `cast tx`

### ☆ P08.6 UUPS proxy: reproduce a storage-collision bug, then fix it
### ☆ P08.7 ERC-4337 smart account with session keys, *or* an EIP-7702 delegation demo
### ☆ P08.8 Run an execution + consensus client pair (or a Kurtosis local devnet); watch attestations
### ☆ P08.9 Flash-loan arbitrage between two pools on a mainnet fork (`anvil --fork-url`)

## Read / watch

- ethereum.org developer docs; *Mastering Ethereum* (Antonopoulos & Wood); yellow paper (selected sections)
- evm.codes (opcodes + gas playground); the *EVM From Scratch* challenge (w1nt3r-eth)
- Solidity docs, *Solidity by Example*, the Foundry book
- Cyfrin Updraft (free): Solidity, Foundry, advanced Foundry
- Uniswap v2 + v3 whitepapers; Jeiwan's *Uniswap V3 Development Book*
- EIPs **155, 712, 1153, 1559, 1967, 2718, 2929, 2930, 4337, 4844, 7702**
- Ben Edgington, *Upgrading Ethereum*; Flashbots docs (MEV)

## Checkpoint

1. Compute the storage slot of `balances[addr]` for a mapping declared at slot 3.
2. `CALL` vs `DELEGATECALL`: whose storage, `msg.sender` and `msg.value` apply in each?
3. Why does EIP-1559 burn the base fee? What changed for users and for block producers?
4. Derive the swap output formula with a 0.3% fee. Why does `k` grow over time?
5. How would a light client prove an account's balance against a block's `stateRoot`?
6. What is MEV, and how does PBS try to contain it?
7. Blobs vs calldata: what's different about cost and retention?

## Day plan

| Day | Focus | Ship |
|---|---|---|
| D38 | Architecture, RLP, MPT | P08.1 |
| D39 | EVM internals | P08.2 |
| D40 | Solidity + Foundry | P08.3, P08.5 |
| D41 | DeFi primitives | P08.4 contracts |
| D42 | Proxies, account abstraction, MEV, consensus layer | P08.4 frontend + deploy |
| D43 | Buffer / stretch | checkpoint |
