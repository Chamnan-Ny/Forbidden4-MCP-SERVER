# local music

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD3EF3D2F8C85E52`
> Repository: XDSEC/miniLCTF_2026
> Original path: OfficialWriteups/reverse/local_music/writeup.md
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/reverse/local_music/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

题目给出一个 wyy 二进制文件和 flag.enc 加密容器。逆向 wyy 发现其将 mp3 音频用 AES-128-ECB + 魔改 RC4 加密打包，密钥由固定字符串与文件修改时间的 SHA256 派生，且合法时间戳范围在编译时固化。爆破时间戳解密得到 mp3 音频后，根据 ID3 标签中的提示 "Do you know FFT?"，查看频谱图即可在末尾段看到 flag。

## Concept

题目给出一个 wyy 二进制文件和 flag.enc 加密容器。逆向 wyy 发现其将 mp3 音频用 AES-128-ECB + 魔改 RC4 加密打包，密钥由固定字符串与文件修改时间的 SHA256 派生，且合法时间戳范围在编译时固化。爆破时间戳解密得到 mp3 音频后，根据 ID3 标签中的提示 "Do you know FFT?"，查看频谱图即可在末尾段看到 flag。

## Objective

Reproduce the documented solution for local music and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: 逆向 wyy，理解加密逻辑
- Step 2: 爆破时间戳，解密容器
- Step 3: 查看频谱图

## Tools

python, strings, openssl, audacity, sonic-visualiser

## Phases

### analysis: Step 1: 逆向 wyy，理解加密逻辑

wyy 是一个 Rust 编译的二进制，通过 strings 和逆向分析可以还原其加密流程： 密钥派生：SHA256("KaguyaIrohaYachiyo" + timestamp_string)，前 16 字节为 core_key，后 16 字节为 meta_key。 时间戳约束：build.rs 在编译时将时间戳的合法范围写入 build_consts.rs，范围是 (编译时间/10000) ± 20000 个桶（每桶 10000 秒）。运行时 derive_keys() 内有 assert! 保护，超出范围直接 panic。 容器结构： 音频加密：魔改 RC4，KSA 为标准实现，PRGA 的索引计算为 box[(box[j] + box[(box[j] + j) & 0xFF]) & 0xFF]。64 字节 audio_key 由 16 字节 core_key 经 4 轮 rotate/add/xor 扩展得到。

Documented artifact:
HEADER: 10 字节 "MINILCTF\0\0"
key_frame:  [4 字节 LE 长度] [AES-ECB(KEY_PREFIX + audio_key) ⊕ 0x64]
meta_frame: [4 字节 LE 长度] [COMMENT_PREFIX + base64(AES-ECB(META_PREFIX + json)), 整体逐字节 ⊕ 0x63]
5 字节零填充
image_offset: 4 字节 LE
image_data
audio_data: 与 NcmRc4 流密钥 XOR 加密

### analysis: Step 2: 爆破时间戳，解密容器

根据之前的分析，时间戳的范围由 assert 限制，直接枚举时间戳即可。 对于每个候选时间戳： 1. 计算 SHA256("KaguyaIrohaYachiyo" + ts) 得到 core_key 和 meta_key 2. 解析 key_frame：逐字节 xor 0x64 后 AES-128-ECB 解密，去掉 KEY_PREFIX 得到 audio_key 3. 解析 meta_frame：逐字节 xor 0x63 后取 COMMENT_PREFIX 之后部分 base64 解码，AES-128-ECB 解密得到元数据 JSON 4. 用 audio_key 初始化 NcmRc4，XOR 解密音频数据 5. 校验：解密后音频以 fLaC 或 ID3/0xFF 0xFB 开头即为成功 完整解题脚本：

**Expected:** #!/usr/bin/env python3
from __future__ import annotations

import argparse
import base64
import hashlib
import shutil
import subprocess
from pathlib import Path

HEADER = b"MINILCTF\x00\x00"
KEY_PREFIX = b"miniL-audio-key"
META_PREFIX = b"miniL:"
COMMENT_PREFIX = b"miniL meta:"
KEY_SEED_PREFIX = b"KaguyaIrohaYachiyo"

def main() -> None:
    args = parse_args()
    if shutil.which("openssl") is None:
        raise SystemExit("openssl not found in PATH")

    data = args.input.read_bytes()
    if not data.startswith(HEADER):
        raise SystemExit("bad container header")

    base_ts = args.timestamp or int(args.input.stat().st_mtime)
    ts, audio, meta, image = try_decrypt(data, base_ts, max(args.search, 0))

    out_dir = args.output_dir or args.input.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = args.stem or args.input.stem

    # 写入解密后的音频（题目中为 mp3 格式）
    if audio.startswith(b"fLaC"):
        audio_ext = "flac"
    elif audio.startswith(b"ID3") or audio[:2] =

### analysis: Step 3: 查看频谱图

解密得到的 mp3 文件用 Audacity 打开，切换到频谱图（Spectrogram）视图，在音频末尾段可见 flag 文本。 也可以用 Python 直接渲染（需要先将 mp3 转为 wav）：

**Expected:** import subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import stft
from PIL import Image

def mp3_to_wav(mp3_path: Path) -> Path:
    wav_path = mp3_path.with_suffix(".wav")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(mp3_path), "-ar", "48000", "-ac", "2", str(wav_path)],
        check=True,
    )
    return wav_path

wav = mp3_to_wav(Path("flag.mp3"))
sr, audio = wavfile.read(str(wav))
signal = audio[:, 0].astype(np.float32)
_, _, Z = stft(signal, fs=sr, window="hann", nperseg=4096, noverlap=3840)
spec = np.abs(Z[:, -8000:])  # flag 在末尾前约 38s~18s 的位置
spec_db = 20 * np.log10(np.clip(spec, 1e-10, None))
img = np.clip((spec_db + 80) / 80 * 255, 0, 255).astype(np.uint8)
Image.fromarray(np.flipud(img)).save("spectrogram.png")

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `OfficialWriteups/reverse/local_music/writeup.md`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/OfficialWriteups/reverse/local_music/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
