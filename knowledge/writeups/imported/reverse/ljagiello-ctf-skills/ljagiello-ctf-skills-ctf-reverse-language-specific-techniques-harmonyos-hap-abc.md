# CTF Reverse - Language-Specific Techniques - HarmonyOS HAP/ABC Reverse (abc-decompiler)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1C57162464D4EE90`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#harmonyos-hapabc-reverse-abc-decompiler
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Target files: .hap package and embedded .abc bytecode Tool: https://github.com/ohos-decompiler/abc-decompiler Download jadx-dev-all.jar from releases

## Concept

Apply the documented HarmonyOS HAP/ABC Reverse (abc-decompiler) technique when a challenge shows the same pattern.

## Objective

Apply the documented HarmonyOS HAP/ABC Reverse (abc-decompiler) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Target files: .hap package and embedded .abc bytecode Tool: https://github.com/ohos-decompiler/abc-decompiler Download jadx-dev-all.jar from releases
- HarmonyOS HAP/ABC Reverse (abc-decompiler)

## Tools

jadx

## Phases

### analysis: Recognize HarmonyOS HAP/ABC Reverse (abc-decompiler)

Target files: .hap package and embedded .abc bytecode Tool: https://github.com/ohos-decompiler/abc-decompiler Download jadx-dev-all.jar from releases

### exploitation: HarmonyOS HAP/ABC Reverse (abc-decompiler)

Apply the documented harmonyos hap/abc reverse (abc-decompiler) technique with challenge-specific parameters and inspect the result.

```bash
java -cp "./jadx-dev-all.jar" jadx.cli.JadxCLI [options]
```

### analysis: HarmonyOS HAP/ABC Reverse (abc-decompiler) (implementation 2)

Apply the documented harmonyos hap/abc reverse (abc-decompiler) technique with challenge-specific parameters and inspect the result.

```bash
# Basic decompile to directory
java -cp "./jadx-dev-all.jar" jadx.cli.JadxCLI -d "out" ".abc"

# Decompile .abc (recommended for this scenario)
java -cp "./jadx-dev-all.jar" jadx.cli.JadxCLI -m simple -d "out_hap" "modules.abc"
```

### analysis: HarmonyOS HAP/ABC Reverse (abc-decompiler) (implementation 3)

Apply the documented harmonyos hap/abc reverse (abc-decompiler) technique with challenge-specific parameters and inspect the result.

```bash
java -cp "./jadx-dev-all.jar" jadx.cli.JadxCLI -m simple --log-level ERROR -d "out_abc_simple" "modules.abc"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages.md#harmonyos-hapabc-reverse-abc-decompiler

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
