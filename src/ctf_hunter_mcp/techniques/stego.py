"""Steganography techniques for images, audio, and metadata."""

from __future__ import annotations

import hashlib
import io
import itertools
import re
import shutil
import struct
import tempfile
import wave
from collections import Counter
from pathlib import Path

from PIL import Image, ImageOps

from ..analyzer_sandbox import run_analyzer_command
from ..flags import strings_from_bytes
from .base import TechniqueContext, register, text_sources


def _image_files(ctx: TechniqueContext) -> list[tuple[dict, Path]]:
    items = []
    for attachment in ctx.all_files():
        path = ctx.attachment_path(attachment)
        if path.is_file() and path.suffix.lower() in {".png", ".bmp", ".gif", ".jpg", ".jpeg", ".webp", ".tif", ".tiff"}:
            items.append((attachment, path))
    return items


def _wav_files(ctx: TechniqueContext) -> list[tuple[dict, Path]]:
    return [
        (item, ctx.attachment_path(item))
        for item in ctx.all_files()
        if item.get("name", "").lower().endswith(".wav")
    ]


def _pixel_values(image: Image.Image):
    getter = getattr(image, "get_flattened_data", None)
    return getter() if getter is not None else image.getdata()


def _bits_to_bytes(bits: list[int]) -> bytes:
    usable = len(bits) - len(bits) % 8
    return bytes(
        sum(bits[index + offset] << (7 - offset) for offset in range(8))
        for index in range(0, usable, 8)
    )


_PNG_SIG = b"\x89PNG\r\n\x1a\n"
_OCR_ALNUMS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
_DIGIT_REPAIRS: dict[str, tuple[str, ...]] = {
    "S": ("5",), "s": ("5",),
    "I": ("1",), "l": ("1",), "i": ("1",), "|": ("1",),
    "Z": ("2",), "z": ("2",),
    "d": ("4",),
    "G": ("6",),
    "T": ("7",), "t": ("7",),
    "B": ("8",),
    "g": ("9",), "q": ("9",),
}


def _png_streams(data: bytes) -> list[bytes]:
    """Split concatenated PNG streams using chunk lengths (not naive IEND scan)."""
    streams: list[bytes] = []
    start = 0
    while True:
        offset = data.find(_PNG_SIG, start)
        if offset < 0:
            break
        pos = offset + len(_PNG_SIG)
        end = None
        while pos + 12 <= len(data):
            length = struct.unpack(">I", data[pos : pos + 4])[0]
            chunk_type = data[pos + 4 : pos + 8]
            next_pos = pos + 12 + length
            if next_pos > len(data):
                break
            pos = next_pos
            if chunk_type == b"IEND":
                end = pos
                break
        if end is None:
            break
        streams.append(data[offset:end])
        start = end
    return streams


def _mask_components(mask: bytearray, width: int, height: int) -> list[list[int]]:
    """Return 8-connected components of set pixels as lists of flat indices."""
    seen = bytearray(len(mask))
    components: list[list[int]] = []
    for start in range(len(mask)):
        if not mask[start] or seen[start]:
            continue
        stack = [start]
        seen[start] = 1
        pixels: list[int] = []
        while stack:
            index = stack.pop()
            pixels.append(index)
            y, x = divmod(index, width)
            for dy in (-1, 0, 1):
                ny = y + dy
                if ny < 0 or ny >= height:
                    continue
                for dx in (-1, 0, 1):
                    nx = x + dx
                    if nx < 0 or nx >= width:
                        continue
                    neighbour = ny * width + nx
                    if mask[neighbour] and not seen[neighbour]:
                        seen[neighbour] = 1
                        stack.append(neighbour)
        components.append(pixels)
    return components


def _render_component_mask(
    components: list[list[int]], width: int, height: int, min_area: int
) -> Image.Image | None:
    pixels = [pixel for comp in components if len(comp) >= min_area for pixel in comp]
    if not pixels:
        return None
    xs = [pixel % width for pixel in pixels]
    ys = [pixel // width for pixel in pixels]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    image = Image.new("L", (x1 - x0 + 1, y1 - y0 + 1), 255)
    px = image.load()
    for pixel in pixels:
        y, x = divmod(pixel, width)
        px[x - x0, y - y0] = 0
    return image


def _ocr_token_variants(image: Image.Image, scratch: Path) -> list[str]:
    """OCR a cleaned mask image at several scales and return alphanumeric tokens."""
    tokens: list[str] = []
    for scale in (2, 3, 4, 5):
        scaled = image.resize(
            (image.width * scale, image.height * scale),
            Image.Resampling.LANCZOS,
        )
        padded = ImageOps.expand(scaled, border=30, fill=255)
        path = scratch / f"ocr-{scale}.png"
        padded.save(path)
        proc = run_analyzer_command(
            [
                "tesseract",
                str(path),
                "stdout",
                "--psm",
                "7",
                "-c",
                f"tessedit_char_whitelist={_OCR_ALNUMS}",
                "-c",
                "load_system_dawg=0",
                "-c",
                "load_freq_dawg=0",
            ],
            timeout=25,
            text=True,
        )
        if proc["returncode"] != 0:
            continue
        for line in str(proc.get("stdout") or "").splitlines():
            normalized = re.sub(r"[^A-Za-z0-9]", "", line)
            if 8 <= len(normalized) <= 14 and normalized not in tokens:
                tokens.append(normalized)
        # Stop as soon as we have an exact (unrepaired) chunk-valid token;
        # otherwise keep trying scales so repaired OCR variants compete by
        # repair count and digit coverage.
        if any(option["repairs"] == 0 for option in _token_options(tokens, width=12)):
            break
    return tokens


def _chunk_options(chunk: str) -> list[tuple[str, str, int]]:
    """Return possible 4-char chunks with exactly one digit 1..9."""
    digits = [char for char in chunk if char in "123456789"]
    if len(digits) == 1:
        return [(chunk, digits[0], 0)]
    if len(digits) != 0:
        return []
    options: list[tuple[str, str, int]] = []
    for index, char in enumerate(chunk):
        for digit in _DIGIT_REPAIRS.get(char, ()):
            repaired = chunk[:index] + digit + chunk[index + 1 :]
            options.append((repaired, digit, 1))
    return options


def _token_options(raw_tokens: list[str], *, width: int = 12) -> list[dict]:
    """Repair OCR tokens into 4-char chunks, each holding one distinct digit."""
    options: dict[str, dict] = {}
    if width % 4:
        return []
    chunk_count = width // 4
    for raw in raw_tokens:
        if len(raw) != width:
            continue
        per_chunk = [_chunk_options(raw[i : i + 4]) for i in range(0, width, 4)]
        if any(not chunk for chunk in per_chunk):
            continue
        for combo in itertools.product(*per_chunk):
            chunks = [item[0] for item in combo]
            digits = [item[1] for item in combo]
            if len(set(digits)) != chunk_count:
                continue
            repairs = sum(item[2] for item in combo)
            token = "".join(chunks)
            existing = options.get(token)
            if existing is None or repairs < existing["repairs"]:
                options[token] = {
                    "token": token,
                    "chunks": chunks,
                    "digits": digits,
                    "repairs": repairs,
                    "raw": raw,
                }
    return sorted(
        options.values(),
        key=lambda item: (item["repairs"], -len(item["raw"]), item["token"]),
    )


def _indexed_mask_tokens(data: bytes, scratch: Path) -> list[dict]:
    streams = _png_streams(data) or [data]
    results: list[dict] = []
    for stream_index, stream in enumerate(streams[:8]):
        try:
            image = Image.open(io.BytesIO(stream))
            image.load()
        except (OSError, ValueError):
            continue
        if image.mode != "P" or image.width * image.height > 4_000_000:
            continue
        width, height = image.size
        indices = image.tobytes()
        counts = Counter(indices)
        if len(counts) < 2 or len(counts) > 4:
            continue
        total = width * height
        # Text masks from palette-index stego are a minority index on a flat bg.
        for target_index, count in counts.most_common()[1:]:
            if count / max(1, total) < 0.002 or count / max(1, total) > 0.45:
                continue
            mask = bytearray(1 if value == target_index else 0 for value in indices)
            components = _mask_components(mask, width, height)
            if len(components) < 3:
                continue
            tokens: list[str] = []
            rendered: Image.Image | None = None
            for min_area in (2, 6):
                rendered = _render_component_mask(components, width, height, min_area)
                if rendered is None:
                    break
                tokens = _ocr_token_variants(rendered, scratch)
                if _token_options(tokens):
                    break
            token_options = _token_options(tokens)
            if token_options:
                results.append(
                    {
                        "stream": stream_index,
                        "index": int(target_index),
                        "tokens": tokens,
                        "options": token_options,
                        "width": width,
                        "height": height,
                        "components": len(components),
                        "mask": rendered,
                    }
                )
                break
    return results


def _flag_prefix(flag_regex: str) -> str:
    match = re.match(r"^\^?([A-Za-z0-9_.-]+)", flag_regex or "")
    return match.group(1) if match else ""


@register(
    id="stego.indexed_palette_mask",
    title="Indexed PNG palette-mask OCR",
    categories=["stego", "forensics"],
    priority=94,
    cost=2,
    description=(
        "Render palette-index masks from indexed PNGs (including concatenated "
        "PNG streams), remove isolated pixels, OCR the hidden text, and order "
        "4-character chunks that each contain one digit 1..9."
    ),
)
def stego_indexed_palette_mask(ctx: TechniqueContext):
    files = [
        (attachment, path)
        for attachment, path in _image_files(ctx)
        if path.suffix.lower() == ".png"
    ]
    if not files:
        return ctx.result(
            "stego.indexed_palette_mask",
            status="no_signal",
            summary="No PNG attachments for palette-mask analysis.",
        )
    import tempfile

    found_streams: list[dict] = []
    attempts: list[dict] = []
    derived: list[str] = []
    with tempfile.TemporaryDirectory(prefix="ctf-palette-ocr-") as tmp:
        scratch = Path(tmp)
        for attachment, path in files[:10]:
            try:
                data = path.read_bytes()
            except OSError as exc:
                attempts.append({"file": attachment["name"], "error": str(exc)})
                continue
            try:
                streams = _indexed_mask_tokens(data, scratch)
            except Exception as exc:  # noqa: BLE001 - stego must not crash the run
                attempts.append({"file": attachment["name"], "error": str(exc)})
                continue
            for item in streams:
                item["file"] = attachment["name"]
                found_streams.append(item)
                if item.get("mask") is not None:
                    buffer = io.BytesIO()
                    item["mask"].save(buffer, format="PNG")
                    try:
                        saved = ctx.save_artifact(
                            f"palette-mask-{Path(attachment['name']).stem}-{item['stream']}.png",
                            buffer.getvalue(),
                        )
                        derived.append(str(saved))
                    except Exception:
                        pass
            attempts.append(
                {
                    "file": attachment["name"],
                    "streams": len(_png_streams(data)) or 1,
                    "mask_streams": len(streams),
                    "tokens": [
                        {"stream": item["stream"], "variant_tokens": item["tokens"]}
                        for item in streams
                    ],
                }
            )

    candidates: list[dict] = []
    assembly: list[dict] = []
    # Find a combination where one token is chosen per mask stream and the
    # nine 4-char chunks carry digits 1..9 exactly once.
    per_stream_options = [
        item["options"][:5] for item in found_streams if item.get("options")
    ]
    if per_stream_options and len(per_stream_options) <= 4:
        best: tuple[int, list[dict], list[dict]] | None = None
        for combo in itertools.product(*per_stream_options):
            chunks: list[tuple[str, str]] = []
            for option in combo:
                for chunk, digit in zip(option["chunks"], option["digits"]):
                    chunks.append((digit, chunk))
            digits = [digit for digit, _chunk in chunks]
            if len(chunks) != 9 or sorted(digits) != list("123456789"):
                continue
            repairs = sum(option["repairs"] for option in combo)
            if best is None or repairs < best[0]:
                best = (repairs, chunks, list(combo))
        if best is not None:
            _repairs, chunks, chosen = best
            ordered = sorted(chunks, key=lambda item: int(item[0]))
            body = "".join(chunk for _digit, chunk in ordered)
            prefix = _flag_prefix(ctx.flag_regex)
            candidate = f"{prefix}{{{body}}}" if prefix else body
            valid_shape = True
            if ctx.flag_regex:
                try:
                    valid_shape = bool(re.fullmatch(ctx.flag_regex, candidate))
                except re.error:
                    valid_shape = True
            assembly = [
                {
                    "digit": digit,
                    "chunk": chunk,
                    "stream": index,
                }
                for index, option in enumerate(chosen)
                for digit, chunk in zip(option["digits"], option["chunks"])
            ]
            if valid_shape and prefix:
                source = (
                    "palette-index mask OCR; 4-char chunks ordered by digit 1..9"
                )
                evidence = [
                    {
                        "type": "evidence",
                        "source": f"attachment:{found_streams[0]['file']} palette masks",
                        "value": (
                            "OCR variants: "
                            + "; ".join(
                                f"stream {item['stream']}={item['tokens']}"
                                for item in found_streams
                            )
                            + f"; assembled body {body} ordered by digits "
                            + ",".join(str(item["digit"]) for item in assembly)
                        ),
                        "method": (
                            "PNG stream split + palette-index mask filtering + "
                            "tesseract OCR + 4-char digit ordering"
                        ),
                    }
                ]
                record = ctx.add_candidate(
                    candidate,
                    source=source,
                    method="palette-index stego + OCR + digit-ordered chunks",
                    confidence=0.86,
                    evidence=evidence,
                )
                candidates.append(
                    {
                        "value": candidate,
                        "source": source,
                        "method": record.get("method", ""),
                        "confidence": float(record.get("confidence", 0.86)),
                        "evidence": evidence,
                    }
                )
            ctx.add_finding(
                "palette_mask",
                str(ctx.challenge.get("id", "")),
                f"attachment:{found_streams[0]['file']}",
                confidence=0.85,
                metadata={
                    "tokens": [item["token"] for item in chosen],
                    "chunks_ordered": assembly,
                    "body": body,
                    "candidate": candidate if valid_shape else "",
                },
            )

    if not found_streams:
        return ctx.result(
            "stego.indexed_palette_mask",
            status="no_signal",
            summary="No indexed-palette mask text recovered from PNG attachments.",
            output={"attempts": attempts[:20]},
        )
    return ctx.result(
        "stego.indexed_palette_mask",
        summary=(
            f"Palette mask OCR recovered {len(found_streams)} token stream(s); "
            f"{len(candidates)} candidate(s)."
        ),
        output={
            "attempts": attempts[:20],
            "tokens": [
                {
                    "stream": item["stream"],
                    "file": item["file"],
                    "variants": item["tokens"],
                    "options": [
                        {
                            "token": option["token"],
                            "digits": option["digits"],
                            "repairs": option["repairs"],
                        }
                        for option in item["options"][:5]
                    ],
                }
                for item in found_streams
            ],
            "assembly": assembly,
        },
        candidates=candidates,
        derived_files=derived,
    )


@register(
    id="stego.image_lsb",
    title="Image LSB extraction",
    categories=["stego", "forensics"],
    priority=93,
    cost=2,
    description="Extract bit planes 0-2 from RGB channels and scan the payload.",
)
def stego_image_lsb(ctx: TechniqueContext):
    files = _image_files(ctx)
    if not files:
        return ctx.result("stego.image_lsb", status="no_signal", summary="No image attachments.")
    candidates = []
    attempts = []
    for attachment, path in files:
        try:
            with Image.open(path) as image:
                image = image.convert("RGB")
                width, height = image.size
                if width * height > 12_000_000:
                    attempts.append({"file": attachment["name"], "error": "image too large for LSB sweep"})
                    continue
                pixels = list(_pixel_values(image))[:2_000_000]
        except (OSError, ValueError) as exc:
            attempts.append({"file": attachment["name"], "error": str(exc)})
            continue
        if width * height > 40_000_000:
            attempts.append({"file": attachment["name"], "error": "image too large for LSB sweep"})
            continue
        for bit in (0, 1, 2):
            for channels in ("rgb", "r", "g", "b"):
                selected = {"r": 0, "g": 1, "b": 2}
                bits = []
                for pixel in pixels[:2_000_000]:
                    for channel in channels:
                        bits.append((pixel[selected[channel]] >> bit) & 1)
                    if len(bits) >= 64_000 * 8:
                        break
                payload = _bits_to_bytes(bits)
                text = payload.decode("latin-1", errors="ignore")
                if not text.strip() or len(text.strip()) < 4:
                    continue
                source = f"lsb:{attachment['name']}:bit{bit}:{channels}"
                found = ctx.scan_data(payload, source)
                if found:
                    candidates.extend(found)
                    attempts.append({"file": attachment["name"], "bit": bit, "channels": channels,
                                     "preview": text[:500], "candidates": found})
                elif bit == 0 and channels == "rgb":
                    ctx.add_finding("lsb_payload", attachment["name"], source, confidence=0.45,
                                    metadata={"preview": text[:500]})
        ctx.add_finding("image", attachment["name"], f"attachment:{attachment['name']}",
                        confidence=0.7, metadata={"width": width, "height": height})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "stego.image_lsb",
        summary=f"LSB sweep over {len(files)} image(s); {len(unique)} candidate(s).",
        output={"attempts": attempts[:30]},
        candidates=list(unique.values()),
    )


@register(
    id="stego.audio_lsb",
    title="Audio LSB extraction",
    categories=["stego", "forensics"],
    priority=88,
    cost=2,
    description="Extract least-significant bits from 8/16-bit PCM WAV samples.",
)
def stego_audio_lsb(ctx: TechniqueContext):
    files = _wav_files(ctx)
    if not files:
        return ctx.result("stego.audio_lsb", status="no_signal", summary="No WAV attachments.")
    candidates = []
    attempts = []
    for attachment, path in files:
        try:
            with wave.open(str(path), "rb") as handle:
                width = handle.getsampwidth()
                frames = handle.readframes(handle.getnframes())
                params = {"channels": handle.getnchannels(), "rate": handle.getframerate(),
                          "frames": handle.getnframes(), "sample_width": width}
        except (wave.Error, OSError) as exc:
            attempts.append({"file": attachment["name"], "error": str(exc)})
            continue
        if width == 2:
            values = list(struct.unpack("<" + "h" * (len(frames) // 2), frames[: len(frames) // 2 * 2]))
            values = [value & 0xFFFF for value in values]
        elif width == 1:
            values = list(frames)
        else:
            attempts.append({"file": attachment["name"], "error": f"unsupported sample width {width}"})
            continue
        for bit in (0, 1, 2):
            bits = [(value >> bit) & 1 for value in values[: 64_000 * 8]]
            payload = _bits_to_bytes(bits)
            text = payload.decode("latin-1", errors="ignore")
            if len(text.strip()) < 4:
                continue
            source = f"wav-lsb:{attachment['name']}:bit{bit}"
            found = ctx.scan_data(payload, source)
            if found:
                candidates.extend(found)
                attempts.append({"file": attachment["name"], "bit": bit, "preview": text[:500], "candidates": found})
        ctx.add_finding("audio", attachment["name"], f"attachment:{attachment['name']}",
                        confidence=0.7, metadata=params)
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "stego.audio_lsb",
        summary=f"Audio LSB sweep over {len(files)} file(s); {len(unique)} candidate(s).",
        output={"attempts": attempts},
        candidates=list(unique.values()),
    )


@register(
    id="stego.png_chunks",
    title="PNG chunk and text metadata",
    categories=["stego", "forensics"],
    priority=85,
    cost=1,
    description="Read IHDR, tEXt/zTXt/iTXt chunks, and data after IEND.",
)
def stego_png_chunks(ctx: TechniqueContext):
    files = [(item, ctx.attachment_path(item)) for item in ctx.all_files() if item.get("name", "").lower().endswith(".png")]
    if not files:
        return ctx.result("stego.png_chunks", status="no_signal", summary="No PNG files.")
    candidates = []
    chunks_found = []
    for attachment, path in files:
        data = path.read_bytes()
        if not data.startswith(b"\x89PNG\r\n\x1a\n"):
            continue
        offset = 8
        chunks = []
        while offset + 12 <= len(data) and len(chunks) < 200:
            length = struct.unpack(">I", data[offset:offset + 4])[0]
            chunk_type = data[offset + 4:offset + 8]
            if length > len(data):
                break
            chunk_data = data[offset + 8:offset + 8 + length]
            chunks.append({"type": chunk_type.decode("latin-1", errors="replace"), "length": length})
            if chunk_type in (b"tEXt", b"zTXt", b"iTXt"):
                raw = chunk_data
                if chunk_type == b"zTXt":
                    try:
                        import zlib

                        raw = zlib.decompress(raw.split(b"\x00", 1)[1])
                    except (IndexError, zlib.error):
                        raw = b""
                text = raw.decode("latin-1", errors="replace")
                candidates.extend(ctx.scan_text(text, f"png-chunk:{attachment['name']}:{chunk_type.decode()}"))
                ctx.add_finding("png_text", attachment["name"], f"png:{attachment['name']}",
                                confidence=0.6, metadata={"text": text[:2000]})
            if chunk_type == b"IEND":
                trailing = data[offset + 12:]
                if trailing.strip(b"\x00\r\n \t"):
                    artifact = ctx.save_artifact(f"{path.stem}-after-iend.bin", trailing)
                    candidates.extend(ctx.scan_path(artifact, f"png-after-iend:{attachment['name']}"))
                    chunks_found.append({"file": attachment["name"], "trailing_bytes": len(trailing)})
                break
            offset += 12 + length
        chunks_found.append({"file": attachment["name"], "chunks": chunks[:50]})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "stego.png_chunks",
        summary=f"Parsed {len(files)} PNG(s); {len(unique)} candidate(s).",
        output={"pngs": chunks_found},
        candidates=list(unique.values()),
    )


@register(
    id="stego.zsteg",
    title="zsteg automated stego sweep",
    categories=["stego"],
    priority=80,
    cost=3,
    description="Run zsteg -a on PNG/BMP images when installed.",
)
def stego_zsteg(ctx: TechniqueContext):
    if not shutil.which("zsteg"):
        return ctx.result("stego.zsteg", status="skipped", summary="zsteg is not installed.")
    files = [(item, ctx.attachment_path(item)) for item in ctx.all_files()
             if item.get("name", "").lower().endswith((".png", ".bmp"))]
    if not files:
        return ctx.result("stego.zsteg", status="no_signal", summary="No PNG/BMP files.")
    candidates = []
    runs = []
    for attachment, path in files[:5]:
        result = ctx.run_command(["zsteg", "-a", str(path)], timeout=120)
        text = result.get("stdout", "") + "\n" + result.get("stderr", "")
        candidates.extend(ctx.scan_text(text, f"zsteg:{attachment['name']}"))
        runs.append({"file": attachment["name"], "returncode": result.get("returncode"), "preview": text[:5000]})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "stego.zsteg",
        summary=f"zsteg sweep finished; {len(unique)} candidate(s).",
        output={"runs": runs},
        candidates=list(unique.values()),
    )


@register(
    id="stego.steghide",
    title="steghide passphrase extraction",
    categories=["stego"],
    priority=88,
    cost=2,
    description=(
        "Derive steghide passphrases from the image filename, challenge context, "
        "and common wordlists; extract embedded payloads and scan them."
    ),
)
def stego_steghide(ctx: TechniqueContext):
    if not shutil.which("steghide"):
        return ctx.result("stego.steghide", status="skipped", summary="steghide is not installed.")
    files = [(item, ctx.attachment_path(item)) for item in ctx.all_files()
             if item.get("name", "").lower().endswith((".jpg", ".jpeg", ".bmp", ".wav", ".au"))]
    if not files:
        return ctx.result("stego.steghide", status="no_signal", summary="No steghide-compatible files.")
    context_words: list[str] = []
    for _, text in text_sources(ctx)[:2]:
        context_words.extend(
            re.findall(r"[A-Za-z0-9_!@#$%^&*.-]{3,32}", text[:20_000])[:80]
        )
    name_words = re.findall(r"[A-Za-z0-9]{3,32}", str(ctx.challenge.get("name") or ""))[:40]
    candidates = []
    runs = []
    for attachment, path in files[:5]:
        passwords: list[str] = []

        def add_password(value: str) -> None:
            cleaned = str(value or "").strip().strip("\"'`()[]{}.,:;")
            if not cleaned or len(cleaned) > 64 or cleaned in passwords:
                return
            if not all(char.isprintable() for char in cleaned):
                return
            passwords.append(cleaned)

        add_password("")
        add_password(path.stem)
        add_password(path.stem.lower())
        add_password(path.stem.upper())
        add_password(path.stem.capitalize())
        for token in re.split(r"[-_.\s]+", path.stem):
            add_password(token)
            add_password(token.lower())
        for word in ("password", "flag", "ctf", "secret", "stego", "admin"):
            add_password(word)
        for word in [*name_words, *context_words]:
            add_password(word)
            if len(passwords) >= 80:
                break
        extracted = False
        for password in passwords[:80]:
            digest = hashlib.sha1(password.encode("utf-8", "ignore")).hexdigest()[:8]
            output = ctx.workspace / "extracted" / f"steghide-{path.stem}-{digest}.bin"
            output.parent.mkdir(parents=True, exist_ok=True)
            try:
                output.unlink(missing_ok=True)
            except OSError:
                pass
            result = ctx.run_command(
                ["steghide", "extract", "-sf", str(path), "-p", password, "-f", "-xf", str(output)],
                timeout=30,
                writable_paths=[output.parent],
            )
            if output.is_file() and output.stat().st_size:
                found = ctx.scan_path(output, f"steghide:{attachment['name']}:pass={password!r}")
                candidates.extend(found)
                runs.append({
                    "file": attachment["name"],
                    "password": password,
                    "bytes": output.stat().st_size,
                    "candidates": len(found),
                })
                extracted = True
                break
            if len(runs) < 30:
                runs.append({
                    "file": attachment["name"],
                    "password": password,
                    "error": str(result.get("stderr", ""))[:200],
                })
        if not extracted and shutil.which("stegseek"):
            # Optional bounded wordlist fallback for non-derived passphrases.
            for wordlist in (
                Path("/usr/share/wordlists/rockyou.txt"),
                Path("/wordlists/rockyou.txt"),
            ):
                if not wordlist.is_file():
                    continue
                output = ctx.workspace / "extracted" / f"stegseek-{path.stem}.bin"
                output.parent.mkdir(parents=True, exist_ok=True)
                try:
                    output.unlink(missing_ok=True)
                except OSError:
                    pass
                result = ctx.run_command(
                    [
                        "stegseek", "--crack", "-sf", str(path),
                        "-wl", str(wordlist), "-xf", str(output),
                    ],
                    timeout=25,
                    writable_paths=[output.parent],
                )
                if output.is_file() and output.stat().st_size:
                    found = ctx.scan_path(output, f"stegseek:{attachment['name']}")
                    candidates.extend(found)
                    runs.append({
                        "file": attachment["name"],
                        "stegseek": True,
                        "bytes": output.stat().st_size,
                        "candidates": len(found),
                    })
                    break
                runs.append({
                    "file": attachment["name"],
                    "stegseek": True,
                    "returncode": result.get("returncode"),
                    "error": str(result.get("stderr", ""))[:200],
                })
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "stego.steghide",
        status="ok" if unique else "no_signal",
        summary=f"steghide tests finished; {len(unique)} candidate(s).",
        output={"runs": runs[:80]},
        candidates=list(unique.values()),
    )


@register(
    id="stego.barcodes",
    title="QR/barcode decoding",
    categories=["stego", "misc", "forensics"],
    priority=66,
    cost=1,
    description="Decode QR/barcodes with zbarimg when installed.",
)
def stego_barcodes(ctx: TechniqueContext):
    if not shutil.which("zbarimg"):
        return ctx.result("stego.barcodes", status="skipped", summary="zbarimg is not installed.")
    files = _image_files(ctx)[:10]
    if not files:
        return ctx.result("stego.barcodes", status="no_signal", summary="No images.")
    candidates = []
    runs = []
    for attachment, path in files:
        result = ctx.run_command(["zbarimg", "-q", "--raw", str(path)], timeout=30)
        text = result.get("stdout", "")
        if text.strip():
            candidates.extend(ctx.scan_text(text, f"zbar:{attachment['name']}"))
            runs.append({"file": attachment["name"], "decoded": text[:2000]})
    unique = {item["value"]: item for item in candidates}
    return ctx.result(
        "stego.barcodes",
        status="ok" if runs else "no_signal",
        summary=f"Decoded {len(runs)} barcode(s)." if runs else "No barcode payloads.",
        output={"barcodes": runs},
        candidates=list(unique.values()),
    )
