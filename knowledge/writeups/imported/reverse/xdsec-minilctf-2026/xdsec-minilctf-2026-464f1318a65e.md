# wyy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B1E43D7E36E2E182`
> Repository: XDSEC/miniLCTF_2026
> Original path: Challenges/reverse/local_music/wyy/README.md
> Source: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/reverse/local_music/wyy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** MiniLCTF 2026
**Difficulty:** 

## Description

文件格式复刻 ncmc 支持的 NCM 容器结构和音频流异或算法。 key frame 使用一把 AES core key，metadata frame 使用另一把 AES meta key，音频本体使用 key frame 解出的 RC4-like keystream。 二进制里存在两段明文 fake key：YachiyoNanami!!! 和 YachiyoMitsuru!!。 程序加载时通过 ELF .init_array 对 fake key 做分散字节补丁，运行时变成 Kaguya 相关的 core/meta key。 metadata 只放英文内容，建议用于提示 Kaguya、Iroha、Yachiyo 和 spectrum。 真正 flag 由出题人藏在解密后音频的频谱中，本工具不会修改输入音频内容。

## Concept

文件格式复刻 ncmc 支持的 NCM 容器结构和音频流异或算法。 key frame 使用一把 AES core key，metadata frame 使用另一把 AES meta key，音频本体使用 key frame 解出的 RC4-like keystream。 二进制里存在两段明文 fake key：YachiyoNanami!!! 和 YachiyoMitsuru!!。 程序加载时通过 ELF .init_array 对 fake key 做分散字节补丁，运行时变成 Kaguya 相关的 core/meta key。 metadata 只放英文内容，建议用于提示 Kaguya、Iroha、Yachiyo 和 spectrum。 真正 flag 由出题人藏在解密后音频的频谱中，本工具不会修改输入音频内容。

## Objective

Reproduce the documented solution for wyy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 用法
- 用法 (command 2)
- 本地验证

## Phases

### analysis: 用法

示例：

```bash
cargo run --release -- pack    [cover-image]
```

### analysis: 用法 (command 2)

示例：

```bash
cargo run --release -- pack flag_spectrum.mp3 examples/meta.json dist/kaguya.wyy cover.png
```

### analysis: 本地验证

测试会检查： .init_array 是否把 Yachiyo fake keys 替换成 Kaguya real keys。 打包后的文件是否能用 real key 解回原始音频、metadata 和封面。 fake key 是否无法打开生成的文件。

```bash
cargo test
```

## Source

- Repository: `XDSEC/miniLCTF_2026`
- Path: `Challenges/reverse/local_music/wyy/README.md`
- Commit: `9982ed2b9bae0d1808f1735c46ec65df9c0409a6`
- URL: https://github.com/XDSEC/miniLCTF_2026/blob/9982ed2b9bae0d1808f1735c46ec65df9c0409a6/Challenges/reverse/local_music/wyy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
