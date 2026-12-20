"""Classical cipher solvers: Caesar, affine, Vigenere, rail fence, ROT47.

The technique registry sweeps Caesar/Atbash/Morse/Bacon. This module adds the
ones that need scoring or key recovery: affine brute force, Vigenere key-length
detection and column recovery, rail-fence brute force, and ROT47.
"""

from __future__ import annotations

import math
import re
import string
from typing import Any

ENGLISH = {
    "A": 8.167, "B": 1.492, "C": 2.782, "D": 4.253, "E": 12.702, "F": 2.228,
    "G": 2.015, "H": 6.094, "I": 6.966, "J": 0.153, "K": 0.772, "L": 4.025,
    "M": 2.406, "N": 6.749, "O": 7.507, "P": 1.929, "Q": 0.095, "R": 5.987,
    "S": 6.327, "T": 9.056, "U": 2.758, "V": 0.978, "W": 2.360, "X": 0.150,
    "Y": 1.974, "Z": 0.074,
}
COMMON_WORDS = [
    "the", "and", "that", "with", "this", "you", "for", "are", "not", "have",
    "from", "flag", "ctf", "secret", "congratulations", "password", "cipher",
    "plaintext", "key", "attack", "the", "was", "his", "her", "they", "will",
]


def _letters(text: str) -> str:
    return "".join(char for char in text.upper() if "A" <= char <= "Z")


def english_score(text: str) -> float:
    values = _letters(text)
    if not values:
        return -1e9
    counts = {letter: 0 for letter in string.ascii_uppercase}
    for char in values:
        counts[char] += 1
    length = len(values)
    score = 0.0
    for letter, expected in ENGLISH.items():
        observed = counts[letter] / length * 100.0
        score -= abs(observed - expected) / (expected or 1.0)
    lowered = text.lower()
    score += sum(lowered.count(word) for word in COMMON_WORDS) * 2.0
    score += lowered.count(" ") / max(1, len(text)) * 20.0
    return round(score, 3)


def caesar(text: str, shift: int) -> str:
    output = []
    for char in text:
        if "A" <= char <= "Z":
            output.append(chr((ord(char) - 65 + shift) % 26 + 65))
        elif "a" <= char <= "z":
            output.append(chr((ord(char) - 97 + shift) % 26 + 97))
        else:
            output.append(char)
    return "".join(output)


def caesar_bruteforce(text: str) -> list[dict[str, Any]]:
    results = []
    for shift in range(26):
        decoded = caesar(text, shift)
        results.append({"shift": shift, "plaintext": decoded, "score": english_score(decoded)})
    results.sort(key=lambda item: item["score"], reverse=True)
    return results


def atbash(text: str) -> str:
    return text.translate(str.maketrans(
        string.ascii_uppercase + string.ascii_lowercase,
        string.ascii_uppercase[::-1] + string.ascii_lowercase[::-1],
    ))


def rot47(text: str) -> str:
    output = []
    for char in text:
        code = ord(char)
        if 33 <= code <= 126:
            output.append(chr(33 + (code - 33 + 47) % 94))
        else:
            output.append(char)
    return "".join(output)


def affine_decrypt(text: str, a: int, b: int) -> str:
    try:
        inverse = pow(a, -1, 26)
    except ValueError:
        return ""
    output = []
    for char in text:
        if "A" <= char <= "Z":
            output.append(chr((inverse * (ord(char) - 65 - b)) % 26 + 65))
        elif "a" <= char <= "z":
            output.append(chr((inverse * (ord(char) - 97 - b)) % 26 + 97))
        else:
            output.append(char)
    return "".join(output)


def affine_bruteforce(text: str) -> list[dict[str, Any]]:
    results = []
    for a in (1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25):
        for b in range(26):
            decoded = affine_decrypt(text, a, b)
            results.append({"a": a, "b": b, "plaintext": decoded, "score": english_score(decoded)})
    results.sort(key=lambda item: item["score"], reverse=True)
    return results


def _index_of_coincidence(values: str) -> float:
    if len(values) < 2:
        return 0.0
    counts = {letter: values.count(letter) for letter in set(values)}
    total = len(values)
    return sum(count * (count - 1) for count in counts.values()) / (total * (total - 1))


def _chi_square(values: str) -> float:
    if not values:
        return 1e9
    total = len(values)
    score = 0.0
    for letter, expected in ENGLISH.items():
        observed = values.count(letter)
        expected_count = total * expected / 100.0
        score += (observed - expected_count) ** 2 / (expected_count or 1.0)
    return score


def vigenere_decrypt(text: str, key: str) -> str:
    key_letters = _letters(key)
    if not key_letters:
        return text
    output = []
    index = 0
    for char in text:
        if "A" <= char <= "Z":
            shift = ord(key_letters[index % len(key_letters)]) - 65
            output.append(chr((ord(char) - 65 - shift) % 26 + 65))
            index += 1
        elif "a" <= char <= "z":
            shift = ord(key_letters[index % len(key_letters)]) - 65
            output.append(chr((ord(char) - 97 - shift) % 26 + 97))
            index += 1
        else:
            output.append(char)
    return "".join(output)


def vigenere_crack(text: str, max_key: int = 20) -> list[dict[str, Any]]:
    letters = _letters(text)
    if len(letters) < 12:
        return []
    ranked_lengths = []
    for length in range(1, max(1, min(max_key, len(letters) // 3)) + 1):
        columns = [letters[index::length] for index in range(length)]
        ic = sum(_index_of_coincidence(column) for column in columns) / length
        ranked_lengths.append((abs(ic - 0.066), ic, length))
    ranked_lengths.sort()
    results = []
    for _, ic, length in ranked_lengths[:6]:
        key = []
        for column_index in range(length):
            column = letters[column_index::length]
            best_shift, best_score = 0, 1e18
            for shift in range(26):
                shifted = "".join(chr((ord(char) - 65 - shift) % 26 + 65) for char in column)
                score = _chi_square(shifted)
                if score < best_score:
                    best_shift, best_score = shift, score
            key.append(chr(65 + best_shift))
        key_text = "".join(key)
        # An over-estimated key length repeats the real key plus junk. Score every
        # prefix so the true (shorter) key wins on the full plaintext.
        for prefix_length in range(1, length + 1):
            prefix = key_text[:prefix_length]
            plaintext = vigenere_decrypt(text, prefix)
            results.append({
                "key": prefix,
                "key_length": prefix_length,
                "index_of_coincidence": round(ic, 4),
                "plaintext": plaintext,
                "score": english_score(plaintext),
            })
    deduped: dict[str, dict[str, Any]] = {}
    for item in results:
        current = deduped.get(item["key"])
        if current is None or item["score"] > current["score"]:
            deduped[item["key"]] = item
    results = sorted(deduped.values(), key=lambda item: item["score"], reverse=True)
    return results


def rail_fence_decrypt(text: str, rails: int) -> str:
    if rails <= 1:
        return text
    pattern = []
    rail = 0
    direction = 1
    for _ in text:
        pattern.append(rail)
        if rail == 0:
            direction = 1
        elif rail == rails - 1:
            direction = -1
        rail += direction
    order = sorted(range(len(text)), key=lambda index: (pattern[index], index))
    result = [""] * len(text)
    for char, index in zip(text, order):
        result[index] = char
    return "".join(result)


def rail_fence_bruteforce(text: str, max_rails: int = 12) -> list[dict[str, Any]]:
    results = []
    for rails in range(2, max(2, min(max_rails, len(text))) + 1):
        decoded = rail_fence_decrypt(text, rails)
        results.append({"rails": rails, "plaintext": decoded, "score": english_score(decoded)})
    results.sort(key=lambda item: item["score"], reverse=True)
    return results


def find_candidates(text: str) -> list[str]:
    return list(dict.fromkeys(re.findall(r"[A-Za-z0-9_]{2,}\{[^}\r\n]{1,300}\}", text or "")))[:20]


def vigenere_encrypt(text: str, key: str) -> str:
    key_letters = _letters(key)
    if not key_letters:
        return text
    output = []
    index = 0
    for char in text:
        if "A" <= char <= "Z":
            shift = ord(key_letters[index % len(key_letters)]) - 65
            output.append(chr((ord(char) - 65 + shift) % 26 + 65))
            index += 1
        elif "a" <= char <= "z":
            shift = ord(key_letters[index % len(key_letters)]) - 65
            output.append(chr((ord(char) - 97 + shift) % 26 + 97))
            index += 1
        else:
            output.append(char)
    return "".join(output)
