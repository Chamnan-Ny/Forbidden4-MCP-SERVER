"""MCP tools for image layers, audio spectrograms, and steghide cracking."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any

from . import stego_extra
from .app import mcp
from .runtime import get_runtime
from .workspace import resolve_attachment, validate_import_path

LOG = logging.getLogger(__name__)


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _challenge(challenge_id: str) -> dict[str, Any]:
    if not challenge_id:
        return {}
    record = get_runtime().db.get_challenge(challenge_id)
    if not record:
        raise ValueError(f"challenge not found: {challenge_id}")
    return record


def _resolve(challenge_id: str, relative_path: str, file_path: str, image: bool = False) -> Path:
    if image:
        from .tools_geolocation import _image_path

        return _image_path(challenge_id=challenge_id, image_path=file_path, relative_path=relative_path)
    if relative_path:
        challenge = _challenge(challenge_id)
        if not challenge:
            raise ValueError("relative_path requires a challenge_id")
        return resolve_attachment(challenge, relative_path)
    if not file_path:
        raise ValueError("provide relative_path or file_path")
    candidate = Path(file_path).expanduser()
    if not candidate.is_absolute():
        challenge = _challenge(challenge_id)
        if challenge:
            return resolve_attachment(challenge, file_path)
        candidate = Path.cwd() / candidate
    return validate_import_path(candidate, get_runtime().settings)


def _out_base(challenge_id: str, source: Path, out_dir: str, label: str) -> Path:
    if out_dir:
        target = Path(out_dir).expanduser()
    else:
        challenge = _challenge(challenge_id)
        base = Path(challenge["workspace"]) / "extracted" if challenge else source.parent
        target = base / f"{label}_{source.stem}"
    target.mkdir(parents=True, exist_ok=True)
    return target


def _record(challenge_id: str, kind: str, value: str, metadata: dict[str, Any]) -> None:
    if not challenge_id or not value:
        return
    try:
        get_runtime().db.add_finding(
            challenge_id,
            kind=kind,
            value=value[:1000],
            source="stego_extra",
            confidence=0.85,
            metadata=metadata,
        )
    except Exception:
        LOG.debug("could not record stego finding", exc_info=True)


@mcp.tool()
def image_layers(
    challenge_id: str = "",
    relative_path: str = "",
    image_path: str = "",
    out_dir: str = "",
    bitplanes: bool = True,
    channels: bool = True,
    xor_with: str = "",
    ocr: bool = False,
) -> dict[str, Any]:
    """Split an image into RGB bit planes and channels; optionally XOR two images.

    Bit planes expose LSB stego and hidden masks; channel isolation often makes
    text visible. With ``ocr`` true, Tesseract runs on the most promising layers
    and returns any text or flag candidates it finds.
    """
    try:
        source = _resolve(challenge_id, relative_path, image_path, image=True)
        target = _out_base(challenge_id, source, out_dir, "layers")
        xor_path = _resolve(challenge_id, "", xor_with, image=True) if xor_with else None
        result = stego_extra.image_layers(
            source,
            target,
            bitplanes=bitplanes,
            channels=channels,
            xor_with=xor_path,
            ocr=ocr,
        )
        if challenge_id and result.get("candidates"):
            _record(challenge_id, "image_layer_flag", result["candidates"][0], {"image": str(source)})
        return result
    except Exception as exc:
        LOG.exception("image_layers failed")
        return _error("image_layers_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def audio_spectrogram(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    out_path: str = "",
    freq_max: int = 0,
    n_fft: int = 2048,
    max_width: int = 2400,
    timeout: float = 240.0,
) -> dict[str, Any]:
    """Render an audio file as a spectrogram image.

    Use this for SSTV, DTMF, FSK, and hidden text drawn in the frequency
    domain. Non-WAV inputs are converted with ffmpeg. ``freq_max`` crops the
    vertical axis to a useful band.
    """
    try:
        source = _resolve(challenge_id, relative_path, file_path)
        if out_path:
            output = Path(out_path).expanduser()
        else:
            output = _out_base(challenge_id, source, "", "spectrogram") / f"{source.stem}.png"
        result = stego_extra.audio_spectrogram(
            source,
            output,
            freq_max=freq_max,
            n_fft=n_fft,
            max_width=max_width,
            timeout=timeout,
        )
        return result
    except Exception as exc:
        LOG.exception("audio_spectrogram failed")
        return _error("audio_spectrogram_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def stegseek_crack(
    challenge_id: str = "",
    relative_path: str = "",
    image_path: str = "",
    wordlist: str = "",
    output_path: str = "",
    timeout: float = 300.0,
) -> dict[str, Any]:
    """Crack a steghide passphrase with stegseek and extract the payload.

    Uses rockyou when present, otherwise John's password list. A successful run
    returns the passphrase and the extracted file.
    """
    try:
        source = _resolve(challenge_id, relative_path, image_path, image=True)
        if not wordlist:
            for candidate in ("/usr/share/wordlists/rockyou.txt", "/usr/share/john/password.lst"):
                if Path(candidate).is_file():
                    wordlist = candidate
                    break
        if not wordlist:
            raise ValueError("no wordlist found; pass wordlist=")
        if output_path:
            output = Path(output_path).expanduser()
        else:
            output = _out_base(challenge_id, source, "", "stegseek") / f"{source.stem}.extracted"
        result = stego_extra.stegseek_crack(source, wordlist, output, timeout=timeout)
        if challenge_id and result.get("passphrase"):
            _record(challenge_id, "steghide_passphrase", result["passphrase"], {"image": str(source)})
        return result
    except Exception as exc:
        LOG.exception("stegseek_crack failed")
        return _error("stegseek_crack_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def dtmf_decode(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    window_ms: int = 40,
    hop_ms: int = 20,
) -> dict[str, Any]:
    """Decode DTMF tones from an audio file into the dialed key sequence.

    Returns the sequence (0-9, *, #, A-D), per-key timing, and duration. Use it
    for phone-keypad audio stego and misc challenges.
    """
    try:
        source = _resolve(challenge_id, relative_path, file_path)
        result = stego_extra.dtmf_decode(source, window_ms=window_ms, hop_ms=hop_ms)
        if challenge_id and result.get("sequence"):
            _record(challenge_id, "dtmf_sequence", result["sequence"], {"file": str(source)})
        return result
    except Exception as exc:
        LOG.exception("dtmf_decode failed")
        return _error("dtmf_decode_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def sstv_decode(
    challenge_id: str = "",
    relative_path: str = "",
    file_path: str = "",
    out_dir: str = "",
    ocr: bool = True,
) -> dict[str, Any]:
    """Decode SSTV images from a WAV/MP3 recording and OCR the frames.

    Detects the VIS mode, writes each image as PNG, and runs Tesseract for
    callsigns/text/flags. This is the direct decoder that complements the
    spectrogram renderer.
    """
    try:
        source = _resolve(challenge_id, relative_path, file_path)
        target = _out_base(challenge_id, source, out_dir, "sstv")
        result = stego_extra.sstv_decode(source, target, ocr=ocr)
        if challenge_id and result.get("flags"):
            _record(challenge_id, "sstv_flag", result["flags"][0], {"file": str(source)})
        return result
    except Exception as exc:
        LOG.exception("sstv_decode failed")
        return _error("sstv_decode_failed", f"{type(exc).__name__}: {exc}")
