# environment

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-699801DB47B29AD8`
> Repository: ctf-wiki/ctf-wiki
> Original path: docs/en/docs/pwn/linux/user-mode/environment.md
> Source: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/en/docs/pwn/linux/user-mode/environment.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Wiki
**Difficulty:** 

## Description

To make sure that our exploitation script can make attacks on remote successfully, usually we need to deploy a same operating environment locally, and have the local attacking test successfully on local before exploiting on remote. However, as various CTF challenges will always have different environments, it will waste lots of your storage to hold many of different and entire OS environments. As what we usually need to only the Libc environment besides the target itself, it might be a solution to try to load different libc.so.6 executables with arguments like LD_PRELOAD while running the target programs of Pwn challenges. However such approaches are not always avaliable due to complex executation-dependencies chains including ld and some other things, which will result in segmentation falut while doing the crossing-version Libc loading and executing. Though user-mode executables in Linu

## Concept

To make sure that our exploitation script can make attacks on remote successfully, usually we need to deploy a same operating environment locally, and have the local attacking test successfully on local before exploiting on remote. However, as various CTF challenges will always have different environments, it will waste lots of your storage to hold many of different and entire OS environments. As what we usually need to only the Libc environment besides the target itself, it might be a solution to try to load different libc.so.6 executables with arguments like LD_PRELOAD while running the target programs of Pwn challenges. However such approaches are not always avaliable due to complex executation-dependencies chains including ld and some other things, which will result in segmentation falut while doing the crossing-version Libc loading and executing. Though user-mode executables in Linu

## Objective

Reproduce the documented solution for environment and recover the flag.

## Prerequisites

- To make sure that our exploitation script can make attacks on remote successfully, usually we need to deploy a same operating environment locally, and have the local attacking test successfully on local before exploiting on remote. However, as various CTF challenges will always have different environments, it will waste lots of your storage to hold many of different and entire OS environments. As  Install: python3 -m pip install --upgrade pip; python3 -m pip install --upgrade pwntools; sudo apt-get install -y gdb

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build a Docker image for Pwn
- Build a Docker image for Pwn (command 2)
- Build a Docker image for Pwn (command 3)
- Create container from Docker image

## Tools

curl, wget, netcat, python, pwntools, gdb, file, ida, git, docker, z3

## Phases

### analysis: Build a Docker image for Pwn

Here's a Docker template including usual tools for solving Pwn challenegs. You can also modify it freely according to your needs: You shall create a file named Dockerfile in an empty directory with contents above, and then run the following commands in terminal: If you could not build the docker image due to some network issues, using proxy may be a solution. All you need to do is to add following configurations in your Dockerfile: dockerfile ENV HTTP_PROXY=http://your-proxy:port ENV HTTPS_PROXY

Documented artifact:
FROM ubuntu:24.04

ARG DEBIAN_FRONTEND=noninteractive

# pre-install softwares
RUN dpkg --add-architecture i386
RUN apt-get -y update && apt-get upgrade -y
RUN apt-get install -y lib32z1 apt-transport-https \
    python3 python3-pip python3-venv python3-poetry python3-dev python3-setuptools \
    libglib2.0-dev libfdt-dev libpixman-1-dev zlib1g-dev libc6-dbg libc6-dbg:i386 libgcc-s1:i386 \
    vim nano netcat-openbsd openssh-server git unzip curl tmux konsole wget sudo \
    bison flex build-essential gcc-multilib \
    qemu-system-x86 qemu-user qemu-user-binfmt \
    gcc gdb gdbserver gdb-multiarch clang lldb make cmake

# enable ssh login
RUN rm -f /etc/service/sshd/down
RUN sed -ri 's/^#?PermitRootLogin\s+.*/PermitRootLogin yes/' /etc/ssh/sshd_config &&\
    sed -ri 's/#UseDNS\ no/UseDNS\ no/g' /etc/ssh/sshd_config && \
    sed -ri "s/StrictModes yes/StrictModes no/g" /etc/ssh/sshd_config && \
    sed -ri "s/UsePAM yes/UsePAM no/g" /etc/ssh/sshd_config

# enab

### analysis: Build a Docker image for Pwn (command 2)

Here's a Docker template including usual tools for solving Pwn challenegs. You can also modify it freely according to your needs: You shall create a file named Dockerfile in an empty directory with contents above, and then run the following commands in terminal: If you could not build the docker image due to some network issues, using proxy may be a solution. All you need to do is to add following configurations in your Dockerfile: dockerfile ENV HTTP_PROXY=http://your-proxy:port ENV HTTPS_PROXY

```bash
docker build -t pwnenv_ubuntu24 .
```

### analysis: Build a Docker image for Pwn (command 3)

Here's a Docker template including usual tools for solving Pwn challenegs. You can also modify it freely according to your needs: You shall create a file named Dockerfile in an empty directory with contents above, and then run the following commands in terminal: If you could not build the docker image due to some network issues, using proxy may be a solution. All you need to do is to add following configurations in your Dockerfile: dockerfile ENV HTTP_PROXY=http://your-proxy:port ENV HTTPS_PROXY

```bash
docker images
REPOSITORY                                       TAG       IMAGE ID       CREATED             SIZE
pwnenv_ubuntu24                                  latest    64f87a598f87   2 hours ago    3.6GB
```

### analysis: Create container from Docker image

We can run the following command to create a container from the Docker image we've just built: Arguments of this command are: d： Running the container in the background. p 25000:22： map the port 22 of the container to the local port 25000 name=pwn24： name of the container is assigned as pwn24 v ~/Desktop/CTF:/CTF ： map the local directory ~/Desktop/CTF into the directory /CTF inside the container, so that we can access local files directly inside the container pwnenv_ubuntu24：Docker image used t

```bash
docker run \
	-d \
	-p 25000:22 \
	--name=pwn24 \
	-v ~/Desktop/CTF:/CTF \
	pwnenv_ubuntu24
```

### analysis: Create container from Docker image (command 2)

We can run the following command to create a container from the Docker image we've just built: Arguments of this command are: d： Running the container in the background. p 25000:22： map the port 22 of the container to the local port 25000 name=pwn24： name of the container is assigned as pwn24 v ~/Desktop/CTF:/CTF ： map the local directory ~/Desktop/CTF into the directory /CTF inside the container, so that we can access local files directly inside the container pwnenv_ubuntu24：Docker image used t

```bash
docker exec -w /CTF \
        -e TERM=xterm-256color \
        -u ubuntu \
        -it pwn24 \
        bash
```

### analysis: Create container from Docker image (command 3)

We can run the following command to create a container from the Docker image we've just built: Arguments of this command are: d： Running the container in the background. p 25000:22： map the port 22 of the container to the local port 25000 name=pwn24： name of the container is assigned as pwn24 v ~/Desktop/CTF:/CTF ： map the local directory ~/Desktop/CTF into the directory /CTF inside the container, so that we can access local files directly inside the container pwnenv_ubuntu24：Docker image used t

```bash
docker cp local_source_path container_name:target_path_in_container
docker cp container_name:source_path_in_container local_target_path
```

### analysis: For Wayland

For DE under Wayland, we need to add the following additional arguments while creating the container: Then all we need to do is to configure the context.terminal before calling gdb.attach() as follow, note that you should choose the right statement according to your desktop environment:

```bash
docker run \
	-d \
	-p "25000:22" \
	--name=pwn24 \
	-v ~/Desktop/CTF:/CTF \
	-e XDG_RUNTIME_DIR=/tmp \
	-e DISPLAY=$DISPLAY \
	-e WAYLAND_DISPLAY=$WAYLAND_DISPLAY \
	-v $XDG_RUNTIME_DIR/$WAYLAND_DISPLAY:/tmp/$WAYLAND_DISPLAY \
	-e QT_QPA_PLATFORM=wayland \
	pwnenv_ubuntu24
```

### analysis: For Wayland (command 2)

For DE under Wayland, we need to add the following additional arguments while creating the container: Then all we need to do is to configure the context.terminal before calling gdb.attach() as follow, note that you should choose the right statement according to your desktop environment:

```python
context.terminal = ['konsole', '-e', 'sh', '-c'] # for KDE
context.terminal = ['gnome-terminal', '-e', 'sh', '-c'] # for Gnome
```

### analysis: For X11

For DE under X11, we need to add the following additional arguments while creating the container: Then all we need to do is to configure the context.terminal before calling gdb.attach() as follow, note that you should choose the right statement according to your desktop environment: Refer to Running pwnlib gdb (pwntools) feature inside Docker.

```bash
docker run \
	-d \
	-p "25000:22" \
	--name=pwn24 \
	-v ~/Desktop/CTF:/CTF \
	-v /tmp/.X11-unix:/tmp/.X11-unix \
	-e DISPLAY=$DISPLAY \
	pwnenv_ubuntu24
```

### analysis: For X11 (command 2)

For DE under X11, we need to add the following additional arguments while creating the container: Then all we need to do is to configure the context.terminal before calling gdb.attach() as follow, note that you should choose the right statement according to your desktop environment: Refer to Running pwnlib gdb (pwntools) feature inside Docker.

```python
context.terminal = ['konsole', '-e', 'sh', '-c'] # for KDE
context.terminal = ['gnome-terminal', '-e', 'sh', '-c'] # for Gnome
```

### analysis: Confiogure venv

Sometimes you may encounter error messages like this while running pip command, which is due to the security restriction configuration of the Linux distro you use: To handle this problem, we can choose to use the venv module to create a virtual environment, which ensures the security of the system, and using such strategy also make us easy to rebuild the whole environment while in need. To create a venv, we just need to run the following command(if the directory dose not existed, it'll be create

Documented artifact:
error: externally-managed-environment

× This environment is externally managed
╰─> To install Python packages system-wide, try
    zypper install python311-xyz, where xyz is the package
    you are trying to install.
    
    If you wish to install a non-rpm packaged Python package,
    create a virtual environment using python3.11 -m venv path/to/venv.
    Then use path/to/venv/bin/python and path/to/venv/bin/pip.
    
    If you wish to install a non-rpm packaged Python application,
    it may be easiest to use `pipx install xyz`, which will manage a
    virtual environment for you. Install pipx via `zypper install python311-pipx` .

note: If you believe this is a mistake, please contact your Python installation or OS distribution provider. You can override this, at the risk of breaking your Python installation or OS, by passing --break-system-packages.

### analysis: Confiogure venv (command 2)

Sometimes you may encounter error messages like this while running pip command, which is due to the security restriction configuration of the Linux distro you use: To handle this problem, we can choose to use the venv module to create a virtual environment, which ensures the security of the system, and using such strategy also make us easy to rebuild the whole environment while in need. To create a venv, we just need to run the following command(if the directory dose not existed, it'll be create

```bash
python3 -m venv your_venv_direcory_path
```

## Source

- Repository: `ctf-wiki/ctf-wiki`
- Path: `docs/en/docs/pwn/linux/user-mode/environment.md`
- Commit: `22795492eff4b7ffa633a041db5302b03a9120d3`
- URL: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/en/docs/pwn/linux/user-mode/environment.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
