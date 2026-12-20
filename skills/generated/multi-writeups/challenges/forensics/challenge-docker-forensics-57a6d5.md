---
id: challenge-docker-forensics-57a6d5
name: Docker Forensics
description: There are suspicions that some docker container was compromised: You can easily find the modifications done to this container with regards to the image with: In the previous command C means Changed and A, Added.\ If you find that some interesting file like /etc/shadow was modified you can download it from the container to check for malicious activity with: You can also compare it with the original one running a new container and extracting the file from it: If you find that some suspicious file was added you can access the container and check it:
category: forensics
triggers: [docker forensics, general, unknown, docker, forensics]
tools: [file, docker]
artifacts: [.csv, .tar]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: shishirsub10-hacktricks-529714a4d61d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Docker Forensics

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-529714a4d61d.json` (`TECH-8B53735E2549A3C5`)
**Source validation:** `imported`

## When to use

- Docker Forensics
- general
- Unknown

## Steps

### 1. Container modification

There are suspicions that some docker container was compromised: You can easily find the modifications done to this container with regards to the image with: In the previous command C means Changed and A, Added.\ If you find that some interesting file like /etc/shadow was modified you can download it from the container to check for malicious activity with: You can also compare it with the original one running a new container and extracting the file from it: If you find that some suspicious file

```bash
docker ps
CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS               NAMES
cc03e43a052a        lamp-wordpress      "./run.sh"          2 minutes ago       Up 2 minutes        80/tcp              wordpress
```

### 2. Container modification (command 2)

There are suspicions that some docker container was compromised: You can easily find the modifications done to this container with regards to the image with: In the previous command C means Changed and A, Added.\ If you find that some interesting file like /etc/shadow was modified you can download it from the container to check for malicious activity with: You can also compare it with the original one running a new container and extracting the file from it: If you find that some suspicious file

```bash
docker diff wordpress
C /var
C /var/lib
C /var/lib/mysql
A /var/lib/mysql/ib_logfile0
A /var/lib/mysql/ib_logfile1
A /var/lib/mysql/ibdata1
A /var/lib/mysql/mysql
A /var/lib/mysql/mysql/time_zone_leap_second.MYI
A /var/lib/mysql/mysql/general_log.CSV
...
```

### 3. Container modification (command 3)

There are suspicions that some docker container was compromised: You can easily find the modifications done to this container with regards to the image with: In the previous command C means Changed and A, Added.\ If you find that some interesting file like /etc/shadow was modified you can download it from the container to check for malicious activity with: You can also compare it with the original one running a new container and extracting the file from it: If you find that some suspicious file

```bash
docker cp wordpress:/etc/shadow.
```

### 4. Images modifications

When you are given an exported docker image (probably in .tar format) you can use container-diff to extract a summary of the modifications: Then, you can decompress the image and access the blobs to search for suspicious files you may have found in the changes history:

```bash
docker save  > image.tar #Export the image to a .tar file
container-diff analyze -t sizelayer image.tar
container-diff analyze -t history image.tar
container-diff analyze -t metadata image.tar
```

### 5. Images modifications (command 2)

When you are given an exported docker image (probably in .tar format) you can use container-diff to extract a summary of the modifications: Then, you can decompress the image and access the blobs to search for suspicious files you may have found in the changes history:

```bash
tar -xf image.tar
```

### 6. Basic Analysis

You can get basic information from the image running: You can also get a summary history of changes with: You can also generate a dockerfile from an image with:

```bash
docker inspect
```

### 7. Basic Analysis (command 2)

You can get basic information from the image running: You can also get a summary history of changes with: You can also generate a dockerfile from an image with:

```bash
docker history --no-trunc
```

### 8. Basic Analysis (command 3)

You can get basic information from the image running: You can also get a summary history of changes with: You can also generate a dockerfile from an image with:

```bash
alias dfimage="docker run -v /var/run/docker.sock:/var/run/docker.sock --rm alpine/dfimage"
dfimage -sV=1.36 madhuakula/k8s-goat-hidden-in-layers>
```

### 9. Dive

In order to find added/modified files in docker images you can also use the dive (download it from releases) utility: This allows you to navigate through the different blobs of docker images and check which files were modified/added. Red means added and yellow means modified. Use tab to move to the other view and space to collapse/open folders. With die you won't be able to access the content of the different stages of the image. To do so you will need to decompress each layer and access it.\ Yo

```bash
#First you need to load the image in your docker repo
sudo docker load < image.tar                                                                                                                                                                                                         1 ⨯
Loaded image: flask:latest

#And then open it with dive:
sudo dive flask:latest
```

### 10. Dive (command 2)

In order to find added/modified files in docker images you can also use the dive (download it from releases) utility: This allows you to navigate through the different blobs of docker images and check which files were modified/added. Red means added and yellow means modified. Use tab to move to the other view and space to collapse/open folders. With die you won't be able to access the content of the different stages of the image. To do so you will need to decompress each layer and access it.\ Yo

```bash
tar -xf image.tar
for d in `find * -maxdepth 0 -type d`; do cd $d; tar -xf ./layer.tar; cd ..; done
```

## Placeholders to review

`CONTAINER`, `IMAGE`, `COMMAND`, `CREATED`, `STATUS`, `PORTS`, `NAMES`, `MYI`, `CSV`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
