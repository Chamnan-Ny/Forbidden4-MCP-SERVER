# Taking Notes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A40E1D996B136979`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/CCCamp/2023/web/Awesome_Notepad/note-pad/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/CCCamp/2023/web/Awesome_Notepad/note-pad/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

This is a note taking application. Implemented features are Create a note Edit and save notes Delete notes All notes are being persited in a database.

## Concept

This is a note taking application. Implemented features are Create a note Edit and save notes Delete notes All notes are being persited in a database.

## Objective

Reproduce the documented solution for Taking Notes and recover the flag.

## Prerequisites

- List of major libraries and tools: React (and create-react-app) React Router Apollo GraphQL Material-UI Express The following environment variables is used in the application REACT_APP_API_ROOT : url to API root (Example http://localhost:4000) REACT_APP_ROOT : url to APP root (Example http://localhost:3000)

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Images
- Images (command 2)
- Development
- Test

## Tools

file, git, docker

## Phases

### analysis: Images

filipstenbeck/note-app filipstenbeck/note-app-api There is a docker-compose.yaml file in this repository that can be used to start both services: Clone the repository:

```bash
git clone git@github.com:FilipStenbeck/note-app.git
```

### analysis: Images (command 2)

filipstenbeck/note-app filipstenbeck/note-app-api There is a docker-compose.yaml file in this repository that can be used to start both services: Clone the repository:

```bash
docker-compose up
```

### analysis: Development

Install and run in the app in development mode: Important The app requires that the backend API is up and running to work. Before starting make sure that the API is up.

```bash
yarn
yarn dev
```

### analysis: Test

There are som test included, to run test:

```bash
yarn test
```

### analysis: Build

To make a production optimized build:

```bash
yarn build
```

### analysis: Run

To run the application using the production ready build and serve it using the included node.js express server.

```bash
yarn start
```

### analysis: Docker

Build a docker image from the _Dockerfile_ included. To start both the app and the needed api. First make sure you have built both docker images. Instruction on how to build the docker for the API The following command can be used to create a docker image of the app:

```bash
yarn docker:build
```

### analysis: Docker (command 2)

Build a docker image from the _Dockerfile_ included. To start both the app and the needed api. First make sure you have built both docker images. Instruction on how to build the docker for the API The following command can be used to create a docker image of the app:

```bash
docker-compose up
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/CCCamp/2023/web/Awesome_Notepad/note-pad/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/CCCamp/2023/web/Awesome_Notepad/note-pad/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
