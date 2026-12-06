# Phase 12 — Security, Attacks & Auditing

> **Days 60–63** · Prereqs: Phases 03, 05–09

## Why this matters

In this field, bugs are final: there's no chargeback for a drained contract or a reorged
deposit. A "pro" can think like an attacker at every layer (cryptography, network,
consensus, node implementation, contracts, wallets and humans) and write a professional audit.

## Outcomes

- Exploit and fix the major vulnerability classes on EVM and Solana.
- Attack your own code (crypto, node, contracts), then harden it.
- Produce a professional-format audit report with proof-of-concept tests.

## Topics

1. **Threat modeling:** assets, actors, trust boundaries; economic security (cost to attack vs value at stake)
2. **Protocol & consensus attacks (review):** 51% double-spends (ETC and BTG incidents), selfish
   mining, long-range, eclipse, time-warp, fee sniping; tx pinning and **replacement cycling**
   (Lightning, 2023); time dilation; griefing; censorship; MEV extraction as a security problem
3. **Node implementation bugs:** CVE-2010-5139 (value overflow), CVE-2012-2459 (Merkle),
   **CVE-2018-17144** (duplicate-input inflation/DoS), the March 2013 chain split (BDB lock limit),
   Ethereum's 2016 Shanghai DoS attacks and the 2020 Geth split, Solana outages. The lesson:
   consensus code must match *bug for bug*
4. **Cryptographic failures:** nonce reuse; **biased nonces → lattice attacks**; weak entropy
   (brainwallets, Milk Sad); side channels; signature malleability; missing domain separation
5. **Wallets, keys & humans:** seed storage, multisig vs MPC custody, hardware wallets,
   **blind signing** (the 2025 **Bybit** theft: a compromised Safe UI made signers approve a
   malicious tx); supply-chain attacks (hijacked npm packages); clipboard malware; address
   poisoning; social engineering
6. **EVM vulnerabilities:** **reentrancy** (The DAO 2016; cross-function and read-only variants);
   access control (the Parity multisig incidents, 2017); arithmetic and rounding; unchecked calls;
   `delegatecall` and **storage collisions**; uninitialized proxies; signature replay;
   front-running/sandwiching; **oracle manipulation + flash loans** (bZx 2020); governance attacks
   (Beanstalk 2022); ERC-20 quirks (fee-on-transfer, rebasing, missing return values);
   **ERC-4626 first-depositor inflation**; DoS (unbounded loops, gas griefing); compiler bugs
   (the 2023 Vyper reentrancy-lock bug that hit Curve)
7. **Solana vulnerabilities:** missing signer/owner checks; account confusion and type
   cosplay; arbitrary CPI; PDA seed collisions and non-canonical bumps; **unchecked sysvar
   accounts** (**Wormhole 2022**: a spoofed instructions sysvar bypassed signature verification);
   revived closed accounts; duplicate mutable accounts; overflow; oracle manipulation (Mango Markets 2022)
8. **Audit methodology:** scoping, reading the spec, invariants first, manual review checklists,
   PoC-driven findings, severity classification, report writing
9. **Tools:** Slither, Aderyn; Foundry fuzz/invariant tests; Echidna, Medusa; Halmos (symbolic);
   Certora (formal verification); Rust: cargo-fuzz, Miri, Kani; Trident (Solana fuzzing)
10. **The profession:** competitive audits (Code4rena, Sherlock, Cantina), bug bounties
    (Immunefi), Solodit (a searchable database of past findings), responsible disclosure,
    incident response, post-mortems

## Key terms

threat model · attack surface · invariant · reentrancy · checks-effects-interactions ·
access control · storage collision · front-running · sandwich attack · oracle manipulation ·
flash loan · price manipulation · inflation attack · signature replay · blind signing ·
supply-chain attack · address poisoning · lattice attack · biased nonce · consensus bug ·
chain split · type cosplay · account substitution · arbitrary CPI · canonical bump · fuzzing ·
invariant testing · symbolic execution · formal verification · PoC · severity ·
responsible disclosure

## Projects

### ★ P12.1 Ethernaut: 20+ levels with write-ups (vulnerability, exploit, fix) in `projects/p12-ctf/ethernaut/`
### ★ P12.2 Damn Vulnerable DeFi (v4, Foundry): 8+ challenges with write-ups

### ★ P12.3 Solana attack lab
- Work through `sealevel-attacks`: write an exploit test for each insecure version and show the fix
- Then attack your own P09.4 escrow and fix whatever you find

### ★ P12.4 Crypto attack lab
- (a) Recover a key from ECDSA nonce reuse in a real-format regtest tx
- (b) Crack a brainwallet on regtest with a small wordlist
- (c) ☆ Lattice attack on biased nonces (hidden number problem + LLL with fpylll/Sage)

### ★ P12.5 A professional audit report
- Audit your P08.4 mini-AMM (or a small open-source protocol): scope, threat model, findings with **Foundry PoC tests**, severity, recommendations
- **Ship:** `artifacts/12-audit-report.md` (or PDF)

### ★ P12.6 Attack minichain
- 51% double-spend on the Docker testnet; eclipse one node; document the mitigations you added

### ☆ P12.7 Fuzz your Phase 05 tx parser (atheris) and minichain's P2P layer (cargo-fuzz); fix the crashes
### ☆ P12.8 Join a live competitive audit as a learning exercise

## Read / watch

- Ethernaut; Damn Vulnerable DeFi; Capture the Ether (archived, still useful)
- Cyfrin Updraft *Smart Contract Security*; Secureum materials
- Trail of Bits, *Building Secure Contracts*; Consensys *Smart Contract Best Practices*
- Solodit; rekt.news
- Neodyme and OtterSec blogs (Solana security); `sealevel-attacks`
- Bitcoin Core security advisories (bitcoincore.org)
- Breitner & Heninger, *Biased Nonce Sense* (2019)

## Checkpoint

1. Explain reentrancy and three defenses. What is read-only reentrancy?
2. How did the Wormhole exploit bypass signature verification?
3. What is the ERC-4626 inflation attack, and how do virtual shares stop it?
4. Why do tiny biases in ECDSA nonces leak the private key?
5. The Bybit wallet used multisig, so how was it drained? Which controls would have stopped it?
6. Write a one-page threat model for minichain.

## Day plan

| Day | Focus | Ship |
|---|---|---|
| D60 | EVM vulnerability classes | P12.1 |
| D61 | DeFi attacks | P12.2 |
| D62 | Solana attacks, crypto attacks | P12.3, P12.4 |
| D63 | Audit + attack your own chain | P12.5, P12.6, checkpoint |
