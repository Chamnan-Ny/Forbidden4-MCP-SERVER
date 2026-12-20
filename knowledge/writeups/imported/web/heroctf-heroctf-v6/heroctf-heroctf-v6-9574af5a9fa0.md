# README players

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4300E2DF62743EBA`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Web/Telechat/README_players.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Web/Telechat/README_players.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

In order to run the challenge, you can launch the Telechat application with the following environment variables : Moreover, you have to run the nodejs server :

## Concept

In order to run the challenge, you can launch the Telechat application with the following environment variables : Moreover, you have to run the nodejs server :

## Objective

Reproduce the documented solution for README players and recover the flag.

## Prerequisites

- As we suggest you, run an instance of the challenge inside a virtual machine. You can download the ISO from here : https://releases.ubuntu.com/jammy/ubuntu-22.04.5-desktop-amd64.iso After the setup is done, follow those steps (run as root): For the application to work, Telechat is handling a custom protocol (deeplink) that you can find in the file "telechat.desktop". For all URIs "telechat://" to

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build the electron application
- Build the electron application (command 2)
- Setup the VM
- Run the challenge

## Tools

curl, file

## Phases

### analysis: Build the electron application

The electron application, on the remote instance, run as a compiled binary, so do the same on the local installation ! The command to build the electron application, for a linux x64 computer is the following : Please note that if you're using macos or windows, or running an 32 bits computer, the command must be changed. For example, if you're building it on windows, the command will be : If complete, you will see the binary corresponding to the electron application in the release folder.

```bash
cd client
electron-packager . Telechat --platform=linux --arch=x64 --out=release --asar --overwrite
```

### analysis: Build the electron application (command 2)

The electron application, on the remote instance, run as a compiled binary, so do the same on the local installation ! The command to build the electron application, for a linux x64 computer is the following : Please note that if you're using macos or windows, or running an 32 bits computer, the command must be changed. For example, if you're building it on windows, the command will be : If complete, you will see the binary corresponding to the electron application in the release folder.

```bash
cd client
electron-packager . Telechat --platform=win32 --arch=x64 --out=release --asar --overwrite
```

### analysis: Setup the VM

As we suggest you, run an instance of the challenge inside a virtual machine. You can download the ISO from here : https://releases.ubuntu.com/jammy/ubuntu-22.04.5-desktop-amd64.iso After the setup is done, follow those steps (run as root): For the application to work, Telechat is handling a custom protocol (deeplink) that you can find in the file "telechat.desktop". For all URIs "telechat://" to be understand by your computer (on Ubuntu 22.04) you have to create (or move from the challenge tar

```bash
gcc getflag.c -o getflag
chmod u+s ./getflag
mv getflag /
echo "<REDACTED_FLAG>" > /root/flag.txt
```

**Expected:** [Desktop Entry]
Version=1.0
Name=Telechat
Comment=Telechat Application
Exec=/path/to/telechat/binary %u
Terminal=false
Type=Application
Categories=Utility;
MimeType=x-scheme-handler/telechat;

### analysis: Run the challenge

In order to run the challenge, you can launch the Telechat application with the following environment variables : Moreover, you have to run the nodejs server :

```bash
cd $PATH_TO_TELECHAT # replace $PATH_TO_SOURCES by the path were you compiled the electron application
API_URL=http://localhost:3000 BOT_REVIEW=1 ./Telechat
```

### analysis: Run the challenge (command 2)

In order to run the challenge, you can launch the Telechat application with the following environment variables : Moreover, you have to run the nodejs server :

```bash
cd $PATH_TO_SOURCES # replace $PATH_TO_SOURCES by the path were you extract the challenge
npm install
PORT=3000 node index.js
```

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Web/Telechat/README_players.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Web/Telechat/README_players.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
