"""Khmer script detection, OCR, transliteration, and CTF slang lookup.

This module is intentionally focused on Khmer (not Thai): the AICA/Cambodian
challenge set uses Khmer neon text, and the useful path is
image -> Khmer OCR -> word segmentation -> romanization -> slang meaning.
"""

from __future__ import annotations

import itertools
import re
from pathlib import Path
from typing import Any

KHMER_RANGE = (0x1780, 0x17FF)
KHMER_RE = re.compile(r"[\u1780-\u17FF]+")
KHMER_CHAR_RE = re.compile(r"[\u1780-\u17FF]")

# Practical CTF-style transliteration, not a full academic romanization.
CONSONANTS = {
    "ក": "k", "ខ": "kh", "គ": "k", "ឃ": "kh", "ង": "ng",
    "ច": "ch", "ឆ": "chh", "ជ": "ch", "ឈ": "chh", "ញ": "nh",
    "ដ": "d", "ឋ": "th", "ឌ": "d", "ឍ": "th", "ណ": "n",
    "ត": "t", "ថ": "th", "ទ": "t", "ធ": "th", "ន": "n",
    "ប": "b", "ផ": "ph", "ព": "p", "ភ": "ph", "ម": "m",
    "យ": "y", "រ": "r", "ល": "l", "វ": "v", "ស": "s",
    "ហ": "h", "ឡ": "l", "អ": "a",
}
VOWELS = {
    "ា": "a", "ិ": "i", "ី": "i", "ឹ": "ue", "ឺ": "ue",
    "ុ": "u", "ូ": "u", "ួ": "uo", "ើ": "ae", "ឿ": "ue",
    "ៀ": "ie", "េ": "e", "ែ": "ae", "ៃ": "ai", "ោ": "o",
    "ៅ": "au", "ុំ": "om", "ំ": "m", "ះ": "h", "ៈ": "ah",
    "់": "", "៌": "", "៍": "", "៎": "", "៏": "", "័": "",
    "៑": "", "្": "", "៕": "!", "។": ".", "៖": ":",
    "ៗ": "etc", "៘": "...", "៙": "...", "៚": "...",
}
DIGITS = {
    "០": "0", "១": "1", "២": "2", "៣": "3", "៤": "4",
    "៥": "5", "៦": "6", "៧": "7", "៨": "8", "៩": "9",
}

# phrase/word -> romanization, meaning, variants (used for flag candidates)
LEXICON: list[dict[str, Any]] = [
    {
        "khmer": "ឡូយមែនប្រូ",
        "roman": "loy men bro",
        "meaning": "so cool, bro / awesome, bro",
        "variants": ["loymesbro", "loymenbro", "luymenbru"],
        "tags": ["slang", "phrase"],
    },
    {
        "khmer": "ឡូយ",
        "roman": "loy",
        "meaning": "cool / awesome / stylish (slang; also arrogant)",
        "variants": ["loy", "loi", "luy"],
        "tags": ["slang"],
    },
    {
        "khmer": "មែន",
        "roman": "men",
        "meaning": "really / truly",
        "variants": ["men", "mes", "maen"],
        "tags": ["grammar"],
    },
    {
        "khmer": "ប្រូ",
        "roman": "bro",
        "meaning": "bro",
        "variants": ["bro", "bru"],
        "tags": ["slang"],
    },
    {
        "khmer": "សួស្តី",
        "roman": "suostei",
        "meaning": "hello",
        "variants": ["suostei", "susdei", "sousdei"],
        "tags": ["greeting"],
    },
    {
        "khmer": "អរគុណ",
        "roman": "orkun",
        "meaning": "thank you",
        "variants": ["orkun", "awkoon"],
        "tags": ["greeting"],
    },
    {
        "khmer": "កម្ពុជា",
        "roman": "kampuchea",
        "meaning": "Cambodia",
        "variants": ["kampuchea", "cambodia"],
        "tags": ["place"],
    },
    {
        "khmer": "ភ្នំពេញ",
        "roman": "phnom penh",
        "meaning": "Phnom Penh",
        "variants": ["phnompenh"],
        "tags": ["place"],
    },
    {
        "khmer": "អង្គរវត្ត",
        "roman": "angkor wat",
        "meaning": "Angkor Wat",
        "variants": ["angkorwat"],
        "tags": ["place"],
    },
    {
        "khmer": "ខ្មែរ",
        "roman": "khmer",
        "meaning": "Khmer",
        "variants": ["khmer"],
        "tags": ["place", "people"],
    },
    {
        "khmer": "ស្រលាញ់",
        "roman": "srolanh",
        "meaning": "love",
        "variants": ["srolanh", "sralanh"],
        "tags": ["emotion"],
    },
    {
        "khmer": "ស្អាត",
        "roman": "sa'at",
        "meaning": "beautiful / clean",
        "variants": ["saat", "saart"],
        "tags": ["adjective"],
    },
    {
        "khmer": "ឆ្ងាញ់",
        "roman": "chhnganh",
        "meaning": "delicious",
        "variants": ["chhnganh", "chnganh"],
        "tags": ["adjective"],
    },
    {
        "khmer": "ល្អ",
        "roman": "la'or",
        "meaning": "good",
        "variants": ["laor", "lOr"],
        "tags": ["adjective"],
    },
    {
        "khmer": "មិន",
        "roman": "min",
        "meaning": "not",
        "variants": ["min"],
        "tags": ["grammar"],
    },
    {
        "khmer": "ទេ",
        "roman": "te",
        "meaning": "no / not",
        "variants": ["te", "dte"],
        "tags": ["grammar"],
    },
    {
        "khmer": "មែនទេ",
        "roman": "men te",
        "meaning": "really? / isn't it?",
        "variants": ["mente", "meste"],
        "tags": ["phrase"],
    },
    {
        "khmer": "អស្ចារ្យ",
        "roman": "ahsja",
        "meaning": "amazing / wonderful",
        "variants": ["ahsja", "ahchaa"],
        "tags": ["adjective"],
    },
    {
        "khmer": "កំពូល",
        "roman": "kamoul",
        "meaning": "top / best / peak",
        "variants": ["kamoul", "kmpoul"],
        "tags": ["adjective"],
    },
    {
        "khmer": "សាហាវ",
        "roman": "sahav",
        "meaning": "awesome / savage / intense",
        "variants": ["sahav", "sahao"],
        "tags": ["slang"],
    },
    {
        "khmer": "ណាស់",
        "roman": "nas",
        "meaning": "very / a lot",
        "variants": ["nas", "nah"],
        "tags": ["grammar"],
    },
    {
        "khmer": "បាទ",
        "roman": "bat",
        "meaning": "yes (male speaker)",
        "variants": ["bat"],
        "tags": ["greeting"],
    },
    {
        "khmer": "ចាស",
        "roman": "chas",
        "meaning": "yes (female speaker)",
        "variants": ["chas"],
        "tags": ["greeting"],
    },
    {
        "khmer": "សូម",
        "roman": "som",
        "meaning": "please",
        "variants": ["som"],
        "tags": ["grammar"],
    },
    {
        "khmer": "ជំរាបសួរ",
        "roman": "chumreap suor",
        "meaning": "hello (formal)",
        "variants": ["chumreapsuor", "jumreapsuor"],
        "tags": ["greeting"],
    },
    {
        "khmer": "រីករាយ",
        "roman": "rikreay",
        "meaning": "happy / joyful",
        "variants": ["rikreay", "rikreay"],
        "tags": ["emotion"],
    },
    {
        "khmer": "សប្បាយ",
        "roman": "sabbay",
        "meaning": "happy / fun",
        "variants": ["sabbay"],
        "tags": ["emotion"],
    },
    {
        "khmer": "សុខ",
        "roman": "sok",
        "meaning": "happy / healthy",
        "variants": ["sok"],
        "tags": ["emotion"],
    },
    {
        "khmer": "ជោគជ័យ",
        "roman": "chokchey",
        "meaning": "success / victory",
        "variants": ["chokchey"],
        "tags": ["noun"],
    },
    {
        "khmer": "សន្តិភាព",
        "roman": "santiphap",
        "meaning": "peace",
        "variants": ["santiphap"],
        "tags": ["noun"],
    },
    {
        "khmer": "សង្គ្រាម",
        "roman": "sangkream",
        "meaning": "war",
        "variants": ["sangkream"],
        "tags": ["noun"],
    },
    {
        "khmer": "ថ្ងៃ",
        "roman": "thngai",
        "meaning": "day",
        "variants": ["thngai"],
        "tags": ["time"],
    },
    {
        "khmer": "យប់",
        "roman": "yob",
        "meaning": "night",
        "variants": ["yob"],
        "tags": ["time"],
    },
    {
        "khmer": "ព្រឹក",
        "roman": "preuk",
        "meaning": "morning",
        "variants": ["preuk"],
        "tags": ["time"],
    },
    {
        "khmer": "ល្ងាច",
        "roman": "lngach",
        "meaning": "evening",
        "variants": ["lngach"],
        "tags": ["time"],
    },
    {
        "khmer": "ឆ្នាំ",
        "roman": "chhnam",
        "meaning": "year",
        "variants": ["chhnam"],
        "tags": ["time"],
    },
]


def contains_khmer(text: str) -> bool:
    return bool(KHMER_CHAR_RE.search(text or ""))


def khmer_ratio(text: str) -> float:
    if not text:
        return 0.0
    chars = [ch for ch in text if not ch.isspace()]
    if not chars:
        return 0.0
    return sum(1 for ch in chars if "\u1780" <= ch <= "\u17ff") / len(chars)


def _char_roman(ch: str) -> str:
    if ch in CONSONANTS:
        return CONSONANTS[ch]
    if ch in VOWELS:
        return VOWELS[ch]
    if ch in DIGITS:
        return DIGITS[ch]
    return ""


def _segments(text: str) -> list[dict[str, Any]]:
    """Greedy longest-match segmentation against the lexicon."""
    entries = sorted(LEXICON, key=lambda item: len(item["khmer"]), reverse=True)
    result: list[dict[str, Any]] = []
    i = 0
    while i < len(text):
        matched = None
        for entry in entries:
            if text.startswith(entry["khmer"], i):
                matched = entry
                break
        if matched:
            result.append(
                {
                    "khmer": matched["khmer"],
                    "roman": matched["roman"],
                    "meaning": matched["meaning"],
                    "variants": list(matched["variants"]),
                    "tags": list(matched.get("tags", [])),
                    "source": "lexicon",
                }
            )
            i += len(matched["khmer"])
            continue
        ch = text[i]
        roman = _char_roman(ch)
        if roman:
            result.append(
                {
                    "khmer": ch,
                    "roman": roman,
                    "meaning": "",
                    "variants": [roman] if roman else [""],
                    "tags": [],
                    "source": "char",
                }
            )
        i += 1
    return result


def decode_text(text: str, *, max_candidates: int = 64) -> dict[str, Any]:
    text = (text or "").strip()
    words = _segments(text)
    transliteration = " ".join(item["roman"] for item in words).strip()
    meanings = [item["meaning"] for item in words if item["meaning"]]
    variants_lists = [item["variants"] or [item["roman"]] for item in words]
    candidates: list[str] = []
    for combo in itertools.product(*variants_lists):
        candidate = "".join(combo).upper()
        if candidate and candidate not in candidates:
            candidates.append(candidate)
        if len(candidates) >= max_candidates:
            break
    # Full-phrase lexicon entries get priority.
    phrase_entries = [
        entry for entry in LEXICON
        if entry["khmer"] == text or entry["khmer"] in text and len(entry["khmer"]) >= len(text) - 2
    ]
    phrase_variants: list[str] = []
    for entry in sorted(phrase_entries, key=lambda item: len(item["khmer"]), reverse=True):
        for variant in entry["variants"]:
            value = variant.upper()
            if value not in phrase_variants:
                phrase_variants.append(value)
    candidates = list(dict.fromkeys(phrase_variants + candidates))
    return {
        "text": text,
        "detected": "khmer" if contains_khmer(text) else "unknown",
        "khmer_ratio": round(khmer_ratio(text), 3),
        "words": words,
        "transliteration": transliteration,
        "meanings": meanings,
        "meaning": "; ".join(dict.fromkeys(meanings)),
        "candidates": candidates[:max_candidates],
        "best_candidate": candidates[0] if candidates else "",
    }


def decode_image(
    path: Path,
    *,
    cache_dir: Path,
    psm: int = 6,
    crop: list[int] | None = None,
    rectify: list[float] | None = None,
    download_langs: bool = True,
    max_side: int = 2000,
    max_candidates: int = 64,
) -> dict[str, Any]:
    """OCR a Khmer image and decode the best line."""
    from . import geolocation as geo

    ocr = geo.ocr_image(
        path,
        cache_dir=cache_dir,
        langs="khm",
        psm=psm,
        rectify=rectify,
        crop=crop,
        download_langs=download_langs,
        max_side=max_side,
        variant_limit=3,
    )
    if not ocr.get("ok"):
        return {"ok": False, "ocr": ocr, "error": ocr.get("error", "OCR failed")}
    texts = []
    best = ocr.get("best") or {}
    if best.get("text"):
        texts.append(best["text"])
    for variant in ocr.get("variants") or []:
        value = variant.get("text")
        if value and value not in texts:
            texts.append(value)
    decoded = []
    for value in texts[:5]:
        item = decode_text(value, max_candidates=max_candidates)
        item["ocr_variant"] = value
        decoded.append(item)
    decoded.sort(key=lambda item: (item["khmer_ratio"], len(item["candidates"]), item["text"]), reverse=True)
    return {
        "ok": True,
        "ocr": ocr,
        "languages": "khm",
        "decoded": decoded,
        "best": decoded[0] if decoded else None,
    }


def lexicon(query: str = "", limit: int = 200) -> list[dict[str, Any]]:
    query = (query or "").lower().strip()
    items = LEXICON
    if query:
        items = [
            item for item in items
            if query in item["khmer"]
            or query in item["roman"].lower()
            or query in item["meaning"].lower()
            or any(query in tag for tag in item.get("tags", []))
        ]
    return items[: max(1, min(limit, 500))]
