# Issues with Debugging

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2A2C49D239AD721D`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/InCTF/2020/Secret_Service/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/InCTF/2020/Secret_Service/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

The Dockerfile has been provided along with the other handout files. All you have to do is build and run the container. Take the ID of container and -> When inside the container , you might want to enter tmux environment to be able to attach gdb. Before entering tmux environment , you also might want to enable mouse scrolling with Most of the utilities to debug properly have been installed already , feel free to update the Dockerfile according to your needs. Happy Hacking :)

## Concept

The Dockerfile has been provided along with the other handout files. All you have to do is build and run the container. Take the ID of container and -> When inside the container , you might want to enter tmux environment to be able to attach gdb. Before entering tmux environment , you also might want to enable mouse scrolling with Most of the utilities to debug properly have been installed already , feel free to update the Dockerfile according to your needs. Happy Hacking :)

## Objective

Reproduce the documented solution for Issues with Debugging and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Setting up Docker env
- Setting up Docker env (command 2)
- Setting up Docker env (command 3)

## Tools

gdb, docker

## Phases

### analysis: Setting up Docker env

The Dockerfile has been provided along with the other handout files. All you have to do is build and run the container. Take the ID of container and -> When inside the container , you might want to enter tmux environment to be able to attach gdb. Before entering tmux environment , you also might want to enable mouse scrolling with Most of the utilities to debug properly have been installed already , feel free to update the Dockerfile according to your needs. Happy Hacking :)

```bash
sudo docker build -t container .
sudo docker run -dit --privileged container
sudo docker ps
```

### analysis: Setting up Docker env (command 2)

The Dockerfile has been provided along with the other handout files. All you have to do is build and run the container. Take the ID of container and -> When inside the container , you might want to enter tmux environment to be able to attach gdb. Before entering tmux environment , you also might want to enable mouse scrolling with Most of the utilities to debug properly have been installed already , feel free to update the Dockerfile according to your needs. Happy Hacking :)

```bash
sudo docker exec -it  /bin/bash
```

### analysis: Setting up Docker env (command 3)

The Dockerfile has been provided along with the other handout files. All you have to do is build and run the container. Take the ID of container and -> When inside the container , you might want to enter tmux environment to be able to attach gdb. Before entering tmux environment , you also might want to enable mouse scrolling with Most of the utilities to debug properly have been installed already , feel free to update the Dockerfile according to your needs. Happy Hacking :)

```bash
echo "set -g mouse on" >> ~/.tmux.conf
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/InCTF/2020/Secret_Service/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/InCTF/2020/Secret_Service/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
