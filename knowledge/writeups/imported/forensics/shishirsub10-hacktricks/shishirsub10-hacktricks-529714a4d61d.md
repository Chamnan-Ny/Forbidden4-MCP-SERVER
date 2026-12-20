# Docker Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8B53735E2549A3C5`
> Repository: shishirsub10/hacktricks
> Original path: forensics/basic-forensic-methodology/docker-forensics.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/forensics/basic-forensic-methodology/docker-forensics.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

There are suspicions that some docker container was compromised: You can easily find the modifications done to this container with regards to the image with: In the previous command C means Changed and A, Added.\ If you find that some interesting file like /etc/shadow was modified you can download it from the container to check for malicious activity with: You can also compare it with the original one running a new container and extracting the file from it: If you find that some suspicious file was added you can access the container and check it:

## Concept

You can get basic information from the image running: You can also get a summary history of changes with: You can also generate a dockerfile from an image with:

## Objective

Reproduce the documented solution for Docker Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Container modification
- Container modification (command 2)
- Container modification (command 3)
- Images modifications

## Tools

file, docker

## Phases

### analysis: Container modification

There are suspicions that some docker container was compromised: You can easily find the modifications done to this container with regards to the image with: In the previous command C means Changed and A, Added.\ If you find that some interesting file like /etc/shadow was modified you can download it from the container to check for malicious activity with: You can also compare it with the original one running a new container and extracting the file from it: If you find that some suspicious file

```bash
docker ps
CONTAINER ID        IMAGE               COMMAND             CREATED             STATUS              PORTS               NAMES
cc03e43a052a        lamp-wordpress      "./run.sh"          2 minutes ago       Up 2 minutes        80/tcp              wordpress
```

### analysis: Container modification (command 2)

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

### analysis: Container modification (command 3)

There are suspicions that some docker container was compromised: You can easily find the modifications done to this container with regards to the image with: In the previous command C means Changed and A, Added.\ If you find that some interesting file like /etc/shadow was modified you can download it from the container to check for malicious activity with: You can also compare it with the original one running a new container and extracting the file from it: If you find that some suspicious file

```bash
docker cp wordpress:/etc/shadow.
```

### analysis: Images modifications

When you are given an exported docker image (probably in .tar format) you can use container-diff to extract a summary of the modifications: Then, you can decompress the image and access the blobs to search for suspicious files you may have found in the changes history:

```bash
docker save  > image.tar #Export the image to a .tar file
container-diff analyze -t sizelayer image.tar
container-diff analyze -t history image.tar
container-diff analyze -t metadata image.tar
```

### analysis: Images modifications (command 2)

When you are given an exported docker image (probably in .tar format) you can use container-diff to extract a summary of the modifications: Then, you can decompress the image and access the blobs to search for suspicious files you may have found in the changes history:

```bash
tar -xf image.tar
```

### analysis: Basic Analysis

You can get basic information from the image running: You can also get a summary history of changes with: You can also generate a dockerfile from an image with:

```bash
docker inspect
```

### analysis: Basic Analysis (command 2)

You can get basic information from the image running: You can also get a summary history of changes with: You can also generate a dockerfile from an image with:

```bash
docker history --no-trunc
```

### analysis: Basic Analysis (command 3)

You can get basic information from the image running: You can also get a summary history of changes with: You can also generate a dockerfile from an image with:

```bash
alias dfimage="docker run -v /var/run/docker.sock:/var/run/docker.sock --rm alpine/dfimage"
dfimage -sV=1.36 madhuakula/k8s-goat-hidden-in-layers>
```

### analysis: Dive

In order to find added/modified files in docker images you can also use the dive (download it from releases) utility: This allows you to navigate through the different blobs of docker images and check which files were modified/added. Red means added and yellow means modified. Use tab to move to the other view and space to collapse/open folders. With die you won't be able to access the content of the different stages of the image. To do so you will need to decompress each layer and access it.\ Yo

```bash
#First you need to load the image in your docker repo
sudo docker load < image.tar                                                                                                                                                                                                         1 ⨯
Loaded image: flask:latest

#And then open it with dive:
sudo dive flask:latest
```

### analysis: Dive (command 2)

In order to find added/modified files in docker images you can also use the dive (download it from releases) utility: This allows you to navigate through the different blobs of docker images and check which files were modified/added. Red means added and yellow means modified. Use tab to move to the other view and space to collapse/open folders. With die you won't be able to access the content of the different stages of the image. To do so you will need to decompress each layer and access it.\ Yo

```bash
tar -xf image.tar
for d in `find * -maxdepth 0 -type d`; do cd $d; tar -xf ./layer.tar; cd ..; done
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `forensics/basic-forensic-methodology/docker-forensics.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/forensics/basic-forensic-methodology/docker-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
