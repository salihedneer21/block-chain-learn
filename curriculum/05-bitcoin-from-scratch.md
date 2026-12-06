# Phase 05 — Bitcoin from Scratch

> **Days 18–25** · Prereqs: Phases 02–04 · The heart of the Bitcoin track

## Why this matters

After this phase you'll have built, signed and broadcast real transactions (legacy, SegWit,
multisig, timelocked and Taproot) with **only your own code**. You'll also have synced
headers from a real node over the P2P protocol. This is the depth Bitcoin protocol engineers work at.

## Outcomes

- Parse and serialize any transaction byte for byte; compute txid and wtxid.
- Run a Script interpreter that validates real mainnet inputs.
- Build Taproot key-path and script-path spends by hand.
- Speak the Bitcoin P2P protocol and verify a chain of headers like an SPV client.

## Topics

1. **Transaction serialization:** version; SegWit marker `0x00` + flag `0x01`; inputs (prev txid,
   vout, scriptSig, nSequence); outputs (int64 sats, scriptPubKey); witness; nLockTime;
   **txid vs wtxid**
2. **Script:** a stack machine that is deliberately not Turing-complete; opcode families;
   disabled opcodes (the OP_CAT history); templates: P2PK, P2PKH, bare multisig (and the
   `CHECKMULTISIG` dummy-element bug), **P2SH** (BIP16) redeem scripts, nested P2SH-P2WPKH
3. **Signing:** sighash construction; legacy sighash and its **O(n²) hashing** problem;
   `ALL / NONE / SINGLE / ANYONECANPAY` and their uses; **BIP143** (commits to amounts);
   **BIP341** sighash (commits to all spent amounts and scriptPubKeys)
4. **Timelocks & contracts:** nLockTime; **CLTV** (BIP65); relative locks via nSequence (BIP68)
   and **CSV** (BIP112); hashlocks; **HTLCs**; a preview of vaults and covenants
5. **SegWit** (BIP141/143/144, bech32 in BIP173): malleability (third-party and signature);
   weight units (4M limit), vbytes, the witness discount; witness versions and programs;
   P2WPKH/P2WSH; why it unlocked Lightning
6. **Taproot** (BIP340/341/342, bech32m in BIP350): x-only keys; **key tweaking** `Q = P + H(P‖m)·G`;
   key-path vs script-path spends; TapLeaf/TapBranch hashing; **control blocks**; tapscript
   (`OP_CHECKSIGADD`, `OP_SUCCESSx` upgrade hooks); privacy wins
7. **Validation & consensus:** header checks (PoW ≤ target, time > MTP, < now + 2h), Merkle
   root, coinbase rules (BIP34 height), sigop and weight limits, the UTXO set (chainstate),
   script-verification flags. **Consensus vs policy** (standardness, dust, min relay fee).
   Soft vs hard forks; activation (BIP9, BIP8, Speedy Trial); history: P2SH, BIP66, CSV,
   SegWit and the UASF (BIP148), the blocksize war and the Bitcoin Cash split
8. **P2P protocol:** the envelope (from P02.2); handshake (`version/verack`, service bits,
   `wtxidrelay`, `sendaddrv2`, `sendheaders`, `sendcmpct`); `addr/addrv2` (BIP155); `inv/getdata`;
   **headers-first IBD** (`getheaders`, block locators); compact blocks (BIP152); BIP37 Bloom
   filters (and why they leak privacy); **BIP157/158** compact block filters; **BIP324** v2
   encrypted transport; Erlay (BIP330)
9. **Mempool & fees:** policy limits; RBF (BIP125, now full-RBF by default); CPFP; package relay;
   **TRUC / v3 transactions** (BIP431) and ephemeral anchors; cluster mempool; pinning attacks.
   Read the latest Bitcoin Core release notes to see what's current
10. **Mining:** `getblocktemplate`; coinbase extranonce; Merkle branches; Stratum v1 vs **Stratum V2**;
    pools and payouts (PPS/FPPS/PPLNS); ASIC economics; fee sniping and anti-fee-sniping locktimes
11. **Bitcoin Core code tour:** `src/script/interpreter.cpp`, `src/validation.cpp`,
    `src/net_processing.cpp`, `src/txmempool.cpp`, `src/consensus/`, and the Python functional
    test framework. Read each one next to your own implementation

## Key terms

serialization · txid · wtxid · scriptSig · scriptPubKey · witness · redeem script · opcode ·
P2SH · P2WPKH · P2WSH · P2TR · sighash · SIGHASH_ALL · ANYONECANPAY · BIP143 · nLockTime ·
nSequence · CLTV · CSV · HTLC · weight unit · vbyte · witness program · bech32/bech32m ·
key tweak · key path · script path · TapLeaf · control block · tapscript · consensus rule ·
policy rule · standardness · soft fork · hard fork · versionbits · block locator ·
headers-first · compact blocks · BIP158 filter · BIP324 · RBF · CPFP · package relay · TRUC ·
pinning · block template · extranonce · Stratum V2

## Projects (all extend `projects/pybtc/`)

### ★ P05.1 Transaction parsing & serialization
- `Tx`, `TxIn`, `TxOut`, `Script`, `Witness`; legacy + SegWit; txid/wtxid
- **Accept:** round-trip 50 real mainnet transactions **byte-identically** (P2PKH, P2SH, P2WPKH, P2WSH, P2TR, multisig, coinbase)

### ★ P05.2 Script interpreter
- Stack machine plus the opcodes for P2PK, P2PKH, P2SH multisig, P2WPKH, P2WSH; legacy + BIP143 sighash
- **Accept:** validates real mainnet inputs of each type, and passes a curated subset of Bitcoin Core's `script_tests.json` / `tx_valid.json` / `tx_invalid.json`

### ★ P05.3 "I signed it myself"
Build, sign and broadcast with **only your library** (signet or regtest):
- (a) P2WPKH → P2WPKH with change and a deliberate feerate
- (b) Fund and spend a 2-of-3 P2WSH multisig
- (c) A CLTV-locked output: show the `non-final` rejection first, then spend after height N

### ★ P05.4 Taproot by hand
- Derive a bech32m address; **key-path spend**
- Build a 2-leaf script tree (leaf A: 2-of-2 via `CHECKSIGADD`; leaf B: CSV delay + one key), then do a **script-path spend** with a hand-built control block
- **Accept:** both spends confirm on regtest/signet; explain the witness of each, field by field

### ★ P05.5 `spvnode`: P2P light client (asyncio, reusing P02.2)
- Handshake with your node; sync **all headers** with `getheaders`; validate PoW, retargets and MTP; follow new tips
- Fetch a block and verify a tx's inclusion with a Merkle proof
- Capture the session in Wireshark (it has a Bitcoin dissector) → `artifacts/05-p2p-session.pcapng` plus annotations

### ☆ P05.6 BIP158 filter builder (Golomb-Rice + SipHash); compare with `getblockfilter`
### ☆ P05.7 Toy miner: `getblocktemplate` → coinbase → Merkle root → grind → `submitblock` (regtest)
### ☆ P05.8 PSBT multisig across two processes ("devices"); interop with `walletprocesspsbt`
### ☆ P05.9 Attend 2 Bitcoin Core PR Review Club sessions (bitcoincore.reviews) and write notes

## Read / watch

- *Programming Bitcoin* ch. 5–13: the backbone of this phase
- Andrej Karpathy, *A from-scratch tour of Bitcoin in Python* (blog)
- *Mastering Bitcoin* 3rd ed.: "Transactions", "Authorization and Authentication", "Transaction Fees", "The Bitcoin Network", "The Blockchain", "Mining and Consensus"
- BIPs **16, 65, 68, 112, 125, 141, 143, 144, 152, 157, 158, 173, 174, 324, 340, 341, 342, 350, 431**
- learnmeabitcoin.com technical guides: Script, sighash, SegWit, Taproot
- Bitcoin Optech newsletter and topics index (bitcoinops.org); Chaincode Labs seminar curriculum

## Checkpoint

1. Decode a raw SegWit transaction by hand, every field.
2. Why was legacy sighash O(n²), and how does BIP143 fix it?
3. Explain third-party malleability and why Lightning needed SegWit.
4. Walk through a Taproot script-path spend: the witness, the control block, how it's verified.
5. Give three consensus rules and three policy rules.
6. How does headers-first sync work, and what's in a block locator?
7. What is transaction pinning, and how do TRUC transactions reduce it?
8. Why is SPV security weaker than full-node security? Name two attacks.

## Day plan

| Day | Focus | Ship |
|---|---|---|
| D18 | Tx serialization | P05.1 |
| D19 | Script, interpreter I (P2PK/P2PKH) | P05.2 (part) |
| D20 | Sighash, P2SH, multisig | P05.2 |
| D21 | SegWit | P05.3 a–b |
| D22 | Timelocks, HTLCs | P05.3 c |
| D23 | Taproot | P05.4 |
| D24 | P2P protocol | P05.5 |
| D25 | Mempool, mining, consensus history, Core code tour | checkpoint |
