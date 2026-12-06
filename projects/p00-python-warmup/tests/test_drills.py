"""Tests for the Day 0 warm-up. Run with:  uv run pytest

Three kinds of test, all used throughout the course:
- plain examples:      one input, one expected output
- @pytest.mark.parametrize: the same test runs once per row of data,
                            here loaded from official test vectors in vectors.json
- @given (hypothesis):  hypothesis invents hundreds of random inputs and
                        checks that a property always holds
"""

import json
from pathlib import Path

import pytest
from hypothesis import given
from hypothesis import strategies as st

from warmup.drills import (
    SECP256K1_N,
    block_hash,
    from_little_endian,
    hash256,
    master_key_from_seed,
    parse_block_header,
    random_private_key,
    reverse_byte_order,
    to_little_endian,
)

VECTORS = json.loads((Path(__file__).parent / "vectors.json").read_text())


# ── 1. Bytes and hex ─────────────────────────────────────────────────────


@pytest.mark.parametrize(
    "hex_in, expected",
    [("0102ff", "ff0201"), ("ab", "ab"), ("", "")],
)
def test_reverse_byte_order(hex_in, expected):
    assert reverse_byte_order(hex_in) == expected


@given(st.binary())
def test_reversing_twice_gives_back_the_original(data):
    assert reverse_byte_order(reverse_byte_order(data.hex())) == data.hex()


# ── 2. Little-endian ─────────────────────────────────────────────────────


@pytest.mark.parametrize(
    "n, length, expected_hex",
    [
        (1, 4, "01000000"),
        (0x1D00FFFF, 4, "ffff001d"),
        (2083236893, 4, "1dac2b7c"),
        (0, 8, "0000000000000000"),
    ],
)
def test_to_little_endian(n, length, expected_hex):
    assert to_little_endian(n, length).hex() == expected_hex


@given(st.integers(min_value=0, max_value=2**64 - 1))
def test_little_endian_round_trip(n):
    assert from_little_endian(to_little_endian(n, 8)) == n


# ── 3 & 4. Block headers and hashes: one test per vector ────────────────


@pytest.mark.parametrize("vector", VECTORS["block_headers"], ids=lambda v: v["name"])
def test_parse_block_header(vector):
    assert parse_block_header(bytes.fromhex(vector["header_hex"])) == vector["parsed"]


def test_parse_block_header_rejects_wrong_length():
    with pytest.raises(ValueError):
        parse_block_header(bytes(79))


def test_hash256_of_empty_input():
    expected = "5df6e0e2761359d30a8275058e299fcc0381534545f55cf43e41983f5d4c9456"
    assert hash256(b"").hex() == expected


@pytest.mark.parametrize("vector", VECTORS["block_headers"], ids=lambda v: v["name"])
def test_block_hash(vector):
    assert block_hash(bytes.fromhex(vector["header_hex"])) == vector["block_hash"]


# ── 5. BIP32 master key ──────────────────────────────────────────────────


@pytest.mark.parametrize("vector", VECTORS["bip32_master"], ids=lambda v: v["name"])
def test_master_key_from_seed(vector):
    private_key, chain_code = master_key_from_seed(bytes.fromhex(vector["seed_hex"]))
    assert private_key.hex() == vector["private_key_hex"]
    assert chain_code.hex() == vector["chain_code_hex"]


# ── 6. Secure randomness ─────────────────────────────────────────────────


def test_random_private_keys_are_valid_and_unique():
    keys = [random_private_key() for _ in range(1000)]
    assert all(isinstance(k, int) and 1 <= k < SECP256K1_N for k in keys)
    assert len(set(keys)) == len(keys)
