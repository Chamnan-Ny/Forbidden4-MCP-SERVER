# CLAUDE.md

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FB8D911F716B6983`
> Repository: XDSEC/miniLCTF_2026
> Original path: Challenges/reverse/local_music/CLAUDE.md
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/reverse/local_music/CLAUDE.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `python_bytecode`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

这是一个 miniLCTF_2026 的逆向工程题目，主题基于电影《超时空辉夜姬》。题目将 flag 以频谱图水印的形式隐藏在音频文件中，然后加密为自定义 .enc 容器。选手需要根据文件修改时间爆破出加密密钥。

## Concept

这是一个 miniLCTF_2026 的逆向工程题目，主题基于电影《超时空辉夜姬》。题目将 flag 以频谱图水印的形式隐藏在音频文件中，然后加密为自定义 .enc 容器。选手需要根据文件修改时间爆破出加密密钥。

## Objective

Reproduce the documented solution for CLAUDE.md and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file, openssl

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
# 构建 wyy Rust 加密工具（release）
cargo build --release --manifest-path wyy/Cargo.toml

# 运行 Rust 测试
cargo test --manifest-path wyy/Cargo.toml

# 完整出题构建流程（需要 ffmpeg、openssl）
scripts/build_dist.sh --input song.mp3 --output flag.mp3 --flag-text 'miniL{...}'

# 仅生成频谱图水印音频
uv run scripts/spectrogram_flag.py song.mp3 flag.mp3 'miniL{...}' --preview preview.png

# 解密 wyy 容器（参考解题脚本）
uv run scripts/decrypt_audio.py dist/flag.enc --output-dir /tmp/out
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
HEADER (10 字节: "MINILCTF\0\0")
→ key_frame:  [u32 LE 长度] [AES-ECB 加密的 KEY_PREFIX + audio_key, 然后逐字节 xor 0x64]
→ meta_frame: [u32 LE 长度] [AES-ECB 加密的 META_PREFIX + json, base64 编码并带 COMMENT_PREFIX 前缀, 然后逐字节 xor 0x63]
→ 5 字节零
→ image_offset: u32 LE
→ 图片数据
→ 音频数据 (NcmRc4 流密码 XOR 加密)

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `Challenges/reverse/local_music/CLAUDE.md`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/reverse/local_music/CLAUDE.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
