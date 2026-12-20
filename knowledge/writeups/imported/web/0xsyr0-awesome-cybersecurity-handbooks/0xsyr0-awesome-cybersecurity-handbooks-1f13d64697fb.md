# Social Engineering Tools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF9BF4A02AD8703A`
> Repository: 0xsyr0/Awesome-Cybersecurity-Handbooks
> Original path: handbooks/13_social_engineering_tools.md
> Source: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/13_social_engineering_tools.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Evilginx2 evilgophish Gophish Microsoft Windows Library Files Modlishka Storm Breaker The Social Engineering Toolkit (SET)

## Concept

Evilginx2 evilgophish Gophish Microsoft Windows Library Files Modlishka Storm Breaker The Social Engineering Toolkit (SET)

## Objective

Reproduce the documented solution for Social Engineering Tools and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Installation
- Alternatively with Redirectors
- Basic Commands
- Prepare Certificates

## Tools

wget, python, file, openssl, git

## Phases

### analysis: Installation

Perform the documented Installation step.

```bash
sudo apt-get install golang
git clone https://github.com/kgretzky/evilginx2.git
cd evilginx2
make
sudo ./build/evilginx -p ./phishlets
```

### analysis: Alternatively with Redirectors

Perform the documented Alternatively with Redirectors step.

```bash
sudo ./build/evilginx -p ./phishlets -t ./redirectors -developer
```

### analysis: Basic Commands

Perform the documented Basic Commands step.

**Expected:** : phishlets
: lures
: sessions

### analysis: Prepare Certificates

Perform the documented Prepare Certificates step.

```bash
sudo cp /root/.evilginx/crt/ca.crt /usr/local/share/ca-certificates/evilginx.crt
sudo update-ca-certificates
```

### analysis: Domain Setup

Perform the documented Domain Setup step.

```bash
: config domain 
: config ipv4
```

### analysis: Phishlets

https://help.evilginx.com/community/guides/phishlets https://github.com/An0nUD4Y/Evilginx2-Phishlets

```bash
: phishlets hostname  
: phishlets enable
```

### analysis: Lures

https://help.evilginx.com/community/guides/lures

```bash
: lures create 
: lures get-url
```

### analysis: Session Handling

Perform the documented Session Handling step.

```bash
: sessions
: sessions
```

### analysis: Installation

Perform the documented Installation step.

```bash
git clone https://github.com/fin3ss3g0d/evilgophish
chmod +x setup.sh
./setup.sh
```

### analysis: Port Forwarding

Perform the documented Port Forwarding step.

```bash
ssh -L 3333:localhost:3333 @
```

### analysis: Tmux

Tmux Pane Gophish Tmux Pane evilginx3

```bash
./gophish
```

**Expected:** $ tmux

### analysis: Tmux (command 2)

Tmux Pane Gophish Tmux Pane evilginx3

```bash
sudo ./evilginx3 -g /PATH/TO/evilgophish/gophish/gophish.db -p /PATH/TO/evilgophish/evilginx3/legacy_phishlets
```

**Expected:** $ tmux

## Source

- Repository: `0xsyr0/Awesome-Cybersecurity-Handbooks`
- Path: `handbooks/13_social_engineering_tools.md`
- Commit: `c5672bdd871a4f128abb237eaf677770874d5651`
- URL: https://github.com/0xsyr0/Awesome-Cybersecurity-Handbooks/blob/c5672bdd871a4f128abb237eaf677770874d5651/handbooks/13_social_engineering_tools.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
