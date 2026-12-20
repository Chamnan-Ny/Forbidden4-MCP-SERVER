# container docker.en

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FEFB08FAE383965E`
> Repository: pwn2winctf/2018
> Original path: container-docker.en.md
> Source: https://github.com/pwn2winctf/2018/blob/5329e25e97bf834b5eadd0fb7858e654538b4f88/container-docker.en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

1 - Download the Dockerfile here and put it alone in a folder. 2 - Install docker: 3 - Enter the Dockerfile directory, and build the *base* image: 4 - Create a container from image (we are assuming here that your user's ssh key is the key that is in GitHub): 5 - Replace your GitHub infos in the variables, and install the platform dependencies inside the container: $ sudo docker restart pwn2win $ sudo docker exec -it pwn2win /bin/bash 6 - Back to README and follow from the fourth step onwards.

## Concept

1 - Download the Dockerfile here and put it alone in a folder. 2 - Install docker: 3 - Enter the Dockerfile directory, and build the *base* image: 4 - Create a container from image (we are assuming here that your user's ssh key is the key that is in GitHub): 5 - Replace your GitHub infos in the variables, and install the platform dependencies inside the container: $ sudo docker restart pwn2win $ sudo docker exec -it pwn2win /bin/bash 6 - Back to README and follow from the fourth step onwards.

## Objective

Reproduce the documented solution for container docker.en and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Instructions to install and use the Platform via Docker:
- Instructions to install and use the Platform via Docker: (command 2)
- Instructions to install and use the Platform via Docker: (command 3)

## Tools

curl, python, git, docker

## Phases

### analysis: Instructions to install and use the Platform via Docker:

1 - Download the Dockerfile here and put it alone in a folder. 2 - Install docker: 3 - Enter the Dockerfile directory, and build the *base* image: 4 - Create a container from image (we are assuming here that your user's ssh key is the key that is in GitHub): 5 - Replace your GitHub infos in the variables, and install the platform dependencies inside the container: $ sudo docker restart pwn2win $ sudo docker exec -it pwn2win /bin/bash 6 - Back to README and follow from the fourth step onwards.

```bash
sudo apt-get install docker.io
```

### analysis: Instructions to install and use the Platform via Docker: (command 2)

1 - Download the Dockerfile here and put it alone in a folder. 2 - Install docker: 3 - Enter the Dockerfile directory, and build the *base* image: 4 - Create a container from image (we are assuming here that your user's ssh key is the key that is in GitHub): 5 - Replace your GitHub infos in the variables, and install the platform dependencies inside the container: $ sudo docker restart pwn2win $ sudo docker exec -it pwn2win /bin/bash 6 - Back to README and follow from the fourth step onwards.

```bash
sudo docker build -t pwn2win .
```

### analysis: Instructions to install and use the Platform via Docker: (command 3)

1 - Download the Dockerfile here and put it alone in a folder. 2 - Install docker: 3 - Enter the Dockerfile directory, and build the *base* image: 4 - Create a container from image (we are assuming here that your user's ssh key is the key that is in GitHub): 5 - Replace your GitHub infos in the variables, and install the platform dependencies inside the container: $ sudo docker restart pwn2win $ sudo docker exec -it pwn2win /bin/bash 6 - Back to README and follow from the fourth step onwards.

```bash
sudo docker run --name pwn2win -it -v $HOME/.ssh/id_rsa:/root/.ssh/id_rsa pwn2win
```

## Source

- Repository: `pwn2winctf/2018`
- Path: `container-docker.en.md`
- Commit: `5329e25e97bf834b5eadd0fb7858e654538b4f88`
- URL: https://github.com/pwn2winctf/2018/blob/5329e25e97bf834b5eadd0fb7858e654538b4f88/container-docker.en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
