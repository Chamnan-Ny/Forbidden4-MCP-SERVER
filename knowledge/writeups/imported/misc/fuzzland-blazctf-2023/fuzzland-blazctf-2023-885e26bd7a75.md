# Paradigm CTF Infra

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4BEF4B466BC394AA`
> Repository: fuzzland/blazctf-2023
> Original path: infrastructure/README.md
> Source: https://github.com/fuzzland/blazctf-2023/blob/935b686081e771aaf56e1a09c2b8bc4b425f4696/infrastructure/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Blazctf 2023
**Difficulty:** 

## Description

The kctf-challenge image acts as a standard image on top of the kCTF base image. It's optional, not required, but provides the following features: Adds the /bin/kctf_persist_env and /bin/kctf_restore_env scripts for use with kctf_drop_privs, which resets all environment variables (this might be removed if a better way of passing configuration variables is identified) Adds a common nsjail.cfg for use with Anvil. The usefulness of running the Anvil server inside nsjail is debatable, as a lot of security features need to be disabled (timeouts, resource limits, etc). The file is also poorly-named, and may be changed in the future

## Concept

The kctf-challenge image acts as a standard image on top of the kCTF base image. It's optional, not required, but provides the following features: Adds the /bin/kctf_persist_env and /bin/kctf_restore_env scripts for use with kctf_drop_privs, which resets all environment variables (this might be removed if a better way of passing configuration variables is identified) Adds a common nsjail.cfg for use with Anvil. The usefulness of running the Anvil server inside nsjail is debatable, as a lot of security features need to be disabled (timeouts, resource limits, etc). The file is also poorly-named, and may be changed in the future

## Objective

Reproduce the documented solution for Paradigm CTF Infra and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Getting Started
- Getting Started (command 2)
- Getting Started (command 3)

## Tools

netcat, file, docker

## Phases

### analysis: Getting Started

To run the CTF infrastructure locally, simply run the following commands: To run the CTF infrastructure in kCTF, you'll need to do the following: Now you'll be able to build and test challenges in kCTF:

```bash
cd paradigmctf.py
docker compose up
```

### analysis: Getting Started (command 2)

To run the CTF infrastructure locally, simply run the following commands: To run the CTF infrastructure in kCTF, you'll need to do the following: Now you'll be able to build and test challenges in kCTF:

```bash
# create the cluster if it doesn't exist
kctf cluster create --type kind local-cluster

# build the image
(cd paradigmctf.py; docker build gcr.io/paradigmxyz/infra/paradigmctf.py:latest)

# push the image to kind
kind load docker-image --name "${CLUSTER_NAME}" "gcr.io/paradigmxyz/infra/paradigmctf.py:latest"

# create all the resources
kubectl apply kubernetes/ctf-server.yaml

# port forward the anvil proxy for local access
kubectl port-forward service/anvil-proxy 8545:8545 &
```

### analysis: Getting Started (command 3)

To run the CTF infrastructure locally, simply run the following commands: To run the CTF infrastructure in kCTF, you'll need to do the following: Now you'll be able to build and test challenges in kCTF:

```bash
# start the challenge
kctf chal start

# port forward the challenge
kctf chal debug port-forward --port 1337 --local-port 1337 &

# connect to the challenge
nc 127.0.0.1 1337
```

## Source

- Repository: `fuzzland/blazctf-2023`
- Path: `infrastructure/README.md`
- Commit: `935b686081e771aaf56e1a09c2b8bc4b425f4696`
- URL: https://github.com/fuzzland/blazctf-2023/blob/935b686081e771aaf56e1a09c2b8bc4b425f4696/infrastructure/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
