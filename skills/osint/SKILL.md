---
id: osint-category-overview
name: OSINT category workflow
description: Category-level OSINT workflow: public information discovery, metadata, geolocation, username/domain/website analysis, and multi-source correlation.
category: osint
version: 1.0.0
level: category
triggers: [osint, geolocation, username, domain, public information, metadata, social media]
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
# OSINT category workflow

## Workflow

1. Extract identifiers and metadata from challenge-provided text/images; stay within public, challenge-provided identities.
2. Cross-reference public sources, maps/imagery, historical data, and timezone clues.
3. Correlate multiple independent clues and format the verified answer/flag exactly as requested.
