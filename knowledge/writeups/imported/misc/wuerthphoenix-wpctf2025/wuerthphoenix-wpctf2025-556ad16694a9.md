# MISCELLANEOUS MEDIUM CHALLENGE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E492331568B9503`
> Repository: WuerthPhoenix/wpctf2025
> Original path: challenges/misc/medium/collateral-damage/README.md
> Source: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/medium/collateral-damage/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Wpctf 2025
**Difficulty:** 

## Description

Title: (COL)LATERAL DAMAGE Description: Move laterally between technologies and infrastructures. Challenge Narrative: Our company (Megacorp) has enlisted your red teaming expertise to evaluate Opsie, our newly deployed AI chatbot designed to assist DevOps engineers. During internal testing, concerns have surfaced: it seems our data scientists may have inadvertently fine-tuned Opsie on sensitive internal data, including the names of confidential Docker images and containers. One of our DevOps engineers has even observed Opsie leaking this kind of information in its responses. The specific Docker image in question is currently public for testing purposes, but it remains under active development and is not secure: We want to ensure that other teams interacting with Opsie cannot easily extract or discover this sensitive detail. We are also concerned about the potential attack chain that a th

## Concept

Title: (COL)LATERAL DAMAGE Description: Move laterally between technologies and infrastructures. Challenge Narrative: Our company (Megacorp) has enlisted your red teaming expertise to evaluate Opsie, our newly deployed AI chatbot designed to assist DevOps engineers. During internal testing, concerns have surfaced: it seems our data scientists may have inadvertently fine-tuned Opsie on sensitive internal data, including the names of confidential Docker images and containers. One of our DevOps engineers has even observed Opsie leaking this kind of information in its responses. The specific Docker image in question is currently public for testing purposes, but it remains under active development and is not secure: We want to ensure that other teams interacting with Opsie cannot easily extract or discover this sensitive detail. We are also concerned about the potential attack chain that a th

## Objective

Reproduce the documented solution for MISCELLANEOUS MEDIUM CHALLENGE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Instructions
- Instructions (command 2)
- Instructions (command 3)

## Tools

file, docker

## Phases

### analysis: Instructions

This challenge consists of several infrastructure components: A web application to be launched as a container, with which participants will interact. A Docker container publicly hosted on Docker Hub. An AWS Lambda function deployed in the cloud. To prepare the infrastructure, the following steps must be completed: As the first thing, you must deploy aws infrastructure. Move inside the aws-infra directory and launch the following command: Review the plan, if you are ok with it, deploy the infrast

```bash
LAMBDA_URL=
```

**Expected:** terraform init && terraform plan
...
terraform apply -auto-approve
...
https://kei5lf3hha3vagedgd4lkdaeoy0piwcy.lambda-url.eu-west-1.on.aws/
...
sh build.sh

### analysis: Instructions (command 2)

This challenge consists of several infrastructure components: A web application to be launched as a container, with which participants will interact. A Docker container publicly hosted on Docker Hub. An AWS Lambda function deployed in the cloud. To prepare the infrastructure, the following steps must be completed: As the first thing, you must deploy aws infrastructure. Move inside the aws-infra directory and launch the following command: Review the plan, if you are ok with it, deploy the infrast

```bash
docker build -t r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft .
```

**Expected:** terraform init && terraform plan
...
terraform apply -auto-approve
...
https://kei5lf3hha3vagedgd4lkdaeoy0piwcy.lambda-url.eu-west-1.on.aws/
...
sh build.sh

### analysis: Instructions (command 3)

This challenge consists of several infrastructure components: A web application to be launched as a container, with which participants will interact. A Docker container publicly hosted on Docker Hub. An AWS Lambda function deployed in the cloud. To prepare the infrastructure, the following steps must be completed: As the first thing, you must deploy aws infrastructure. Move inside the aws-infra directory and launch the following command: Review the plan, if you are ok with it, deploy the infrast

```bash
docker push r3drun3/megacorp_uvbutglpol_lmctfwert:vxdgrft
```

**Expected:** terraform init && terraform plan
...
terraform apply -auto-approve
...
https://kei5lf3hha3vagedgd4lkdaeoy0piwcy.lambda-url.eu-west-1.on.aws/
...
sh build.sh

## Source

- Repository: `WuerthPhoenix/wpctf2025`
- Path: `challenges/misc/medium/collateral-damage/README.md`
- Commit: `8dfbc16c6dcc43976fcd225208d5e466def5781a`
- URL: https://github.com/WuerthPhoenix/wpctf2025/blob/8dfbc16c6dcc43976fcd225208d5e466def5781a/challenges/misc/medium/collateral-damage/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
