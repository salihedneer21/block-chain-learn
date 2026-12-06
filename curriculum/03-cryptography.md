# Phase 03 — Applied Cryptography

> **Days 9–14** · Prereqs: Phase 01 (finite fields)

## Why this matters

Every blockchain is built from hashes, signatures and incentives. Implementing the primitives
yourself is the fastest way to understand addresses, wallets and signatures, and later the
privacy and zero-knowledge tricks of Monero and Zcash.

> ⚠️ From-scratch crypto is for **learning only**. It's not constant-time and it has no
> side-channel protection. Real systems use audited libraries like libsecp256k1.

## Outcomes

- Implement SHA-256, secp256k1, ECDSA, Schnorr (BIP340) and HD wallets (BIP32/39) that pass official test vectors.
- Explain which security property each primitive provides and how it fails when misused.
- Recover a private key from a reused nonce, and understand why that's possible.

## Topics

1. **Hash functions**
   - Preimage, second-preimage and collision resistance; avalanche effect; the random-oracle model
   - Merkle–Damgård (SHA-256) and **length extension** (why naive `H(secret‖msg)` MACs break; why HMAC exists)
   - Sponge construction (Keccak/SHA-3). Ethereum's Keccak-256 ≠ NIST SHA3-256 (different padding)
   - SHA-256 internals: padding, message schedule, 64 rounds, Ch/Maj/Σ functions
   - Bitcoin's compositions: `HASH160 = RIPEMD160(SHA256(x))`, `HASH256 = SHA256(SHA256(x))`; BIP340 **tagged hashes** (domain separation)
   - BLAKE2/3, Poseidon (ZK-friendly); memory-hard functions (scrypt, Argon2; RandomX comes in Phase 10)
2. **Symmetric crypto & key derivation** (enough to use them): AES-GCM, ChaCha20-Poly1305
   (BIP324 P2P encryption), HMAC, PBKDF2 (BIP39), HKDF, scrypt/Argon2 (wallet encryption)
3. **Randomness:** CSPRNGs, entropy, why `random` ≠ `secrets`. Real failures: the 2013 Android
   `SecureRandom` Bitcoin thefts, brainwallets, and "Milk Sad" (`bx seed`, 2023)
4. **Elliptic curves**
   - RSA in one hour (history; why chains prefer ECC: smaller keys and signatures)
   - Weierstrass form `y² = x³ + ax + b`: point addition, doubling, the point at infinity; first over the reals, then over F_p
   - Group order, cofactor, generator; **secp256k1** (`a=0, b=7, p = 2²⁵⁶ − 2³² − 977`)
   - Scalar multiplication (double-and-add) and the **ECDLP**: why `P = kG` is one-way
   - Key formats: SEC uncompressed/compressed (`04/02/03`), x-only keys (BIP340), WIF
   - **Ed25519 / Curve25519** (Solana, Monero): twisted Edwards form, **cofactor 8** and its pitfalls
   - Pairings and BLS12-381 (Ethereum consensus, Zcash), concept level only
5. **Signatures**
   - **ECDSA:** sign/verify algebra; the nonce `k`; **nonce reuse → private key recovery** (PS3, 2010;
     Android wallets, 2013); RFC 6979 deterministic nonces; DER encoding (BIP66); low-S (BIP146)
   - **Schnorr (BIP340):** linearity, x-only keys, batch verification. Aggregation with
     **MuSig2** (BIP327); threshold signing with **FROST**
   - **EdDSA/Ed25519:** deterministic by design
   - **BLS:** aggregate thousands of signatures into one (Ethereum attestations)
   - **Adaptor signatures:** a preview of atomic swaps and PTLCs
6. **Wallet cryptography:** **BIP39** (entropy → checksum → words → PBKDF2-HMAC-SHA512 seed,
   2048 rounds, optional passphrase); **BIP32** (master key, chain codes, hardened vs normal
   derivation; why xpub + one child private key leaks the parent); BIP44/49/84/86 paths;
   SLIP-10 (Ed25519 HD; Solana wallets use it); output descriptors (BIP380+)
7. **Commitments:** hash commitments (hiding/binding); **Pedersen commitments**
   (homomorphic: the basis of Monero's RingCT); Merkle commitments; a preview of KZG polynomial
   commitments
8. **Engineering hazards:** constant-time code, side channels, invalid-curve attacks,
   malleability, missing domain separation, "don't roll your own" (except to learn)

## Key terms

preimage resistance · collision resistance · avalanche effect · length-extension attack ·
HMAC · sponge · tagged hash · HASH160 · HASH256 · CSPRNG · entropy · KDF · elliptic curve ·
point at infinity · scalar multiplication · generator point · group order · cofactor · ECDLP ·
secp256k1 · Ed25519 · SEC format · x-only key · WIF · ECDSA · nonce · RFC 6979 · DER · low-S ·
Schnorr signature · MuSig2 · FROST · BLS · adaptor signature · BIP32 · BIP39 · chain code ·
hardened derivation · xpub/xprv · derivation path · descriptor · Pedersen commitment ·
hiding · binding · side channel

## Projects

These grow into `projects/pybtc/`, the library you'll extend through Phase 05.

### ★ P03.1 SHA-256 from scratch
- Pure Python; match `hashlib` on NIST vectors and 10,000 random inputs
- **Then** demonstrate a **length-extension attack** on a naive `SHA256(secret‖msg)` MAC, and show HMAC resisting it

### ★ P03.2 secp256k1 from scratch
- `FieldElement` (P01.3) → `Point` (affine + infinity) → `S256Point`; double-and-add scalar multiplication
- SEC serialize/parse, including compressed-point decompression (square root mod p; works because `p ≡ 3 mod 4`)
- **Tests:** `1·G = G`, `n·G = ∞`, known (privkey → pubkey) vectors

### ★ P03.3 ECDSA + the nonce-reuse attack
- Sign/verify, RFC 6979 nonces, DER encode/decode, low-S normalization
- **Attack:** given two signatures that share `k`, recover the private key. Write out the algebra in your notes

### ★ P03.4 Schnorr (BIP340)
- Tagged hashes, x-only keys, even-Y handling, sign/verify
- **Accept:** passes the official BIP340 `test-vectors.csv`, including the failure cases

### ★ P03.5 HD wallet (BIP39 + BIP32 + BIP84/86)
- Mnemonic (official English wordlist) → seed → master xprv → `m/84'/1'/0'/0/i` and `m/86'/1'/0'/0/i`; output WIF, tpub/tprv and pubkeys
- **Accept:** passes BIP32 test vectors 1–3 and the BIP39 reference vectors (Trezor `vectors.json`)

### ☆ P03.6 Ed25519 from scratch (RFC 8032 vectors). Reused in Phase 09 (Solana) and Phase 10 (Monero)
### ☆ P03.7 MuSig2 2-of-2: aggregate keys, sign together, verify as one plain BIP340 signature
### ☆ P03.8 Cryptopals sets 1–2 (selected): attack intuition

## Read / watch

- *Programming Bitcoin* ch. 1–4 (the backbone of P03.2–P03.3)
- *Serious Cryptography* 2nd ed. (Aumasson) or *Real-World Cryptography* (Wong): hashing, randomness, signatures, ECC
- Andrea Corbellini, *Elliptic Curve Cryptography: a gentle introduction* (4-part blog series)
- sha256algorithm.com (step-by-step visual SHA-256)
- BIP32, BIP39, BIP340, BIP327 (skim), RFC 6979, RFC 8032
- *Mastering Bitcoin* 3rd ed.: "Keys and Addresses", "Wallet Recovery", "Digital Signatures"
- Optional depth: Dan Boneh's *Cryptography I* (Coursera)

## Checkpoint

1. Why does Bitcoin hash twice? Where does it actually matter, and where doesn't it?
2. Write the algebra that recovers a private key from two ECDSA signatures with the same nonce.
3. Why do hardened paths exist? What leaks if an xpub and one child private key both leak?
4. Schnorr is linear and ECDSA isn't. What does linearity enable?
5. Why does Ed25519 have a cofactor, and what kind of bug can a cofactor cause in a privacy coin?
6. What exactly does a BIP39 passphrase change?
7. Pedersen commitments: which property is perfect and which is computational? Why?

## Day plan

| Day | Focus | Ship |
|---|---|---|
| D9 | Hash functions, length extension | P03.1 |
| D10 | Elliptic curves over reals → F_p | P03.2 |
| D11 | ECDSA, RFC 6979, DER, nonce reuse | P03.3 |
| D12 | Schnorr, MuSig2, BLS concepts | P03.4 |
| D13 | Randomness, KDFs, BIP39/32/84/86 | P03.5 |
| D14 | Ed25519 ☆, commitments, hazards | checkpoint |
