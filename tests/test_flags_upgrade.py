"""Flag detection upgrade tests: obfuscation, escapes, fragments, streaming."""

from __future__ import annotations

from pathlib import Path

from ctf_hunter_mcp.flags import (
    decode_text,
    find_flags,
    reconstruct_fragments,
    scan_file,
    scan_text,
    strip_obfuscation,
)


def _values(items):
    return {item["value"] for item in items}


def test_escape_and_html_entity_decoders():
    escaped = r"\x66\x6c\x61\x67{escape_me_123}"  # flag{escape_me_123}
    assert "flag{escape_me_123}" in _values(scan_text(escaped, flag_regex=r"flag\{[^}]+\}"))
    html_encoded = "&#102;&#108;&#97;&#103;{entity_ok}"
    assert "flag{entity_ok}" in _values(scan_text(html_encoded, flag_regex=r"flag\{[^}]+\}"))
    unicode_escaped = r"\u0066\u006c\u0061\u0067{unicode_ok}"
    assert "flag{unicode_ok}" in _values(scan_text(unicode_escaped, flag_regex=r"flag\{[^}]+\}"))


def test_rot47_and_reverse_decoders():
    original = "flag{rot47_works}"
    rotated = "".join(
        chr(33 + ((ord(char) - 33 + 47) % 94)) if 33 <= ord(char) <= 126 else char
        for char in original
    )
    assert rotated != original
    assert original in _values(decode_text(rotated)[0]["flags"]) or any(
        original in _values(item["flags"]) for item in decode_text(rotated)
    )
    reversed_flag = "}esrever_si_siht{galf"
    assert "flag{this_is_reverse}" in _values(
        scan_text(reversed_flag, flag_regex=r"flag\{[^}]+\}")
    )
    expected = "flag{reversed_ok}"
    assert expected in _values(scan_text(expected[::-1], flag_regex=r"flag\{[^}]+\}"))


def test_zero_width_and_fullwidth_obfuscation():
    zero_width = "fl\u200bag{zw_ok123}"
    assert "flag{zw_ok123}" in _values(find_flags(zero_width))
    assert strip_obfuscation("fl\u200bag") == "flag"
    fullwidth = "ｆｌａｇ｛fullwidth_ok｝"
    found = find_flags(fullwidth)
    assert "flag{fullwidth_ok}" in _values(found)
    assert any("normalize_obfuscation" in item["transform_history"] for item in found)


def test_extra_patterns_and_transform_history():
    items = scan_text(
        "prefix COMP{abc_123} suffix",
        extra_patterns=[r"COMP\{[a-z0-9_]+\}"],
    )
    assert "COMP{abc_123}" in _values(items)
    item = next(entry for entry in items if entry["value"] == "COMP{abc_123}")
    assert item["transform_history"]
    assert item["pattern_index"] == 0


def test_reconstruct_fragments_across_permuted_parts():
    parts = [
        {"source": "part3.txt", "text": "part3: _end}"},
        {"source": "part1.txt", "text": "part1: flag{joined"},
        {"source": "part2.txt", "text": "part2: _middle"},
    ]
    found = reconstruct_fragments(parts, flag_regex=r"flag\{[a-z0-9_]+\}")
    assert "flag{joined_middle_end}" in _values(found)
    match = next(item for item in found if item["value"] == "flag{joined_middle_end}")
    assert match["method"] == "fragment_reconstruction"
    assert "fragment_join" in match["transform_history"]
    assert "part2.txt" in match["parts"]


def test_reconstruct_fragments_rejects_non_matching_join():
    parts = [
        {"source": "a.txt", "text": "notflag{abc"},
        {"source": "b.txt", "text": "def}"},
    ]
    found = reconstruct_fragments(parts, flag_regex=r"flag\{[a-z]+\}")
    assert found == []


def test_streaming_scan_handles_flag_across_chunk_boundary(tmp_path: Path):
    path = tmp_path / "big.bin"
    padding = b"A" * 4090
    flag = b"flag{stream_overlap_ok}"
    path.write_bytes(padding + flag + b"B" * 8192)
    found = scan_file(
        path,
        flag_regex=r"flag\{[a-z_]+\}",
        stream_threshold_bytes=1024,
        stream_chunk_bytes=4096,
    )
    assert "flag{stream_overlap_ok}" in _values(found)
    item = next(entry for entry in found if entry["value"] == "flag{stream_overlap_ok}")
    assert "stream_chunk" in item["transform_history"]
    assert item["offset"] == 4090


def test_scan_file_recovers_base64_inside_archive(tmp_path: Path):
    import base64
    import io
    import zipfile

    inner = base64.b64encode(b"flag{archived_base64_ok}").decode()
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("inner.txt", inner)
    path = tmp_path / "outer.zip"
    path.write_bytes(buffer.getvalue())
    found = scan_file(path, flag_regex=r"flag\{[a-z0-9_]+\}")
    assert "flag{archived_base64_ok}" in _values(found)
    item = next(entry for entry in found if entry["value"] == "flag{archived_base64_ok}")
    assert any(step in item["transform_history"] for step in ("base64", "raw_bytes"))
