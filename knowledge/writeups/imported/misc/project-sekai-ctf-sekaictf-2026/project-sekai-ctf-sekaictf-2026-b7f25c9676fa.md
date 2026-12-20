# Repository Guidelines

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A73A6E1DC630F0D2`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: misc/skyblock/challenge/plugin/AGENTS.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/misc/skyblock/challenge/plugin/AGENTS.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

This is a Paper 26.1.2 Skyblock plugin written in Java 25. It implements a small Hypixel Skyblock-style base: hub/island worlds, farming and mining skills, economy, Postgres persistence, welcome/help commands, tab display, death penalties, and WorldGuard-backed protection. Keep changes incremental and aligned with the existing package structure under src/main/java/eu/es3n1n/skyblock.

## Concept

This is a Paper 26.1.2 Skyblock plugin written in Java 25. It implements a small Hypixel Skyblock-style base: hub/island worlds, farming and mining skills, economy, Postgres persistence, welcome/help commands, tab display, death penalties, and WorldGuard-backed protection. Keep changes incremental and aligned with the existing package structure under src/main/java/eu/es3n1n/skyblock.

## Objective

Reproduce the documented solution for Repository Guidelines and recover the flag.

## Prerequisites

- The plugin requires these server plugins: LuckPerms WorldEdit WorldGuard Do not implement custom permissions or region protection unless explicitly requested. Use LuckPerms for command permissions and WorldGuard for build/break/interact protection. See docs/permissions.md.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Custom Effects
- Custom Enchantments

## Tools

file, git, docker

## Phases

### analysis: Custom Effects

Custom item effects are Java-registered gameplay hooks, not runtime YAML scripts. To add or change an effect identity, update CustomEffectRegistry.defaults() with a stable effect id and implementation, then reference that id from an item config with: Keep effect ids lowercase and hyphen-separated. The loader normalizes ids, but runtime item files should still use the canonical id from CustomEffectRegistry for readability. Custom effects currently run through CustomEffectService from specific gam

Documented artifact:
custom-effect: melon-dicer

**Expected:** return CustomEffectResult.

### analysis: Custom Enchantments

Custom enchantments are Paper registry entries and must be declared in code during bootstrap; do not try to add new enchantment identities from runtime YAML. To add an enchantment, update SkyblockEnchantmentDefinitions with a stable id, display name, max level, targets, and per-level stat modifiers. Include it in SkyblockEnchantmentDefinitions.all() so SkyblockPluginBootstrap registers it as skyblock: and SkyblockPlugin loads it into CustomEnchantmentRegistry. Use CustomEnchantmentTarget for sup

Documented artifact:
enchantments:
  harvesting: 3

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `misc/skyblock/challenge/plugin/AGENTS.md`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/misc/skyblock/challenge/plugin/AGENTS.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
