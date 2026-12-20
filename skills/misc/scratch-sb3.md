---
id: gap-misc-scratch-sb3
name: Scratch .sb3 analysis
description: Unpack a Scratch 3 project, read project.json, and recover variables, scripts, and hidden assets.
category: misc
triggers: [scratch, sb3, project.json, scratch vm]
tools: [unzip, python3, jq]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 72
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-andra-fe5af2]
references: [skill:misc-category-overview, skill:challenge-andra-fe5af2]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Scratch .sb3 analysis

## Steps

### 1. Unpack the project

```bash
mkdir -p "{workspace}/sb3" && unzip -o "{attachment}" -d "{workspace}/sb3" >/dev/null
ls -la "{workspace}/sb3" | head -30
```

### 2. Read variables and stage

```bash
python3 - <<'PY'
import json, pathlib
p = pathlib.Path("{workspace}/sb3/project.json")
d = json.loads(p.read_text())
for t in d.get("targets", []):
    print("target", t.get("name"), "vars", {k: v[1] for k, v in t.get("variables", {}).items()})
    print("  blocks", len(t.get("blocks", {})))
PY
```

### 3. Decode assets and scripts

```bash
find "{workspace}/sb3" -type f | sed -n '1,60p'
python3 - <<'PY'
import json, pathlib
d = json.loads(pathlib.Path("{workspace}/sb3/project.json").read_text())
for t in d.get("targets", []):
    for bid, b in t.get("blocks", {}).items():
        if isinstance(b, dict) and b.get("opcode") in ("data_setvariableto", "looks_say", "event_whenflagclicked"):
            print(t.get("name"), bid, b.get("opcode"), b.get("fields"), b.get("inputs"))
PY
```

Check costumes/sounds for embedded text or hidden files; `strings` every asset.

## Expected

Recovered variables, script logic, or hidden asset containing the flag.
