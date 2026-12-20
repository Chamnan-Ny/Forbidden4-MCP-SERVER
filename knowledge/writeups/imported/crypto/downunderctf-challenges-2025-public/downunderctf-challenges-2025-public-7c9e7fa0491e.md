# Some tips to get you started

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-66093F1AD7DE53A4`
> Repository: downunderctf/Challenges_2025_Public
> Original path: crypto/good_game_well_played/src/GETTING_STARTED.md
> Source: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/crypto/good_game_well_played/src/GETTING_STARTED.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Challenges 2025 Public
**Difficulty:** 

## Description

Run the ./build.sh script from the handout. This will checkout the latest version of mpc-lib, apply the patch, and build the necessary binaries.

## Concept

Run the ./build.sh script from the handout. This will checkout the latest version of mpc-lib, apply the patch, and build the necessary binaries.

## Objective

Reproduce the documented solution for Some tips to get you started and recover the flag.

## Prerequisites

- To stand up a server, run the binary with no arguments, and wrap the command with socat like this: Then you can connect to the local instance with

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Running as a client vs running as a server
- How do I connect to a remote over TCP?
- How do I setup a local server instance for testing?
- How do I setup a local server instance for testing? (command 2)

## Tools

socat

## Phases

### analysis: Running as a client vs running as a server

Since MPC-CMP is symmetric between parties, the challenge binary can be run as both a client and a server, with the only difference being what ID each party identifies as. By default, my_id is set to SERVER_ID. This is what's running on the remote. To connect to a server as a client instead, run with client passed in argv[1].

```cpp
uint64_t my_id;
  if (argc > 1 && (strcmp(argv[1], "client") == 0)) {
    my_id = CLIENT_ID;
  } else {
    my_id = SERVER_ID;
  }
```

### analysis: How do I connect to a remote over TCP?

Wrap the challenge binary with socat. For example, to connect a client to a remote running at example.com:1337 you can do the following: stderr will print to the terminal for any debugging and logging you want to do.

```bash
socat EXEC:"./challenge client" tcp:example.com:1337
```

### analysis: How do I setup a local server instance for testing?

To stand up a server, run the binary with no arguments, and wrap the command with socat like this: Then you can connect to the local instance with

```bash
socat TCP-LISTEN:1337,bind=127.0.0.1 EXEC:"./challenge"
```

### analysis: How do I setup a local server instance for testing? (command 2)

To stand up a server, run the binary with no arguments, and wrap the command with socat like this: Then you can connect to the local instance with

```bash
socat EXEC:"./challenge client" tcp:127.0.0.1:1337
```

### analysis: How do I see what data is being transmitted by my client?

If you want to see what is being sent by your client or local server, swap EXEC out for SYSTEM together with tee like this:

```bash
socat TCP-LISTEN:1337,bind=127.0.0.1 SYSTEM:"./challenge | tee /dev/tty"
socat SYSTEM:"./challenge client | tee /dev/tty" tcp:127.0.0.1:1337
```

## Source

- Repository: `downunderctf/Challenges_2025_Public`
- Path: `crypto/good_game_well_played/src/GETTING_STARTED.md`
- Commit: `f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b`
- URL: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/crypto/good_game_well_played/src/GETTING_STARTED.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
