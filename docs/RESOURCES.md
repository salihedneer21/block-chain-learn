# Resource Library

Each phase file has its own reading list. This is the **core shelf**: the sources you'll
return to again and again, plus how to stay current.

## The core shelf

| Resource | Phases | Why |
|---|---|---|
| Bitcoin whitepaper (Nakamoto, 2008) | 04 | The origin. Read it twice |
| *Programming Bitcoin*: Jimmy Song (O'Reilly; free on GitHub) | 01, 03, 05 | Build a Bitcoin library from scratch in Python |
| *Mastering Bitcoin* 3rd ed.: Antonopoulos & Harding (free on GitHub) | 03–05 | The reference book |
| learnmeabitcoin.com: Greg Walker | 01, 04, 05 | The best byte-level explanations on the web |
| *Grokking Bitcoin*: Kalle Rosenbaum | 04 | Visual intuition |
| *Bitcoin and Cryptocurrency Technologies*: Narayanan et al. (Princeton) | 04, 07 | Textbook with academic rigor |
| BIPs (github.com/bitcoin/bips) + Bitcoin Optech (bitcoinops.org) | 05, 11 | Specs + the best weekly technical newsletter |
| *Serious Cryptography* 2nd ed.: Aumasson · *Real-World Cryptography*: Wong | 03 | Applied crypto done right |
| *High Performance Browser Networking*: Grigorik (free) · *Beej's Guide* | 02 | Networking that matters in practice |
| *Designing Data-Intensive Applications*: Kleppmann | 07 | Distributed-systems foundations |
| Tim Roughgarden, *Foundations of Blockchains* (YouTube) | 07 | The best consensus lecture series |
| The Rust Book · Rustlings · Tokio tutorial | 06+ | Rust from zero |
| ethereum.org docs · evm.codes · Foundry book · Cyfrin Updraft | 08, 12 | Ethereum, the EVM, tooling, security |
| solana.com/docs · Anchor docs · Helius blog | 09 | Solana from concepts to internals |
| *Zero to Monero* 2nd ed.: koe, Alonso, Noether | 10 | The technical Monero book |
| *Proofs, Arguments, and Zero-Knowledge*: Thaler (free) · RareSkills ZK Book | 10 | ZK from first principles |
| *Mastering the Lightning Network*: Antonopoulos, Osuntokun, Pickhardt | 11 | Lightning in depth |
| Ethernaut · Damn Vulnerable DeFi · sealevel-attacks · Solodit · rekt.news | 12 | Learn security by breaking things |

## Test vectors (your referees)

- Bitcoin Core `src/test/data/` (`script_tests.json`, `tx_valid.json`, `tx_invalid.json`, `base58_encode_decode.json`)
- BIP32, BIP39 (Trezor `vectors.json`), BIP340 `test-vectors.csv`, BIP341 wallet test vectors
- NIST SHA test vectors; RFC 6979; RFC 8032
- `ethereum/tests` (RLP, trie, state tests)

## Stay current (this field moves monthly)

- **Bitcoin:** Bitcoin Optech newsletter, Delving Bitcoin forum, Bitcoin Core release notes, bitcoin-dev mailing list
- **Ethereum:** ethresear.ch, Ethereum Magicians, the All Core Devs call notes, Week in Ethereum News
- **Solana:** SIMD proposals, the Anza and Helius blogs, Firedancer updates
- **Monero:** Monero Research Lab meetings, FCMP++ updates on getmonero.org
- **ZK:** ZK Podcast, 0xPARC, a16z crypto research
- **Security:** rekt.news, Immunefi and Code4rena reports, Solodit

## Communities

Bitcoin Core PR Review Club (bitcoincore.reviews) · Delving Bitcoin · Ethereum R&D Discord ·
Solana Stack Exchange · Monero StackExchange and #monero-research-lab · ZK Hack Discord
