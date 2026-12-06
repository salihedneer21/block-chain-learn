# P00 · Python warm-up (Day 0)

The byte-level Python skills that Phases 01–05 rely on, practiced on real Bitcoin data.

## Run the tests

```
uv run pytest              # everything
uv run pytest -k reverse   # only tests whose name contains "reverse"
uv run pytest -x           # stop at the first failure
```

## Exercises (`src/warmup/drills.py`, top to bottom)

1. `reverse_byte_order`: bytes ↔ hex, slicing
2. `to_little_endian` / `from_little_endian`: integers ↔ bytes
3. `parse_block_header`: walk a byte stream with `io.BytesIO`
4. `hash256` / `block_hash`: compute the ID of Bitcoin's very first block
5. `master_key_from_seed`: HMAC-SHA512 → an HD wallet master key (BIP32 test vector 1)
6. `random_private_key`: `secrets` + rejection sampling

## Final step: add a test vector yourself

1. Get block 1's hash: `curl -s https://mempool.space/api/block-height/1`
2. Get its raw 80-byte header: `curl -s https://mempool.space/api/block/<hash>/header`
3. Get its decoded fields: `curl -s https://mempool.space/api/block/<hash> | jq`
4. Add an entry for block 1 to `tests/vectors.json` (careful: that API gives `bits` as a
   decimal number; the test expects 8 hex digits).
5. Run `uv run pytest`. New tests named `block-1` (or whatever you call it) appear automatically.

## What I learned

(write this yourself when you're done)
