# Glossary

Write every definition **in your own words**, then ask AI to check it ("find the hole in my
understanding"). Each phase file lists its key terms; add them here as you learn them.

**Format:** `**Term** (phase): definition in one to three sentences. *Example or why it matters.* See also: …`

The entries below show the quality bar. Replace them with your own wording once you've learned them.

## Phase 01 — Foundations

**Endianness** (01): the order in which a multi-byte number's bytes are stored. Little-endian
puts the least significant byte first. *Bitcoin serializes most integers little-endian and shows
hashes byte-reversed, which is why a txid you copy from an explorer doesn't match the raw bytes.*
See also: CompactSize.

**CompactSize** (01): Bitcoin's variable-length integer. Values below `0xfd` take 1 byte;
otherwise a prefix (`0xfd`/`0xfe`/`0xff`) says a 2/4/8-byte little-endian integer follows.
*Used for counts and lengths in transactions and P2P messages.*

**Hash pointer** (01): a reference to data plus the hash of that data, so you can find it and
detect if it changed. *A blockchain is a linked list of hash pointers; changing an old block
breaks every later link.* See also: Merkle tree.

**Merkle root** (01): the single hash at the top of a binary tree of hashes, which commits to
every leaf. *A block header's 32-byte Merkle root commits to all of its transactions, and a
light client can check one tx's inclusion with about log₂(n) hashes.*

**Modular inverse** (01): the number `b` with `a·b ≡ 1 (mod p)`. For a prime `p` it always
exists when `a ≠ 0`, and equals `a^(p-2) mod p` by Fermat's little theorem. *Division in finite
fields, and therefore elliptic-curve math, depends on it.*

**Discrete logarithm problem** (01): given `g` and `h = g^x` in a group, find `x`. Computing
`g^x` is fast; reversing it is infeasible in well-chosen groups. *Every Bitcoin, Ethereum,
Solana and Monero private key is protected by the elliptic-curve version of this problem.*

## Phase 02 — Networking
<!-- add terms as you learn them -->

## Phase 03 — Cryptography

## Phase 04 — Bitcoin fundamentals

## Phase 05 — Bitcoin from scratch

## Phase 06 — Build a blockchain

## Phase 07 — Consensus

## Phase 08 — Ethereum & EVM

## Phase 09 — Solana

## Phase 10 — Privacy, Monero & ZK

## Phase 11 — Lightning, rollups, bridges

## Phase 12 — Security

## Phase 13 — Ecosystem
