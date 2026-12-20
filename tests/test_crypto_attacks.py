from __future__ import annotations


def test_rsa_fermat_decrypt():
    from ctf_hunter_mcp import tools_crypto

    p, q = 1000003, 1000033
    n = p * q
    e = 65537
    message = int.from_bytes(b"hello", "big")
    result = tools_crypto.rsa_attack(n=n, e=e, c=pow(message, e, n))
    assert result["ok"]
    assert "Fermat close primes" in result["attempts"]
    assert result["plaintext"]["text"] == "hello"


def test_rsa_small_exponent_root():
    from ctf_hunter_mcp import tools_crypto

    message = 123456789
    result = tools_crypto.rsa_attack(n=10**40, e=3, c=message**3)
    assert result["ok"]
    assert "small-e integer root e=3" in result["attempts"]
    assert int(result["plaintext"]["hex"], 16) == message


def test_rsa_common_modulus():
    from ctf_hunter_mcp import tools_crypto

    p, q = 1000000007, 1000000009
    n = p * q
    message = 424242
    result = tools_crypto.rsa_attack(
        n=n, e=3, c=pow(message, 3, n),
        n2=n, e2=65537, c2=pow(message, 65537, n),
    )
    assert result["ok"]
    assert "common modulus gcd attack" in result["attempts"]
    assert int(result["plaintext"]["hex"], 16) == message


def test_rsa_wiener_small_d():
    from ctf_hunter_mcp import tools_crypto

    p, q = 1000000007, 1000000009
    n = p * q
    phi = (p - 1) * (q - 1)
    d = 5
    e = pow(d, -1, phi)
    message = 987654321
    result = tools_crypto.rsa_attack(n=n, e=e, c=pow(message, e, n))
    assert result["ok"]
    assert "Wiener small-d" in result["attempts"]
    assert int(result["plaintext"]["hex"], 16) == message


def test_repeating_xor_recovery():
    from ctf_hunter_mcp import crypto_attacks, tools_crypto

    plaintext = (b"The quick brown fox jumps over the lazy dog. " * 4).strip()
    ciphertext = crypto_attacks._xor(plaintext, b"ICE")
    result = tools_crypto.xor_crack(ciphertext.hex(), encoding="hex", key_lengths=[3])
    assert result["ok"]
    assert result["best"]["key_text"] == "ICE"
    assert result["best"]["plaintext"].startswith("The quick brown fox")


def test_rsa_parse_int_formats():
    from ctf_hunter_mcp import crypto_attacks

    assert crypto_attacks.parse_int("0x10") == 16
    assert crypto_attacks.parse_int("1_000") == 1000
    assert crypto_attacks.parse_int(65537) == 65537
    assert crypto_attacks.parse_int("") is None


def test_hash_length_extension_all_algorithms():
    import hashlib

    from ctf_hunter_mcp import hash_extend

    key = b"secret-key"
    message = b"user=guest"
    append = b"&admin=1"
    for name in ("md5", "sha1", "sha256"):
        digest = hashlib.new(name, key + message).hexdigest()
        forged = hash_extend.extend(name, message, digest, append, len(key))
        expected = hashlib.new(
            name, key + message + bytes.fromhex(forged["glue_hex"]) + append
        ).hexdigest()
        assert forged["digest"] == expected


def test_lcg_recovery_and_prediction():
    from ctf_hunter_mcp import prng

    state = 12345
    outputs = []
    for _ in range(6):
        state = (1103515245 * state + 12345) % (2**31)
        outputs.append(state)
    result = prng.recover_lcg(outputs, modulus=2**31)
    assert result["verified"]
    assert result["multiplier"] == 1103515245
    assert result["increment"] == 12345
    assert result["predicted"] == (1103515245 * outputs[-1] + 12345) % (2**31)


def test_mt19937_clone():
    import random

    from ctf_hunter_mcp import prng

    rng = random.Random(2026)
    observed = [rng.getrandbits(32) for _ in range(624)]
    expected = [rng.getrandbits(32) for _ in range(5)]
    assert prng.mt19937_predict(observed, 5) == expected


def test_aes_roundtrip():
    from ctf_hunter_mcp import tools_crypto

    plaintext = "00112233445566778899aabbccddeeff"
    key = "000102030405060708090a0b0c0d0e0f"
    encrypted = tools_crypto.aes_crypt(plaintext, key=key, mode="ECB", action="encrypt", pad=False)
    assert encrypted["ok"]
    assert encrypted["output_hex"] == "69c4e0d86a7b0430d8cdb78070b4c55a"
    decrypted = tools_crypto.aes_crypt(encrypted["output_hex"], key=key, mode="ECB", action="decrypt")
    assert decrypted["output_hex"] == plaintext


def test_rsa_batch_gcd():
    from ctf_hunter_mcp import tools_crypto

    p, q, r = 1000003, 1000033, 1000037
    n1, n2 = p * q, q * r
    message = int.from_bytes(b"hi", "big")
    e = 65537
    result = tools_crypto.rsa_batch_gcd(
        [n1, n2], [e, e], [pow(message, e, n1), pow(message, e, n2)]
    )
    assert result["ok"] and result["factored"] == 2
    assert result["results"][0]["plaintext"]["text"] == "hi"
