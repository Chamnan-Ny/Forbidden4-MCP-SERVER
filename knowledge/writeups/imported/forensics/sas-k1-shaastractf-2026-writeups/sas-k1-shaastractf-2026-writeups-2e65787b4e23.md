# The Traitor's Portfolio

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8B72741F65A63EBE`
> Repository: sas-k1/ShaastraCTF-2026-Writeups
> Original path: Forensics/Finals/The Traitor's Portfolio/solution.md
> Source: https://github.com/sas-k1/ShaastraCTF-2026-Writeups/blob/c83abbd18cb25454034d07b154e9591e37d5cf9f/Forensics/Finals/The%20Traitor's%20Portfolio/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** Unknown
**Difficulty:** 

## Description

The challenge mentions that the given tar file is a Docker image. So, we first load the Docker image and run the container. We can see that the application is listening on port 5000. So, restart the container by mapping port 5000 to the container. After opening the website in the browser, nothing suspicious can be found on the website or in its source code. Next, we check how the Docker image is created using docker history. We can see that a file named portfolio_demo.mkv is copied and then deleted from the Docker image. Since Docker images are built in layers, files deleted in later layers still exist in earlier layers. So, we extract the Docker image tar file and search the layers for the deleted file. The extracted file is a Matroska video file. Playing the video shows a rickroll, but an error appears regarding opening the font attachment. Inspecting the video using ffmpeg shows multi

## Concept

The challenge mentions that the given tar file is a Docker image. So, we first load the Docker image and run the container. We can see that the application is listening on port 5000. So, restart the container by mapping port 5000 to the container. After opening the website in the browser, nothing suspicious can be found on the website or in its source code. Next, we check how the Docker image is created using docker history. We can see that a file named portfolio_demo.mkv is copied and then deleted from the Docker image. Since Docker images are built in layers, files deleted in later layers still exist in earlier layers. So, we extract the Docker image tar file and search the layers for the deleted file. The extracted file is a Matroska video file. Playing the video shows a rickroll, but an error appears regarding opening the font attachment. Inspecting the video using ffmpeg shows multi

## Objective

Reproduce the documented solution for The Traitor's Portfolio and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
docker load -i portfolio.tar
docker run traitor-portfolio
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
docker run -p 5000:5000 traitor-portfolio
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
docker history traitor-portfolio
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
tar -xf portfolio.tar
cd blobs/sha256
for f in *; do tar -tf "$f" 2>/dev/null | grep "portfolio_demo.mkv" && echo "Found in: $f"; done
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
ffmpeg -i portfolio_demo.mkv
ffmpeg -dump_attachment:t:0 rubik_bold.ttf -i portfolio_demo.mkv
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
ffmpeg -i portfolio_demo.mkv -map 0:s:0 subtitles_1.ass
ffmpeg -i portfolio_demo.mkv -map 0:s:1 subtitles_2.ass
```

## Source

- Repository: `sas-k1/ShaastraCTF-2026-Writeups`
- Path: `Forensics/Finals/The Traitor's Portfolio/solution.md`
- Commit: `c83abbd18cb25454034d07b154e9591e37d5cf9f`
- URL: https://github.com/sas-k1/ShaastraCTF-2026-Writeups/blob/c83abbd18cb25454034d07b154e9591e37d5cf9f/Forensics/Finals/The%20Traitor's%20Portfolio/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
