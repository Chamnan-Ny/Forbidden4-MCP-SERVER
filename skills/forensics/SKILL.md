---
id: forensics-category-overview
name: Forensics category workflow
description: Category-level forensics workflow: artifact triage, carving, filesystem/memory/pcap/log analysis, timeline reconstruction, and correlation.
category: forensics
version: 1.0.0
level: category
triggers: [forensics, pcap, disk image, memory dump, carve, logs, timeline]
tools: []
artifacts: []
requires: []
auto: false
trusted: true
priority: 60
network: false
validation: authored
evaluation_status: authored
depends_on: []
references: []
created_at: 2026-12-20
updated_at: 2026-12-20
---
# Forensics category workflow

## Workflow

1. Inventory every artifact, hash it, and identify embedded signatures/archives before extracting.
2. Analyze specialized formats (pcap, disk/memory, registry/EVTX, logs, documents, databases).
3. Correlate clues across artifacts, normalize timestamps to UTC, and bind every candidate to exact byte/record evidence.
