# PDF Generation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-246E5B5C432AA6E1`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Hard/Haze/Splunk/share/splunk/pdf/README.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Hard/Haze/Splunk/share/splunk/pdf/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

These files are used to generate PDF's for Simple XML dashboards.

## Concept

These files are used to generate PDF's for Simple XML dashboards.

## Objective

Reproduce the documented solution for PDF Generation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Debugging
- PDFKit, highcharts-jsdom, node_charting.js

## Tools

python, file

## Phases

### analysis: Debugging

log-local.cfg is the method of raising the log level . This file should be added (if not already existing) at $SPLUNK_HOME/etc/log-local.cfg. For example is: source

**Expected:** [python]
splunk = DEBUG
splunk.appserver = DEBUG
splunk.appserver.controllers = DEBUG
# at DEBUG level the proxy controller will log the contents of all requests and responses
# this can be very verbose and is not recommended for production use
splunk.appserver.controllers.proxy = DEBUG
splunk.appserver.lib = DEBUG
splunk.pdfgen = INFO
splunk.archiver_restoration = INFO

### analysis: PDFKit, highcharts-jsdom, node_charting.js

How PDFKit is being used inside highcharts-jsdom for node_charting.js. source

Documented artifact:
graph TD
    buildit.py --> jsdom
    buildit.py --> pdfkit
    jsdom --> highcharts-jsdom
    pdfkit --> highcharts-jsdom
    highcharts-jsdom[highcharts-jsdom.js] --> node_charting.js

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Hard/Haze/Splunk/share/splunk/pdf/README.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Hard/Haze/Splunk/share/splunk/pdf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
