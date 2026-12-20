"""Indexed PNG palette-mask OCR technique and token repair helpers."""

from __future__ import annotations

import hashlib
import io
from pathlib import Path

from PIL import Image

from ctf_hunter_mcp.config import Settings
from ctf_hunter_mcp.db import Database
from ctf_hunter_mcp.techniques.base import TechniqueContext
from ctf_hunter_mcp.techniques import stego


def _indexed_stream_bytes(palette: list[int], boxes: list[tuple[int, int]]) -> bytes:
    image = Image.new("P", (120, 20), 0)
    image.putpalette(palette)
    pixels = image.load()
    for start_x, start_y in boxes:
        for y in range(start_y, min(20, start_y + 6)):
            for x in range(start_x, min(120, start_x + 6)):
                pixels[x, y] = 1
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def _concatenated_png() -> bytes:
    palette = [200, 200, 200, 201, 200, 200]
    boxes = [(10, 5), (40, 5), (70, 5)]
    return b"".join(_indexed_stream_bytes(palette, boxes) for _ in range(3))


def test_token_options_repairs_ocr_confusions_into_digit_chunks():
    options = stego._token_options(["AeSfWc9UjN1x"])
    assert options
    best = options[0]
    assert best["token"] == "Ae5fWc9UjN1x"
    assert best["digits"] == ["5", "9", "1"]
    assert best["repairs"] == 1


def test_png_stream_split_and_component_filter():
    data = _concatenated_png()
    streams = stego._png_streams(data)
    assert len(streams) == 3
    assert all(stream.startswith(stego._PNG_SIG) for stream in streams)
    indices = Image.open(io.BytesIO(streams[0])).tobytes()
    mask = bytearray(1 if value == 1 else 0 for value in indices)
    components = stego._mask_components(mask, 120, 20)
    assert len(components) == 3
    assert all(len(component) == 36 for component in components)


def test_indexed_palette_mask_assembles_flag_from_ocr_tokens(tmp_path, monkeypatch):
    workspace = tmp_path / "workspace"
    attachments_dir = workspace / "attachments"
    attachments_dir.mkdir(parents=True)
    data = _concatenated_png()
    path = attachments_dir / "blank.png"
    path.write_bytes(data)
    settings = Settings(
        workspace=workspace,
        challenges_dir=tmp_path / "challenges",
        reports_dir=tmp_path / "reports",
        knowledge_dir=tmp_path / "knowledge",
        data_dir=tmp_path / "data",
        cache_dir=tmp_path / "cache",
        skill_sandbox=False,
        skill_host_fallback=True,
        analyzer_sandbox="off",
    )
    db = Database(settings.db_path)
    challenge = db.create_challenge(
        name="palette fixture",
        description="three concatenated indexed PNG streams with palette masks",
        category="stego",
        flag_regex=r"HackCTF\{[^}]+\}",
        target="",
        source_url="",
        platform_id="",
        hints=[],
        workspace=workspace,
        challenge_id="ch-palette-fixture",
    )
    attachments = [{
        "name": "blank.png",
        "stored_path": "attachments/blank.png",
        "sha256": hashlib.sha256(data).hexdigest(),
        "size": len(data),
        "kind": "image",
    }]
    tokens = iter([
        ["Qm8bZd3HsL6y"],
        ["Vg4nXr7KpT2w"],
        ["AeSfWc9UjN1x"],
    ])
    monkeypatch.setattr(
        stego, "_ocr_token_variants", lambda image, scratch: next(tokens)
    )
    context = TechniqueContext(
        settings=settings,
        db=db,
        challenge=challenge,
        attachments=attachments,
        classification={"primary": "stego", "secondary": ["forensics"]},
        run_id="run-palette-fixture",
        budget={},
    )
    result = stego.stego_indexed_palette_mask(context)
    assert result.status == "ok", result.error
    assert any(
        item["value"] == "HackCTF{jN1xpT2wZd3HVg4nAe5fsL6yXr7KQm8bWc9U}"
        for item in result.candidates
    ), result.candidates
    assert len(result.derived_files) == 3
