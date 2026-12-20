---
id: challenge-index-046e96
name: index (390950)
description: If we cannot use docker command by default, we need to find the docker binary.
category: pwn
triggers: [index, general, unknown]
tools: [docker]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-e706872d3084
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# index

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-e706872d3084.json` (`TECH-7A77D11D4DC3DD55`)
**Source validation:** `imported`

## When to use

- index
- general
- Unknown

## Steps

### 1. Find Docker Binary

If we cannot use docker command by default, we need to find the docker binary.

```bash
find / -name "docker" 2>/dev/null
```

### 2. Check if Containers Running

In target machine, observe the network status by running netstat or ss command.

```bash
netstat -punta
# or
ss -ltu

# -------------------------------------------------------

tcp  0  0  127.0.0.1:2375  0.0.0.0:*  LISTEN  -
```

### 3. Run a New Container

First check the docker images listed. Then run a new container from the image. If you want to run a new container from a remote repository, run the following.

```bash
docker images
```

### 4. Run a New Container (command 2)

First check the docker images listed. Then run a new container from the image. If you want to run a new container from a remote repository, run the following.

```bash
# -d: detached mode (background)
# -p: map the port of the host to the port in the container
docker run -dp 80:80
```

### 5. Run a New Container (command 3)

First check the docker images listed. Then run a new container from the image. If you want to run a new container from a remote repository, run the following.

```bash
# --rm: Removes the anonymous volumes when the container is removed
# -i: interactive
# -t: tty
# --network=host: The container is not isolated from the Docker host. The IP address is your own home IP address.
docker run --rm -it --network=host /

# /bin/bash: spawn a shell within the container
docker run -it nginx /bin/bash
```

### 6. Build a Container Image

First off, create a Dockerfile in the root directory of the project. Now run the following command to build the container image. This command uses the Dockerfile.

```bash
FROM node:12-alpine

RUN apk add --no-cache python2 g++ make
WORKDIR /app
COPY . .
RUN yarn install --production
CMD ["node", "src/index.js"]
```

### 7. Build a Container Image (command 2)

First off, create a Dockerfile in the root directory of the project. Now run the following command to build the container image. This command uses the Dockerfile.

```bash
# -t: name a tag of the image
docker build -t  .
```

### 8. Pull a Docker Image

We need to download a docker image to start a container at first.

```bash
docker pull 
docker pull nginx

# Specify a tag
docker pull :
docker pull nginx:latest
docker pull nginx:stable
```

### 9. Publish a Docker Image

Before doing below, you need to sign up the Docker Hub and sign in, then create a new repository in your dashboard.

```bash
# Login
docker login -u 

# Tag a new image
docker tag  /

# Push
docker push /
```

## Placeholders to review

`LISTEN`, `FROM`, `RUN`, `WORKDIR`, `COPY`, `CMD`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
