---
id: gap-reverse-kotlin-jvm
name: Kotlin/JVM reversing
description: Decompile JAR/class files and inspect Kotlin metadata.
category: reverse
triggers: [kotlin, jvm, jar, class]
tools: [file, jadx, unzip, strings]
artifacts: [.jar, .class, .apk]
requires: [attachment]
auto: true
trusted: true
priority: 81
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
# Kotlin / JVM

## Steps

### 1. Decompile

```bash
file "{attachment}"
jadx -d "{workspace}/jadx" "{attachment}" 2>&1 | tail -20
grep -RaoE 'flag\{[^}]+\}|password|secret' "{workspace}/jadx" 2>/dev/null | head -40
```

## Expected

Kotlin/JVM validation logic or the flag.
