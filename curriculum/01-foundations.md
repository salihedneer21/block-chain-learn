# Phase 01 — Bytes, Encodings, Data Structures & Math

> **Days 1–3** · Prereqs: basic programming

## Why this matters

Blockchains are byte-exact protocols. One wrong endianness and your transaction is invalid.
One wrong modular inverse and your signature is garbage. This phase gives you the raw
material every later phase is built from.

## Outcomes

- Read and write raw protocol bytes fluently (hex, endianness, varints, Base58Check).
- Build Merkle trees and proofs the way Bitcoin does, including its quirks.
- Do finite-field arithmetic by hand and in code. It's the base of all elliptic-curve crypto.

## Topics

1. **Bits & bytes**
   - Binary, hex, bytes vs strings; two's complement; bitwise AND/OR/XOR/NOT, shifts and rotations (SHA-256 is built from them)
   - Endianness: big vs little. Why explorers show txids and block hashes **byte-reversed** compared with the bytes that were hashed
   - Integer encodings: fixed-width `uint32/int64` little-endian; Bitcoin's **CompactSize** varint; LEB128; Solana's compact-u16 ("shortvec"); a first look at Ethereum's RLP
2. **Encodings & serialization**
   - ASCII/UTF-8, Base16, Base64, **Base58 and Base58Check** (why there's no `0 O I l`, what the 4-byte checksum catches)
   - A first look at Bech32/Bech32m: a BCH error-*detecting* code (BIP173/350)
   - Framing: TLV, length-prefixing. **Canonical encoding**: why "same value, two encodings" causes malleability bugs
   - Formats in the wild: Bitcoin's custom serialization, Borsh (Solana), RLP and SSZ (Ethereum), protobuf (Cosmos)
3. **Data structures**
   - Hash pointers and hash chains: why changing old data breaks every later link (tamper evidence)
   - Binary **Merkle trees**: roots, inclusion proofs, `O(log n)` proof size. Bitcoin duplicates the last node when a level has an odd count, which led to **CVE-2012-2459**
   - Tries and Patricia tries (groundwork for Ethereum's Merkle Patricia Trie)
   - **Bloom filters** (false positives, sizing math; BIP37) and a preview of Golomb-coded sets (BIP158)
   - Heaps/priority queues (mempools order by feerate), DAGs
4. **Math for cryptography**
   - Modular arithmetic: congruence, negative numbers mod p, fast modular exponentiation (square-and-multiply)
   - GCD, extended Euclid, **modular inverse**; Fermat's little theorem (`a^(p-2) ≡ a^-1 mod p`)
   - Groups, cyclic groups, generators, order; fields; **finite fields F_p**
   - The **discrete logarithm problem**: easy one way, infeasible the other. This is the foundation of ECC
5. **Probability & security levels**
   - Birthday paradox: why a 256-bit hash gives ~128-bit collision security
   - Poisson process: block arrivals are memoryless with exponential gaps (mean 10 min)
   - "Computationally infeasible" in numbers: 2^80 vs 2^128 operations

## Key terms

bit · byte · nibble · hex · endianness · little-endian · big-endian · CompactSize · varint ·
Base58Check · checksum · serialization · canonical encoding · malleability · hash pointer ·
Merkle tree · Merkle root · Merkle proof · Bloom filter · false positive · modular inverse ·
prime field · group · generator · order · discrete logarithm problem · birthday bound ·
Poisson process · security level

## Projects

### ★ P01.1 `bytekit`: byte toolkit (Python)
- hex ↔ bytes; int ↔ fixed-width LE/BE bytes; CompactSize encode/decode; Base58; Base58Check encode/decode (checksum = first 4 bytes of SHA-256d, using `hashlib` for now)
- CLI: `bytekit b58check-decode <addr>` prints version byte, payload and checksum validity
- **Tests:** Base58 vectors from the Bitcoin wiki / Bitcoin Core `base58_encode_decode.json`; CompactSize boundaries `0xfc, 0xfd, 0xffff, 0x10000, 0xffffffff, 0x100000000`
- **Accept:** decode the genesis-block address `1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa` to its 20-byte hash160

### ★ P01.2 `merkle`: Bitcoin-style Merkle trees (Python)
- Build a root from txids (SHA-256d, duplicate the odd last node; mind the byte order); generate and verify inclusion proofs
- **Accept:** reproduce the Merkle root of a real block (e.g. block 100000, 4 txs) using txids fetched from a public explorer API. Explain CVE-2012-2459 in your notes

### ★ P01.3 `field`: finite-field arithmetic (Python)
- `FieldElement(num, prime)` with `+ − × ÷ **` (negative exponents too), equality, nice repr
- **Tests:** property tests with `hypothesis` (associativity, distributivity, `a · a⁻¹ = 1`, `a^(p-1) = 1`)
- This class becomes the base of Phase 03's secp256k1 implementation

### ☆ P01.4 Bloom filter
- Tunable size and hash count; measure empirical vs theoretical false-positive rate; plot it

### ☆ P01.5 Block-arrival simulator
- Sample exponential inter-arrival times. Answer: P(block within 1 min)? How much do 2016-block periods vary? Plot the histogram

## Read / watch

- *Programming Bitcoin* (Jimmy Song), ch. 1: finite fields
- learnmeabitcoin.com technical guides: hexadecimal, little-endian, CompactSize, Base58, Merkle root
- Bitcoin wiki: *Base58Check encoding*
- Khan Academy / any number-theory primer: modular arithmetic, Fermat's little theorem

## Checkpoint (answer from memory)

1. Explorers show txids byte-reversed. Why does this exist, and when will it bite you?
2. Encode 515 as CompactSize by hand.
3. Why is `7⁻¹ mod 19` equal to `7¹⁷ mod 19`? Compute it.
4. Why must the modulus be prime for division to always work?
5. A block has 3,000 txs. How many hashes are in a Merkle proof, and why does that make light clients possible?
6. Blocks average 10 minutes. What's the probability the next block arrives within 1 minute?
7. What does the Base58Check checksum protect against, and what does it *not* protect against?

## Day plan

| Day | Focus | Ship |
|---|---|---|
| D1 | Bytes, endianness, encodings | P01.1 |
| D2 | Hash chains, Merkle trees, Bloom filters | P01.2 (+ P01.4 ☆) |
| D3 | Modular arithmetic, groups, finite fields | P01.3, checkpoint |
