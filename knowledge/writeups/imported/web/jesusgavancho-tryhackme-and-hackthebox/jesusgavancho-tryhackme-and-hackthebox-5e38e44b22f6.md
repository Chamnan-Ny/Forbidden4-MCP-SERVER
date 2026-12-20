# Intro to Docker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-90636FACD719393B`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Intro to Docker.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20to%20Docker.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn to create, build and deploy Docker containers!

## Concept

Learn to create, build and deploy Docker containers!

## Objective

Reproduce the documented solution for Intro to Docker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Managing Docker Images
- Managing Docker Images (command 2)
- Managing Docker Images (command 3)
- Task 3 Running Your First Container

## Tools

gobuster, curl, file, docker

## Phases

### analysis: Managing Docker Images

Docker Pull Before we can run a Docker container, we will first need an image. Recall from the “Intro to Containerisation” room that images are instructions for what a container should execute. There’s no use running a container that does nothing! In this room, we will use the Nginx image to run a web server within a container. Before downloading the image, let’s break down the commands and syntax required to download an image. Images can be downloaded using the docker pull command and providing

Documented artifact:
cmnatic@thm:~$ docker pull nginx
Using default tag: latest
latest: Pulling from library/nginx
-- omitted for brevity --
Status: Downloaded newer image for nginx:latest
cmnatic@thm:~$

**Expected:** showing the downloading of the "Nginx" image By running this command, we are downloading the latest version of the image titled “nginx”.

### analysis: Managing Docker Images (command 2)

Docker Pull Before we can run a Docker container, we will first need an image. Recall from the “Intro to Containerisation” room that images are instructions for what a container should execute. There’s no use running a container that does nothing! In this room, we will use the Nginx image to run a web server within a container. Before downloading the image, let’s break down the commands and syntax required to download an image. Images can be downloaded using the docker pull command and providing

```shell-session
cmnatic@thm:~$ docker image

Usage:  docker image COMMAND

Manage images

Commands:
  build       Build an image from a Dockerfile
  history     Show the history of an image
  import      Import the contents from a tarball to create a filesystem image
  inspect     Display detailed information on one or more images
  load        Load an image from a tar archive or STDIN
  ls          List images
  prune       Remove unused images
  pull        Pull an image or a repository from a registry
  push        Push an image or a repository to a registry
  rm          Remove one or more images
  save        Save one or more images to a tar archive (streamed to STDOUT by default)
  tag         Create a tag TARGET_IMAGE that refers to SOURCE_IMAGE

Run 'docker image COMMAND --help' for more information on a command.
cmnatic@thm:~$
```

**Expected:** showing the downloading of the "Nginx" image By running this command, we are downloading the latest version of the image titled “nginx”.

### analysis: Managing Docker Images (command 3)

Docker Pull Before we can run a Docker container, we will first need an image. Recall from the “Intro to Containerisation” room that images are instructions for what a container should execute. There’s no use running a container that does nothing! In this room, we will use the Nginx image to run a web server within a container. Before downloading the image, let’s break down the commands and syntax required to download an image. Images can be downloaded using the docker pull command and providing

Documented artifact:
cmnatic@thm:~$ docker image ls
REPOSITORY   TAG       IMAGE ID       CREATED       SIZE
ubuntu       22.04     2dc39ba059dc   10 days ago   77.8MB
nginx        latest    2b7d6430f78d   2 weeks ago   142MB
cmnatic@thm:~$

**Expected:** showing the downloading of the "Nginx" image By running this command, we are downloading the latest version of the image titled “nginx”.

### analysis: Task 3  Running Your First Container

The Docker run command creates running containers from images. This is where commands from the Dockerfile (as well as our own input at runtime) are run. Because of this, it must be some of the first syntaxes you learn. The command works in the following way: docker run [OPTIONS] IMAGE_NAME [COMMAND] [ARGUMENTS...] the options enclosed in brackets are not required for a container to run. Docker containers can be run with various options - depending on how we will use the container. This task will

Documented artifact:
cmnatic@thm-intro-to-docker:~$ docker run -it helloworld /bin/bash
root@30eff5ed7492:/#

**Expected:** showing a container being launched in 'interactive' mode We can verify that we have successfully launched a shell because our prompt will change to another user account and hostname.

### analysis: Task 3  Running Your First Container (command 2)

The Docker run command creates running containers from images. This is where commands from the Dockerfile (as well as our own input at runtime) are run. Because of this, it must be some of the first syntaxes you learn. The command works in the following way: docker run [OPTIONS] IMAGE_NAME [COMMAND] [ARGUMENTS...] the options enclosed in brackets are not required for a container to run. Docker containers can be run with various options - depending on how we will use the container. This task will

Documented artifact:
cmnatic@thm:~/intro-to-docker$ docker ps
CONTAINER ID   IMAGE                           COMMAND        CREATED        STATUS      PORTS     NAMES                                                                                      
                             
a913a8f6e30f   cmnatic/helloworld:latest   "sleep"   1 months ago   Up 3 days   0.0.0.0:8000->8000/tcp   helloworld
cmnatic@thm:~/intro-to-docker$

**Expected:** showing a container being launched in 'interactive' mode We can verify that we have successfully launched a shell because our prompt will change to another user account and hostname.

### analysis: Task 3  Running Your First Container (command 3)

The Docker run command creates running containers from images. This is where commands from the Dockerfile (as well as our own input at runtime) are run. Because of this, it must be some of the first syntaxes you learn. The command works in the following way: docker run [OPTIONS] IMAGE_NAME [COMMAND] [ARGUMENTS...] the options enclosed in brackets are not required for a container to run. Docker containers can be run with various options - depending on how we will use the container. This task will

Documented artifact:
cmnatic@thm:~/intro-to-docker$ docker ps -a
CONTAINER ID   IMAGE                             COMMAND                  CREATED             STATUS     PORTS    NAMES                                                                                  
00ba1eed0826   gobuster:cmnatic                  "./gobuster dir -url…"   an hour ago   Exited an hour ago practical_khayyam

**Expected:** showing a container being launched in 'interactive' mode We can verify that we have successfully launched a shell because our prompt will change to another user account and hostname.

### analysis: Task 4  Intro to Dockerfiles

Dockerfiles play an essential role in Docker. Dockerfiles is a formatted text file which essentially serves as an instruction manual for what containers should do and ultimately assembles a Docker image. You use Dockerfiles to contain the commands the container should execute when it is built. To get started with Dockerfiles, we need to know some basic syntax and instructions. Dockerfiles are formatted in the following way: INSTRUCTION argument First, let’s cover some essential instructions: Now

Documented artifact:
# THIS IS A COMMENT
# Use Ubuntu 22.04 as the base operating system of the container
FROM ubuntu:22.04

# Set the working directory to the root of the container
WORKDIR / 

# Create helloworld.txt
RUN touch helloworld.txt

**Expected:** ┌──(witty㉿kali)-[~/Downloads/DockerLearn]
└─$ sudo docker build -t helloworld .
Sending build context to Docker daemon  2.048kB
Step 1/3 : FROM ubuntu:22.04
22.04: Pulling from library/ubuntu
Digest: sha256:6120be6a2b7ce665d0cbddc3ce6eae60fe94637c6a66985312d1f02f63cc0bcd
Status: Downloaded newer image for ubuntu:22.04
 ---> 99284ca6cea0
Step 2/3 : WORKDIR /
 ---> Running in 154c40c08944
Removing intermediate container 154c40c08944
 ---> 0c587c40adcf
Step 3/3 : RUN touch helloworld.txt
 ---> Running in 7bef454e48a2
Removing intermediate container 7bef454e48a2
 ---> 63e10990ca58
Successfully built 63e10990ca58
Successfully tagged helloworld:latest
                                                                                                                          
┌──(witty㉿kali)-[~/Downloads/DockerLearn]
└─$ ls
Dockerfile
                                                                                                                          
┌──(witty㉿kali)-[~/Downloads/DockerLearn

### analysis: Task 4  Intro to Dockerfiles (command 2)

Dockerfiles play an essential role in Docker. Dockerfiles is a formatted text file which essentially serves as an instruction manual for what containers should do and ultimately assembles a Docker image. You use Dockerfiles to contain the commands the container should execute when it is built. To get started with Dockerfiles, we need to know some basic syntax and instructions. Dockerfiles are formatted in the following way: INSTRUCTION argument First, let’s cover some essential instructions: Now

Documented artifact:
# Use Ubuntu 22.04 as the base operating system of the container
FROM ubuntu:22.04

# Set the working directory to the root of the container
WORKDIR / 

# Create helloworld.txt
RUN touch helloworld.txt

**Expected:** ┌──(witty㉿kali)-[~/Downloads/DockerLearn]
└─$ sudo docker build -t helloworld .
Sending build context to Docker daemon  2.048kB
Step 1/3 : FROM ubuntu:22.04
22.04: Pulling from library/ubuntu
Digest: sha256:6120be6a2b7ce665d0cbddc3ce6eae60fe94637c6a66985312d1f02f63cc0bcd
Status: Downloaded newer image for ubuntu:22.04
 ---> 99284ca6cea0
Step 2/3 : WORKDIR /
 ---> Running in 154c40c08944
Removing intermediate container 154c40c08944
 ---> 0c587c40adcf
Step 3/3 : RUN touch helloworld.txt
 ---> Running in 7bef454e48a2
Removing intermediate container 7bef454e48a2
 ---> 63e10990ca58
Successfully built 63e10990ca58
Successfully tagged helloworld:latest
                                                                                                                          
┌──(witty㉿kali)-[~/Downloads/DockerLearn]
└─$ ls
Dockerfile
                                                                                                                          
┌──(witty㉿kali)-[~/Downloads/DockerLearn

### analysis: Task 4  Intro to Dockerfiles (command 3)

Dockerfiles play an essential role in Docker. Dockerfiles is a formatted text file which essentially serves as an instruction manual for what containers should do and ultimately assembles a Docker image. You use Dockerfiles to contain the commands the container should execute when it is built. To get started with Dockerfiles, we need to know some basic syntax and instructions. Dockerfiles are formatted in the following way: INSTRUCTION argument First, let’s cover some essential instructions: Now

Documented artifact:
cmnatic@thm:~$ docker build -t helloworld .
Sending build context to Docker daemon  4.778MB
Step 1/3 : FROM ubuntu:22.04
22.04: Pulling from library/ubuntu
2b55860d4c66: Pull complete
Digest: sha256:20fa2d7bb4de7723f542be5923b06c4d704370f0390e4ae9e1c833c8785644c1
Status: Downloaded newer image for ubuntu:22.04
 ---> 2dc39ba059dc
Step 2/3 : WORKDIR /
 ---> Running in 64d497097f8a
Removing intermediate container 64d497097f8a
 ---> d6bd1253fd4e
Step 3/3 : RUN touch helloworld.txt
 ---> Running in 54e94c9774be
Removing intermediate container 54e94c9774be
 ---> 4b11fc80fdd5
Successfully built 4b11fc80fdd5
Successfully tagged helloworld:latest
cmnatic@thm:~$

**Expected:** ┌──(witty㉿kali)-[~/Downloads/DockerLearn]
└─$ sudo docker build -t helloworld .
Sending build context to Docker daemon  2.048kB
Step 1/3 : FROM ubuntu:22.04
22.04: Pulling from library/ubuntu
Digest: sha256:6120be6a2b7ce665d0cbddc3ce6eae60fe94637c6a66985312d1f02f63cc0bcd
Status: Downloaded newer image for ubuntu:22.04
 ---> 99284ca6cea0
Step 2/3 : WORKDIR /
 ---> Running in 154c40c08944
Removing intermediate container 154c40c08944
 ---> 0c587c40adcf
Step 3/3 : RUN touch helloworld.txt
 ---> Running in 7bef454e48a2
Removing intermediate container 7bef454e48a2
 ---> 63e10990ca58
Successfully built 63e10990ca58
Successfully tagged helloworld:latest
                                                                                                                          
┌──(witty㉿kali)-[~/Downloads/DockerLearn]
└─$ ls
Dockerfile
                                                                                                                          
┌──(witty㉿kali)-[~/Downloads/DockerLearn

### analysis: Task 5  Intro to Docker Compose

Let’s first understand what Docker Compose is and why it’s worth understanding. So far, we’ve only interacted with containers individually. Docker Compose, in summary, allows multiple containers (or applications) to interact with each other when needed while running in isolation from one another. You may have noticed a problem with Docker so far. More often than not, applications require additional services to run, which we cannot do in a single container. For example, modern - dynamic - website

Documented artifact:
version: '3.3'
services:
  web:
    build: ./web
    networks:
      - ecommerce
    ports:
      - '80:80'

  database:
    image: mysql:latest
    networks:
      - ecommerce
    environment:
      - MYSQL_DATABASE=ecommerce
      - MYSQL_USERNAME=root
      - MYSQL_ROOT_PASSWORD=helloword
    
networks:
  ecommerce:

**Expected:** shows how containers are deployed together using Docker Compose Vs.

### analysis: Task 7  Practical

Start Machine Deploy the virtual machine attached to this task by pressing the green "Start Machine" button. After fully loading, the virtual machine will appear in split view in your web browser. If you don't see the VM, click the blue "Show Split View" button located at the top right near the top of this page. Answer the questions below Connect to the machine. What is the name of the container that is currently running? Look at the name column when using the command to list running Docker cont

Documented artifact:
cmnatic@thm-intro-to-docker:~$ docker ps -a
CONTAINER ID   IMAGE          COMMAND                   CREATED        STATUS                      PORTS     NAMES
73de43b5b4ee   webserver      "apache2ctl -D FOREG…"    8 months ago   Exited (137) 8 months ago             clever_clarke
a16c6f07ad09   0006d36bde5f   "/bin/sh -c 'echo \"Congrats! Have a flag: {REDACTED}" > /var/www/html/index.html

EXPOSE 80
CMD ["apache2ctl", "-D", "FOREGROUND"]

cmnatic@thm-intro-to-docker:~$ docker run -d --name webserver -p 80:80  webserver
a46282e6a5f1ad4e9b416aaeee992ecfaefd2ef58029541456cd1b11e420b90e

https://10-10-113-243.p.thmlabs.com/

Congrats! Have a flag: <REDACTED_FLAG>

**Expected:** Show Split View" button located at the top right near the top of this page.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Intro to Docker.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Intro%20to%20Docker.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
