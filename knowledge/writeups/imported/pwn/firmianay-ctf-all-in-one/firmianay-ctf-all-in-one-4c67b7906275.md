# 2.1.3 Docker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D384816C971AE54`
> Repository: firmianay/CTF-All-In-One
> Original path: doc/2.1.3_docker.md
> Source: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/2.1.3_docker.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF All In One
**Difficulty:** 

## Description

Public ctf all in one write-up for 2.1.3 Docker.

## Concept

Public ctf all in one write-up for 2.1.3 Docker.

## Objective

Reproduce the documented solution for 2.1.3 Docker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

socat, git, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
sudo apt install docker.io
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
git clone https://github.com/Eadom/ctf_xinetd.git
sudo docker build -t "helloworld" ./ctf_xinetd/
sudo docker run -d -p "0.0.0.0:10001:9999" -h "helloworld" --name="helloworld" helloworld
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
sudo docker images
REPOSITORY          TAG                 IMAGE ID            CREATED             SIZE
helloworld          latest              80b466e06d24        2 hours ago         372 MB
ubuntu              16.04               4a689991aa24        2 weeks ago         116 MB
sudo docker ps -a
CONTAINER ID        IMAGE               COMMAND             CREATED              STATUS              PORTS                     NAMES
8f8a5d22f68e        helloworld          "/start.sh"         About a minute ago   Up About a minute   0.0.0.0:10001->9999/tcp   helloworld
sudo docker stop 8f8a5d22f68e
8f8a5d22f68e
sudo docker rm 8f8a5d22f68e
8f8a5d22f68e
sudo docker rmi 80b466e06d24
Untagged: helloworld:latest
```

## Source

- Repository: `firmianay/CTF-All-In-One`
- Path: `doc/2.1.3_docker.md`
- Commit: `a105064770f3454d168c2c5cf5c0763fb7d5f6e3`
- URL: https://github.com/firmianay/CTF-All-In-One/blob/a105064770f3454d168c2c5cf5c0763fb7d5f6e3/doc/2.1.3_docker.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
