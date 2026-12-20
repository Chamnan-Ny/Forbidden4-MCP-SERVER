# ctf xinetd

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4CF91415784D9C84`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/RCTF/2022/pwn/MyCarsShowSpeed/docker/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RCTF/2022/pwn/MyCarsShowSpeed/docker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Ctfs
**Difficulty:** 

## Description

Put files to floder bin. They'll be copied to /home/ctf. Update the flag at the same time. Edit ctf.xinetd. replace ./helloworld to your command. You can also edit Dockerfile, ctf.xinetd, start.sh to custom your environment.

## Concept

Put files to floder bin. They'll be copied to /home/ctf. Update the flag at the same time. Edit ctf.xinetd. replace ./helloworld to your command. You can also edit Dockerfile, ctf.xinetd, start.sh to custom your environment.

## Objective

Reproduce the documented solution for ctf xinetd and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build
- Run
- Capture traffic

## Tools

docker, tcpdump

## Phases

### analysis: Build

DO NOT use *bin* as challenge's name

```bash
docker build -t "speed_game" .
```

### analysis: Run

pub_port is the port you want to expose to the public network.

```bash
docker run -d -p "0.0.0.0:pub_port:9999" -h "speed_game" --name="speed_game" speed_game
```

### analysis: Build

DO NOT use *bin* as challenge's name

```bash
docker build -t "helloworld" .
```

### analysis: Run

pub_port is the port you want to expose to the public network.

```bash
docker run -d -p "0.0.0.0:pub_port:9999" -h "helloworld" --name="helloworld" helloworld
```

### analysis: Capture traffic

If you want to capture challenge traffic, just run tcpdump on the host. Here is an example.

```bash
tcpdump -w helloworld.pcap -i eth0 port pub_port
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/RCTF/2022/pwn/MyCarsShowSpeed/docker/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RCTF/2022/pwn/MyCarsShowSpeed/docker/README.md
- Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/RCTF/2022/pwn/_money/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
