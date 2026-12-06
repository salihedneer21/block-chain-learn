"""Day 0 Python warm-up: the byte-level skills Phases 01–05 rely on.

Work top to bottom. After each function, run:  uv run pytest
Stuck? Ask for a hint, but type the code yourself.
"""

import hashlib
import hmac
import io
import secrets

# The order of secp256k1, Bitcoin's elliptic curve (you'll meet it on Day 10).
# Valid private keys are the integers 1 .. N-1.
SECP256K1_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141


# ── 1. Bytes and hex ─────────────────────────────────────────────────────


def reverse_byte_order(hex_str: str) -> str:
    """Reverse the order of the bytes in a hex string.

    Explorers display txids and block hashes byte-reversed compared with the
    bytes inside the protocol, so you'll do this all the time.

        reverse_byte_order("0102ff")  ->  "ff0201"

    Hint: bytes.fromhex(), slicing with [::-1], .hex()
    """
    raise NotImplementedError("your code here")


# ── 2. Integers <-> little-endian bytes ──────────────────────────────────


def to_little_endian(n: int, length: int) -> bytes:
    """Encode a non-negative integer as exactly `length` bytes, little-endian.

        to_little_endian(1, 4).hex()  ->  "01000000"

    Hint: n.to_bytes(...)
    """
    raise NotImplementedError("your code here")


def from_little_endian(data: bytes) -> int:
    """Decode little-endian bytes into an integer.

        from_little_endian(bytes.fromhex("ffff001d"))  ->  486604799   (= 0x1d00ffff)

    Hint: int.from_bytes(...)
    """
    raise NotImplementedError("your code here")


# ── 3. Parsing a fixed-layout header from a byte stream ──────────────────


def parse_block_header(raw: bytes) -> dict:
    """Parse an 80-byte Bitcoin block header into a dict with these keys:

        key           size      becomes
        version       4 bytes   int (little-endian)
        prev_block   32 bytes   hex string, byte-reversed (display order)
        merkle_root  32 bytes   hex string, byte-reversed (display order)
        timestamp     4 bytes   int (little-endian): Unix time
        bits          4 bytes   the little-endian int as 8 hex digits, e.g. "1d00ffff"
        nonce         4 bytes   int (little-endian)

    Raise ValueError if `raw` isn't exactly 80 bytes.

    Hint: stream = io.BytesIO(raw), then stream.read(4), stream.read(32), ...
    Each read returns the next bytes and moves forward, like reading a file.
    For "bits", the f-string f"{number:08x}" gives 8 lowercase hex digits.
    """
    raise NotImplementedError("your code here")


# ── 4. Hashing ───────────────────────────────────────────────────────────


def hash256(data: bytes) -> bytes:
    """SHA-256 applied twice (Bitcoin calls this HASH256).

    Hint: hashlib.sha256(data).digest() returns bytes; .hexdigest() returns a str.
    """
    raise NotImplementedError("your code here")


def block_hash(raw_header: bytes) -> str:
    """A block's ID as explorers show it: hash256 of the 80-byte header,
    byte-reversed, as a hex string.

    For the genesis block it starts with "000000000019d6689c...".
    """
    raise NotImplementedError("your code here")


# ── 5. HMAC: an HD wallet's master key (BIP32) ───────────────────────────


def master_key_from_seed(seed: bytes) -> tuple[bytes, bytes]:
    """BIP32 master key generation:

        I = HMAC-SHA512(key=b"Bitcoin seed", message=seed)
        private_key = first 32 bytes of I
        chain_code  = last 32 bytes of I

    Return (private_key, chain_code).

    Hint: hmac.new(key, message, hashlib.sha512).digest()
    """
    raise NotImplementedError("your code here")


# ── 6. Secure randomness ─────────────────────────────────────────────────


def random_private_key() -> int:
    """Return a uniformly random private key: an int from 1 to SECP256K1_N - 1.

    Use the `secrets` module, never `random` (its output is predictable).
    Draw 32 random bytes, turn them into an int, and if the result is 0 or
    >= SECP256K1_N, draw again. This is called "rejection sampling".

    Question for later: why not just take the number modulo SECP256K1_N?

    Hint: secrets.token_bytes(32), int.from_bytes(...), a while loop
    """
    raise NotImplementedError("your code here")
