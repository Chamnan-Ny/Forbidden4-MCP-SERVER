---
id: challenge-pdf-generation-e089f4
name: PDF Generation
description: These files are used to generate PDF's for Simple XML dashboards.
category: misc
triggers: [pdf generation, general, ctf 11, pdf, generation]
tools: [python, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-646689d43ea0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# PDF Generation

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-646689d43ea0.json` (`TECH-246E5B5C432AA6E1`)
**Source validation:** `imported`

## When to use

- PDF Generation
- general
- CTF 11

## Steps

### 1. Debugging

log-local.cfg is the method of raising the log level . This file should be added (if not already existing) at $SPLUNK_HOME/etc/log-local.cfg. For example is: source

**Expected:** [python] splunk = DEBUG splunk.appserver = DEBUG splunk.appserver.controllers = DEBUG # at DEBUG level the proxy controller will log the contents of all requests and responses # this can be very verbose and is not recommended for production use splunk.appserver.controllers.proxy = DEBUG splunk.appserver.lib = DEBUG splunk.pdfgen = INFO splunk.archiver_restoration = INFO

### 2. PDFKit, highcharts-jsdom, node_charting.js

How PDFKit is being used inside highcharts-jsdom for node_charting.js. source Documented artifact: graph TD buildit.py --> jsdom buildit.py --> pdfkit jsdom --> highcharts-jsdom pdfkit --> highcharts-jsdom highcharts-jsdom[highcharts-jsdom.js] --> node_charting.js

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
