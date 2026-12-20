# 贡献与数据规范

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FAFBE5D0605D8F9E`
> Repository: Dest1ny-Sec/Des-CTF-Knowledge
> Original path: CONTRIBUTING-DATA.md
> Source: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CONTRIBUTING-DATA.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Des CTF Knowledge
**Difficulty:** 

## Description

1. attack_chain 写成字符串 2. YAML 特殊字符未转义 3. 用 NUL 字节 原始抓取内容里可能带 \x00，会让 grep 把文件判为二进制而静默跳过。 提交前跑 python3 tools/sanitize_corpus.py --dry-run 检查。

## Concept

1. attack_chain 写成字符串 2. YAML 特殊字符未转义 3. 用 NUL 字节 原始抓取内容里可能带 \x00，会让 grep 把文件判为二进制而静默跳过。 提交前跑 python3 tools/sanitize_corpus.py --dry-run 检查。

## Objective

Reproduce the documented solution for 贡献与数据规范 and recover the flag.

## Prerequisites

- Install: pip install mcp pyyaml

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 一、目录结构
- ⚠️ 常见错误
- ⚠️ 常见错误 (command 2)
- 场景 A：建 RAG 知识库（推荐）

## Tools

python

## Phases

### analysis: 一、目录结构

Perform the documented 一、目录结构 step.

Documented artifact:
.
├── CTF大赛WP集合/articles/     1049 篇大赛 WP（一题一文件，标准 frontmatter）
├── WP汇总/                     靶场 WP（ctfshow / upload-labs / SQLI-LABS）
├── *.md                        12 篇漏洞专题文章（带 .idx.md 分段索引）
├── PAYLOAD-CHEATSHEET.md       10 大类 payload 速查
├── CTF常用脚本及工具/           50+ 解题脚本 + SCRIPTS-INDEX.md
├── techniques/
│   ├── cards/*.yaml            ★ 技法卡片（人工编写，质量最高）
│   ├── TECHNIQUES.md           卡片汇总（自动生成）
│   ├── ATOMS.md / atoms.json   技法原子 2432 条（从 lesson 自动抽取）
│   └── VALIDATION.md           有效性验证报告
├── traps/                      失败案例库 2863 条（本库最差异化资产）
├── mcp/                        MCP server（给 agent 用，非必需）
├── tools/                      清洗 / 生成 / 校验脚本
└── exports/                    导出数据集（gitignored）

### analysis: ⚠️ 常见错误

1. attack_chain 写成字符串 2. YAML 特殊字符未转义 3. 用 NUL 字节 原始抓取内容里可能带 \x00，会让 grep 把文件判为二进制而静默跳过。 提交前跑 python3 tools/sanitize_corpus.py --dry-run 检查。

Documented artifact:
# ❌ 错：下游无法按步骤遍历
attack_chain: 抓包 → 发现越权 → 读 flag

# ✅ 对
attack_chain:
- '抓包'
- '发现越权'
- '读 flag'

### analysis: ⚠️ 常见错误 (command 2)

1. attack_chain 写成字符串 2. YAML 特殊字符未转义 3. 用 NUL 字节 原始抓取内容里可能带 \x00，会让 grep 把文件判为二进制而静默跳过。 提交前跑 python3 tools/sanitize_corpus.py --dry-run 检查。

Documented artifact:
# ❌ 错：含 % 或 : 或引号会破坏 YAML 结构
keywords: [格式化字符串, %n]
lesson: 先判 a,c: 用公式

# ✅ 对
keywords: [格式化字符串, "%%n"]
lesson: '先判 a,c：用公式'

### analysis: 场景 A：建 RAG 知识库（推荐）

每条带 quality_issues（code_newlines_flattened / fence_unbalanced）， 下游可据此降权 建议分块 1000-1500 tokens，重叠 200 检索时优先查 techniques/ 和 traps/，它们是纯文本、无图片依赖

```bash
python3 tools/export_dataset.py --format rag --out exports/
# → exports/rag_corpus.jsonl  一行一篇 {id, content, metadata}
```

### analysis: 场景 B：继续预训练（CPT）语料

适合让模型熟悉 CTF 术语与中文表达 建议先过滤 very_short 和 code_newlines_flattened

```bash
python3 tools/export_dataset.py --format cpt --out exports/
# → exports/cpt_corpus.txt  约 23.5M 字符
```

### analysis: 场景 C：监督微调（SFT）—— 有限可用

重要：本库 78% 的 WP 无可验证 flag，22% 有题面。 所以 SFT 不是「题面→答案」，而是： 教的是「看到这个现象该怎么做」。若你需要「题面→答案」范式， 本库不提供，需另找带附件和验证脚本的题库。

```bash
python3 tools/export_dataset.py --format sft --out exports/
# → exports/sft_dataset.jsonl  1784 条
```

### analysis: 场景 D：给 agent 用（可选）

⚠️ 见 techniques/VALIDATION.md： 必须用逆向证据查库，不能用题目描述查库，否则会误判。

```bash
pip install mcp pyyaml
python3 mcp/server.py       # MCP stdio
```

### analysis: 四、提交前检查清单

全部通过再提交。CI 也会跑这些。

```bash
python3 tools/sanitize_corpus.py --dry-run    # NUL / 围栏
python3 tools/fix_attack_chain.py --dry-run   # attack_chain 类型
python3 tools/normalize_frontmatter.py --dry-run
python3 tools/gen_idx.py                     # 重建索引
python3 tools/build_techniques.py            # 技法层
python3 tools/build_atoms.py                 # 原子层
python3 tools/build_traps.py                 # 陷阱库
python3 tools/selfcheck.py                   # 13 项健康检查
```

## Source

- Repository: `Dest1ny-Sec/Des-CTF-Knowledge`
- Path: `CONTRIBUTING-DATA.md`
- Commit: `f10349b4800ec704f7b2514618bc20ea97da5119`
- URL: https://github.com/Dest1ny-Sec/Des-CTF-Knowledge/blob/f10349b4800ec704f7b2514618bc20ea97da5119/CONTRIBUTING-DATA.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
