# Getting started

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3855078D95486E0`
> Repository: TCP1P/TECHCOMPFEST-CTF-2026-Quals
> Original path: Web/http3 0day/src/h3/examples/readme.md
> Source: https://github.com/TCP1P/TECHCOMPFEST-CTF-2026-Quals/blob/4dec18a5eed508ac09170bd85b36455c32d3de6f/Web/http3%200day/src/h3/examples/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** TECHCOMPFEST CTF 2026 Quals
**Difficulty:** 

## Description

To start the example server you can run following command: This will start an the HTTP/3 server, listening to 127.0.0.1 on port 4433. This also generates a self-signed certificate for encryption.

## Concept

To start the example server you can run following command: This will start an the HTTP/3 server, listening to 127.0.0.1 on port 4433. This also generates a self-signed certificate for encryption.

## Objective

Reproduce the documented solution for Getting started and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Start the Server
- Start the client
- Add some content to the Server
- Add some content to the Server (command 2)

## Tools

file, wireshark

## Phases

### analysis: Start the Server

To start the example server you can run following command: This will start an the HTTP/3 server, listening to 127.0.0.1 on port 4433. This also generates a self-signed certificate for encryption.

```bash
cargo run --example server -- --listen=127.0.0.1:4433
```

### analysis: Start the client

To start the example client you can run following command: This sends an HTTP request to the server.

```bash
cargo run --example client -- https://localhost:4433
```

### analysis: Add some content to the Server

So that the server responds something you can provide a directory with content files. To start the client simply put the file name behind the URI:

```bash
cargo run --example server -- --listen=127.0.0.1:4433 --dir=content/root
```

### analysis: Add some content to the Server (command 2)

So that the server responds something you can provide a directory with content files. To start the client simply put the file name behind the URI:

```bash
cargo run --example client -- https://localhost:4433/index.html
```

### analysis: Test against the Browser

The first step is to run the server. For Browsers to work the server have to listen to ipv6 (--listen=[::]:4433 ). Also the browser need a valid certificate (--cert=examples/cert.der --key=examples/key.der). Then run chromium and force it to use Quic. Now you can navigate to files in the root folder for example https://localhost:4433/index.html.

```bash
cargo run --example server -- --listen=[::]:4433 --dir=examples/root --cert=examples/cert.der --key=examples/key.der
```

### analysis: Test against the Browser (command 2)

The first step is to run the server. For Browsers to work the server have to listen to ipv6 (--listen=[::]:4433 ). Also the browser need a valid certificate (--cert=examples/cert.der --key=examples/key.der). Then run chromium and force it to use Quic. Now you can navigate to files in the root folder for example https://localhost:4433/index.html.

```bash
chromium --enable-quic --quic-version=h3 --origin-to-force-quic-on=localhost:4433
```

## Source

- Repository: `TCP1P/TECHCOMPFEST-CTF-2026-Quals`
- Path: `Web/http3 0day/src/h3/examples/readme.md`
- Commit: `4dec18a5eed508ac09170bd85b36455c32d3de6f`
- URL: https://github.com/TCP1P/TECHCOMPFEST-CTF-2026-Quals/blob/4dec18a5eed508ac09170bd85b36455c32d3de6f/Web/http3%200day/src/h3/examples/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
