# IP Protection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E9B5014F3B93292D`
> Repository: pwn2winctf/challenges-2020
> Original path: rev-ip-protection/README.md
> Source: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/rev-ip-protection/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Challenges 2020
**Difficulty:** 

## Description

Intellectual Property Protection Corp is the market leader on hardware IP protection. Their product protects IP cores with "proprietary military-strength encryption technology" so that they can only be instantiated in a hardware design by supplying the correct license key. We were able to break into some Butcher Corp workstations and leak several IP cores they used in the rbs project. However, these IP cores are protected with IP Protection Corp technology, and we were not able to recover their license key. We are now recruiting talented reverse engineers to help us. Are you able to understand how IP Protection Corp technology *really* works? Please find attached a simple demo. If you find the correct license key, the test bench (Tb) will retrieve the flag from the protected design under test (Dut) and print it to the output. You can use Docker to run the test bench, e.g.:

## Concept

Intellectual Property Protection Corp is the market leader on hardware IP protection. Their product protects IP cores with "proprietary military-strength encryption technology" so that they can only be instantiated in a hardware design by supplying the correct license key. We were able to break into some Butcher Corp workstations and leak several IP cores they used in the rbs project. However, these IP cores are protected with IP Protection Corp technology, and we were not able to recover their license key. We are now recruiting talented reverse engineers to help us. Are you able to understand how IP Protection Corp technology *really* works? Please find attached a simple demo. If you find the correct license key, the test bench (Tb) will retrieve the flag from the protected design under test (Dut) and print it to the output. You can use Docker to run the test bench, e.g.:

## Objective

Reproduce the documented solution for IP Protection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Descrição

## Tools

docker

## Phases

### analysis: Descrição

A Intellectual Property Protection Corp é a empresa líder do mercado em proteção de propriedade intelectual de hardware. O produto deles protege IP cores com "tecnologia de criptografia proprietária de nível militar", de forma que só possam ser instanciados em um projeto de hardware caso fornecida a chave de licença correta. Nós conseguimos invadir algumas máquinas da Butcher Corp e vazar vários IP cores que eles usaram no projeto rbs. No entanto, esses IP cores estão protegidos com tecnologia d

```bash
docker build -t ip-protection .
docker run --rm ip-protection 123
```

## Source

- Repository: `pwn2winctf/challenges-2020`
- Path: `rev-ip-protection/README.md`
- Commit: `7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c`
- URL: https://github.com/pwn2winctf/challenges-2020/blob/7cd1fc3a31f9a91bbb84d4b96b442b2966ee2b3c/rev-ip-protection/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
