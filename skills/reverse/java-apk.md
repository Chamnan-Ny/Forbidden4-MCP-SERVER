---
id: gap-reverse-java-apk
name: Java and APK reversing
description: Decompile JAR/APK/DEX files with jadx and inspect manifest/resources.
category: reverse
triggers: [java, apk, dex, jadx, android]
tools: [jadx, unzip, strings]
artifacts: [.apk, .jar, .dex, .class]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-zerion-malware-1315-solves-50-points-a69241]
references: [skill:reverse-category-overview, skill:challenge-zerion-malware-1315-solves-50-points-a69241]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Java / APK

## Steps

### 1. Decompile

```bash
file "{attachment}"
jadx -d "{workspace}/jadx" "{attachment}" 2>&1 | tail -20
grep -RaoE 'flag\{[^}]+\}|password|secret' "{workspace}/jadx" 2>/dev/null | head -40
```

### 2. Inspect resources

```bash
unzip -l "{attachment}" 2>/dev/null | head -80
strings -a "{attachment}" | grep -aE 'flag|http|secret' | head -40
```

## Expected

Decompiled validation code, hardcoded credentials, or the flag.
