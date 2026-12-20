"""Image bit-plane, channel, audio spectrogram, and steghide helpers."""

from __future__ import annotations

import logging
import re
import shutil
import subprocess
import tempfile
import time
import wave
from pathlib import Path
from typing import Any

import numpy as np

from .analyzer_sandbox import run_analyzer_command

LOG = logging.getLogger(__name__)

FLAG_RE = re.compile(r"[A-Za-z0-9_]{2,}\{[^}\r\n]{1,300}\}")


def _run(
    command: list[str],
    timeout: float = 180.0,
    *,
    writable_paths: list[Path] | None = None,
) -> dict[str, Any]:
    result = run_analyzer_command(
        command,
        timeout=max(1.0, min(float(timeout), 900.0)),
        text=True,
        writable_paths=writable_paths or [],
    )
    return {
        "returncode": result["returncode"],
        "stdout": result["stdout"] or "",
        "stderr": result["stderr"] or "",
        "elapsed": result["elapsed"],
        "timed_out": bool(result.get("timed_out")),
        "mode": result.get("mode", ""),
        "sandboxed": bool(result.get("sandboxed")),
    }


def image_layers(
    path: Path,
    output_dir: Path,
    *,
    bitplanes: bool = True,
    channels: bool = True,
    xor_with: Path | None = None,
    ocr: bool = False,
    timeout: float = 120.0,
) -> dict[str, Any]:
    from PIL import Image

    output_dir.mkdir(parents=True, exist_ok=True)
    with Image.open(path) as source:
        image = source.convert("RGBA")
        if max(image.size) > 2400:
            scale = 2400 / max(image.size)
            image = image.resize((int(image.width * scale), int(image.height * scale)))
        array = np.asarray(image)
    rgb = array[:, :, :3]
    generated: list[dict[str, str]] = []
    if channels:
        names = ["R", "G", "B", "A"]
        for index in range(4):
            channel = array[:, :, index]
            target = output_dir / f"channel_{names[index]}.png"
            Image.fromarray(channel, mode="L").save(target)
            generated.append({"kind": "channel", "name": names[index], "path": str(target)})
        hsv = np.asarray(image.convert("RGB").convert("HSV"))
        for index, name in enumerate(["H", "S", "V"]):
            target = output_dir / f"channel_{name}.png"
            Image.fromarray(hsv[:, :, index], mode="L").save(target)
            generated.append({"kind": "hsv", "name": name, "path": str(target)})
    if bitplanes:
        for index, name in enumerate(["R", "G", "B"]):
            plane = rgb[:, :, index]
            for bit in range(8):
                target = output_dir / f"plane_{name}_{bit}.png"
                mask = ((plane >> bit) & 1).astype(np.uint8) * 255
                Image.fromarray(mask, mode="L").save(target)
                generated.append({"kind": "bitplane", "name": f"{name}{bit}", "path": str(target)})
    if xor_with is not None:
        with Image.open(xor_with) as other_source:
            other = other_source.convert("RGB")
            if other.size != (rgb.shape[1], rgb.shape[0]):
                other = other.resize((rgb.shape[1], rgb.shape[0]))
            other_array = np.asarray(other)
        xor = np.bitwise_xor(rgb, other_array)
        target = output_dir / "xor_diff.png"
        Image.fromarray(xor.astype(np.uint8), mode="RGB").save(target)
        generated.append({"kind": "xor", "name": "xor_diff", "path": str(target)})

    ocr_hits: list[dict[str, str]] = []
    candidates: list[str] = []
    tesseract = shutil.which("tesseract")
    if ocr and tesseract:
        selected = [item for item in generated if item["kind"] in {"channel", "hsv", "xor"}]
        selected += [item for item in generated if item["kind"] == "bitplane"][:8]
        for item in selected:
            run = _run([tesseract, item["path"], "stdout", "--psm", "6"], min(timeout, 30))
            text = (run["stdout"] or "").strip()
            if len(re.findall(r"[A-Za-z]{3,}", text)) >= 1:
                ocr_hits.append({"name": item["name"], "text": text[:1000]})
            candidates.extend(FLAG_RE.findall(text))
    return {
        "ok": True,
        "image": str(path),
        "output_dir": str(output_dir),
        "count": len(generated),
        "layers": generated,
        "ocr_hits": ocr_hits,
        "candidates": list(dict.fromkeys(candidates))[:20],
    }


def _to_wav(path: Path, workdir: Path) -> tuple[Path, str]:
    if path.suffix.lower() == ".wav":
        return path, ""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise ValueError("ffmpeg is required for non-WAV audio")
    target = workdir / "converted.wav"
    run = _run(
        [ffmpeg, "-y", "-i", str(path), "-ac", "1", "-ar", "44100", str(target)],
        180,
        writable_paths=[workdir],
    )
    if not target.is_file():
        raise ValueError(f"ffmpeg conversion failed: {run['stderr'][-800:]}")
    return target, run["stderr"][-500:]


def audio_spectrogram(
    path: Path,
    output_path: Path,
    *,
    freq_max: int = 0,
    n_fft: int = 2048,
    max_width: int = 2400,
    timeout: float = 240.0,
) -> dict[str, Any]:
    from PIL import Image

    workdir = Path(tempfile.mkdtemp(prefix="ctf-audio-"))
    wav_path, note = _to_wav(path, workdir)
    with wave.open(str(wav_path), "rb") as handle:
        channels = handle.getnchannels()
        sample_rate = handle.getframerate()
        frames = handle.getnframes()
        raw = handle.readframes(frames)
    samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
    if channels > 1:
        samples = samples.reshape(-1, channels).mean(axis=1)
    n_fft = max(256, min(int(n_fft), 8192))
    hop = max(1, n_fft // 4)
    if len(samples) < n_fft:
        samples = np.pad(samples, (0, n_fft - len(samples)))
    frame_count = 1 + (len(samples) - n_fft) // hop
    frame_count = min(frame_count, max_width * 2)
    window = np.hanning(n_fft).astype(np.float32)
    spectrogram = np.empty((n_fft // 2 + 1, frame_count), dtype=np.float32)
    for index in range(frame_count):
        chunk = samples[index * hop:index * hop + n_fft] * window
        spectrogram[:, index] = np.abs(np.fft.rfft(chunk))
    if freq_max and freq_max < sample_rate / 2:
        limit = max(2, int(freq_max / (sample_rate / 2) * spectrogram.shape[0]))
        spectrogram = spectrogram[:limit]
    db = 20.0 * np.log10(spectrogram + 1e-9)
    db -= db.min()
    peak = db.max() or 1.0
    image = (db / peak * 255.0).astype(np.uint8)
    image = np.flipud(image)
    pil = Image.fromarray(image, mode="L")
    if pil.width > max_width:
        pil = pil.resize((max_width, pil.height))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    pil.save(output_path)
    return {
        "ok": True,
        "input": str(path),
        "wav": str(wav_path),
        "output": str(output_path),
        "sample_rate": sample_rate,
        "channels": channels,
        "duration": round(len(samples) / sample_rate, 3),
        "freq_bins": pil.height,
        "time_bins": pil.width,
        "note": note,
    }


def stegseek_crack(
    image: Path,
    wordlist: str,
    output_path: Path,
    *,
    timeout: float = 300.0,
) -> dict[str, Any]:
    stegseek = shutil.which("stegseek")
    if not stegseek:
        raise ValueError("stegseek is not installed")
    if not Path(wordlist).is_file():
        raise ValueError(f"wordlist not found: {wordlist}")
    run = _run(
        [stegseek, "--crack", "-sf", str(image), "-wl", str(wordlist), "-xf", str(output_path)],
        timeout,
        writable_paths=[output_path.parent],
    )
    text = run["stdout"] + "\n" + run["stderr"]
    passphrase = ""
    match = re.search(r"Found passphrase:\s*[\"'](.+?)[\"']", text, re.I)
    if match:
        passphrase = match.group(1)
    extracted = output_path if output_path.is_file() else None
    return {
        "ok": bool(passphrase or extracted),
        "image": str(image),
        "passphrase": passphrase,
        "extracted": str(extracted) if extracted else "",
        "elapsed": run["elapsed"],
        "timed_out": run["timed_out"],
        "stdout_tail": run["stdout"][-1500:],
        "stderr_tail": run["stderr"][-1500:],
    }


DTMF_ROWS = [697, 770, 852, 941]
DTMF_COLS = [1209, 1336, 1477, 1633]
DTMF_KEYS = [
    ["1", "2", "3", "A"],
    ["4", "5", "6", "B"],
    ["7", "8", "9", "C"],
    ["*", "0", "#", "D"],
]


def _goertzel(samples: np.ndarray, sample_rate: int, frequency: float) -> float:
    n = len(samples)
    k = int(0.5 + n * frequency / sample_rate)
    omega = 2.0 * np.pi * k / n
    coeff = 2.0 * np.cos(omega)
    q0 = q1 = q2 = 0.0
    for value in samples:
        q0 = coeff * q1 - q2 + float(value)
        q2, q1 = q1, q0
    return q1 * q1 + q2 * q2 - coeff * q1 * q2


def dtmf_decode(path: Path, *, window_ms: int = 40, hop_ms: int = 20) -> dict[str, Any]:
    workdir = Path(tempfile.mkdtemp(prefix="ctf-dtmf-"))
    wav_path, note = _to_wav(path, workdir)
    with wave.open(str(wav_path), "rb") as handle:
        channels = handle.getnchannels()
        sample_rate = handle.getframerate()
        raw = handle.readframes(handle.getnframes())
    samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32)
    if channels > 1:
        samples = samples.reshape(-1, channels).mean(axis=1)
    window = max(32, int(sample_rate * window_ms / 1000))
    hop = max(1, int(sample_rate * hop_ms / 1000))
    keys: list[str] = []
    frames: list[dict[str, Any]] = []
    for start in range(0, max(0, len(samples) - window), hop):
        chunk = samples[start:start + window]
        energy = float(np.sqrt(np.mean(chunk * chunk)) + 1e-9)
        row_powers = [_goertzel(chunk, sample_rate, freq) for freq in DTMF_ROWS]
        col_powers = [_goertzel(chunk, sample_rate, freq) for freq in DTMF_COLS]
        row = int(np.argmax(row_powers))
        col = int(np.argmax(col_powers))
        total = float(sum(row_powers) + sum(col_powers)) + 1e-9
        strength = (row_powers[row] + col_powers[col]) / total
        key = DTMF_KEYS[row][col]
        if strength > 0.55 and energy > 50:
            if not keys or keys[-1] != key:
                keys.append(key)
            frames.append({"start": round(start / sample_rate, 3), "key": key, "strength": round(strength, 3)})
    return {
        "ok": bool(keys),
        "input": str(path),
        "sequence": "".join(keys),
        "keys": keys,
        "frames": frames[:200],
        "duration": round(len(samples) / sample_rate, 3),
        "note": note,
    }


def sstv_decode(path: Path, output_dir: Path, *, ocr: bool = True) -> dict[str, Any]:
    try:
        import sstv
    except ImportError as exc:
        raise ValueError(f"sstv package is not installed: {exc}") from exc
    output_dir.mkdir(parents=True, exist_ok=True)
    workdir = Path(tempfile.mkdtemp(prefix="ctf-sstv-"))
    suffix = path.suffix.lower()
    if suffix == ".wav":
        images = sstv.decode_from_wav(str(path))
    elif suffix in {".mp3", ".ogg", ".flac", ".m4a", ".aac"}:
        wav_path, _ = _to_wav(path, workdir)
        images = sstv.decode_from_wav(str(wav_path))
    else:
        wav_path, _ = _to_wav(path, workdir)
        images = sstv.decode_from_wav(str(wav_path))
    results = []
    text_parts: list[str] = []
    flags: list[str] = []
    tesseract = shutil.which("tesseract")
    for index, image in enumerate(images):
        target = output_dir / f"sstv_{index}.png"
        image.save(target)
        mode = image.info.get("sstv_mode", "")
        text = ""
        if ocr and tesseract:
            run = _run([tesseract, str(target), "stdout", "--psm", "6"], 60)
            text = (run["stdout"] or "").strip()
            if text:
                text_parts.append(text)
                flags.extend(FLAG_RE.findall(text))
        results.append({
            "index": index,
            "path": str(target),
            "mode": str(mode),
            "size": list(image.size),
            "ocr_text": text[:2000],
        })
    return {
        "ok": bool(results),
        "input": str(path),
        "images": results,
        "count": len(results),
        "ocr_text": "\n".join(text_parts)[:5000],
        "flags": list(dict.fromkeys(flags))[:20],
        "hint": "" if results else "No SSTV VIS header found; try a known mode or decode from raw scanlines.",
    }
