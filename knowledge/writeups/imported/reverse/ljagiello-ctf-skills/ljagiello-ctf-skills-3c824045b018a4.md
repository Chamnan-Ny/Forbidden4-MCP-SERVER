# CTF Reverse - MCP Server Integration - JADX MCP (Android APK / DEX)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-619FEC8F04238580`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/tools-mcp.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-mcp.md#golden-rule-pseudocode-first-assembly-only-when-it-fails
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Always call the decompiler before touching disassembly. IDA (Hex-Rays) and Ghidra both expose a decompile/decompile_function tool that returns readable pseudo-C. Read that first — it collapses hundreds of instructions into a few lines of logic you can reason over in one pass, and it is dramatically cheaper in agent tokens than stepping through assembly.

## Concept

Always call the decompiler before touching disassembly. IDA (Hex-Rays) and Ghidra both expose a decompile/decompile_function tool that returns readable pseudo-C. Read that first — it collapses hundreds of instructions into a few lines of logic you can reason over in one pass, and it is dramatically cheaper in agent tokens than stepping through assembly.

## Objective

Apply the documented Golden Rule: Pseudocode First, Assembly Only When It Fails technique when a challenge shows the same pattern.

## Prerequisites

- Install: pip install ida-pro-mcp

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Always call the decompiler before touching disassembly. IDA (Hex-Rays) and Ghidra both expose a decompile/decompile_function tool that returns readable pseudo-C. Read that first —
- Golden Rule: Pseudocode First, Assembly Only When It Fails
- Repository: https://github.com/mrexodia/ida-pro-mcp (MIT). Author is the maintainer of x64dbg — the de-facto standard IDA MCP server. It runs in two modes, and the tool names diffe
- IDA Pro MCP (Agent-Driven Decompilation)
- Repository: https://github.com/bethington/ghidra-mcp (Apache-2.0). Use it when you do not have an IDA license. Its defining feature is a standalone headless server: Ghidra MCP does
- Ghidra MCP (Free Decompiler, Autonomous RE)
- Repository: https://github.com/zinja-coder/jadx-ai-mcp (Apache-2.0, tested v6.4.0+). Ships as a JADX-GUI plugin (jadx-ai-mcp) plus a companion jadx-mcp-server; install both.
- JADX MCP (Android APK / DEX)

## Tools

ghidra, strings, x64dbg, curl, python, file, docker, jadx, frida

## Phases

### analysis: Recognize JADX MCP (Android APK / DEX)

Repository: https://github.com/zinja-coder/jadx-ai-mcp (Apache-2.0, tested v6.4.0+). Ships as a JADX-GUI plugin (jadx-ai-mcp) plus a companion jadx-mcp-server; install both.

### exploitation: JADX MCP (Android APK / DEX)

Apply the documented jadx mcp (android apk / dex) technique with challenge-specific parameters and inspect the result.

```bash
# 1. Drop the jadx-ai-mcp plugin jar into JADX-GUI (Plugins > install), open the APK
# 2. Run the companion server (uses uv / fastmcp) and point your MCP client at it:
uvx jadx-mcp-server        # or follow the repo README for manual launch
```

### analysis: JADX MCP (Android APK / DEX) (implementation 2)

Apply the documented jadx mcp (android apk / dex) technique with challenge-specific parameters and inspect the result.

```bash
jadx plugins --list                                   # confirm jadx-ai-mcp is installed
nohup jadx-gui /path/to/app.apk >/tmp/jadx.log 2>&1 & # opens the APK directly
until curl -s --max-time 2 http://127.0.0.1:8650 >/dev/null; do sleep 2; done
echo "plugin endpoint up"                             # ~2-10s; then call get_cache_stats
```

### analysis: JADX MCP (Android APK / DEX) (implementation 3)

Apply the documented jadx mcp (android apk / dex) technique with challenge-specific parameters and inspect the result.

**Expected:** search_classes_by_keyword search_term="<REDACTED_FLAG>" search_in="code"
search_classes_by_keyword search_term="decrypt" search_in="method,code" package="com.ctf.app"

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/tools-mcp.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-mcp.md#golden-rule-pseudocode-first-assembly-only-when-it-fails
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-mcp.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-mcp.md#ida-pro-mcp-agent-driven-decompilation
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-mcp.md#ghidra-mcp-free-decompiler-autonomous-re
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools-mcp.md#jadx-mcp-android-apk-dex

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
