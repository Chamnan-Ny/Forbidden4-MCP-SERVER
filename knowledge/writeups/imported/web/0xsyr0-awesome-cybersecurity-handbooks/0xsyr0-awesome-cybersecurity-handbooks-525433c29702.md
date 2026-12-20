# Vulnerability Analysis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-411336C8155B9DFB`
> Repository: 0xsyr0/Awesome-Cybersecurity-Handbooks
> Original path: handbooks/02_vulnerability_analysis.md
> Source: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/02_vulnerability_analysis.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Aquatone beanshooter ike-scan Legion nikto Nuclei Shodan

## Concept

Aquatone beanshooter ike-scan Legion nikto Nuclei Shodan

## Objective

Reproduce the documented solution for Vulnerability Analysis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Testing for Subdomain Takeover
- Common Commands
- ike-scan
- Legion

## Tools

nikto, curl, file, git, responder

## Phases

### analysis: Testing for Subdomain Takeover

Perform the documented Testing for Subdomain Takeover step.

```bash
cat .txt | aquatone
```

### analysis: Common Commands

Perform the documented Common Commands step.

```bash
java -jar beanshooter-4.1.0-jar-with-dependencies.jar enum
java -jar beanshooter-4.1.0-jar-with-dependencies.jar standard   tonka
java -jar beanshooter-4.1.0-jar-with-dependencies.jar tonka shell
```

### recon: ike-scan

Perform the documented ike-scan step.

```bash
ike-scan -A 
ike-scan -A --trans=1,2,3,4,5 
ike-scan -A  --id=@ -P
```

### analysis: Legion

https://github.com/GoVanguard/legion/

**Expected:** $ sudo legion

### analysis: nikto

https://github.com/sullo/nikto

```bash
nikto -h 
nikto -host 127.0.0.1 -useproxy http://:3128
```

### recon: Scanning Target

Perform the documented Scanning Target step.

```bash
nuclei -target https:// -t nuclei-templates
```

### analysis: Rate Limiting

Perform the documented Rate Limiting step.

```bash
nuclei -target https:// -t nuclei-templates -rate-limit 5
```

### analysis: Set HTTP Header

Perform the documented Set HTTP Header step.

```bash
nuclei -target https:// -t nuclei-templates -header "User-Agent: Pentest" -header 'X-Red-Team: Assessment'
```

### analysis: Debugging Output

Perform the documented Debugging Output step.

```bash
nuclei -l /PATH/TO/FILE/ -t /PATH/TO/TEMPALTES/ -debug-req -rl 10
```

### recon: CISA Vulnerability Scan

Perform the documented CISA Vulnerability Scan step.

```bash
nuclei -tags cisa -list /PATH/TO/FILE/
```

### analysis: Finding Git-Secrets

Perform the documented Finding Git-Secrets step.

```bash
./nuclei -u https:// -t /PATH/TO/TEMPLATES/exposures/configs/git-config.yaml
./gitdumper.sh https:///.git/ /PATH/TO/FOLDER
./extractor.sh /PATH/TO/FOLDER /PATH/TO/FOLDER/
./trufflehog filesystem /PATH/TO/FOLDER/
```

### analysis: Initialising

Perform the documented Initialising step.

```bash
pip install shodan
shodan init
```

## Source

- Repository: `0xsyr0/Awesome-Cybersecurity-Handbooks`
- Path: `handbooks/02_vulnerability_analysis.md`
- Commit: `c5672bdd871a4f128abb237eaf677770874d5651`
- URL: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/02_vulnerability_analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
