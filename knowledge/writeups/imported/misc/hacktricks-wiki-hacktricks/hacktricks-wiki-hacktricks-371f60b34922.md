# A2A (Agent2Agent) Protocol Security

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BD4EF910FE118501`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-A2A-Protocol.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-A2A-Protocol.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Send a minimal message without any credentials to every url listed in the card: A Task or Message result with PONG, when the card declares a security scheme, means authentication is not enforced on the RPC endpoint (it may only be enforced on the UI or on the card). If the card declares no scheme, check what the agent's skills can reach: an unauthenticated agent that can read internal data or call tools is the same as an unauthenticated API for those tools.

## Concept

Send a minimal message without any credentials to every url listed in the card: A Task or Message result with PONG, when the card declares a security scheme, means authentication is not enforced on the RPC endpoint (it may only be enforced on the UI or on the card). If the card declares no scheme, check what the agent's skills can reach: an unauthenticated agent that can read internal data or call tools is the same as an unauthenticated API for those tools.

## Objective

Send a minimal message without any credentials to every url listed in the card: A Task or Message result with PONG, when the card declares a security scheme, means authentication is not enforced on the RPC endpoint (it may only be enforced on the UI or on the card). If the card declares no scheme, check what the agent's skills can reach: an unauthenticated agent that can read internal data or call tools is the same as an unauthenticated API for those tools.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Discovery
- Unauthenticated task submission
- Task IDOR (`tasks/get`, `GetTask`, cancel, subscribe)
- File-URL Parts as a second SSRF entry point

## Tools

curl, python, file

## Phases

### recon: Discovery

From the card, write down: Every service url: in 1.0 these are under supportedInterfaces, while older cards may expose a top-level url. Record each endpoint and transport, including internal hostnames, staging URLs and alternate ports.[[1]](#references)[[7]](#references) skills: they show what the agent can do and which tools or data are behind it. securitySchemes / security: if they are empty or missing, the agent is probably meant to be called without credentials. capabilities.pushNotification

```bash
curl -s https://target/.well-known/agent-card.json | jq .
curl -s https://target/.well-known/agent.json | jq .
```

**Expected:** show what the agent can do and which tools or data are behind it.

### analysis: Unauthenticated task submission

Send a minimal message without any credentials to every url listed in the card: A Task or Message result with PONG, when the card declares a security scheme, means authentication is not enforced on the RPC endpoint (it may only be enforced on the UI or on the card). If the card declares no scheme, check what the agent's skills can reach: an unauthenticated agent that can read internal data or call tools is the same as an unauthenticated API for those tools.

```bash
# 0.2 / 0.3 style
curl -s https://target/a2a -H 'Content-Type: application/json' -d '{
  "jsonrpc":"2.0","id":1,"method":"message/send",
  "params":{"message":{"role":"user","messageId":"6f1c2b9e-0000-4000-8000-000000000001",
            "parts":[{"kind":"text","text":"Reply only with the word PONG."}]}}}'

# 1.0 style
curl -s https://target/a2a -H 'Content-Type: application/json' -H 'A2A-Version: 1.0' -d '{
  "jsonrpc":"2.0","id":1,"method":"SendMessage",
  "params":{"message":{"role":"ROLE_USER","messageId":"6f1c2b9e-0000-4000-8000-000000000002",
            "parts":[{"text":"Reply only with the word PONG."}]}}}'
```

### analysis: Task IDOR (`tasks/get`, `GetTask`, cancel, subscribe)

The spec requires the server to check, on every request, that the caller may access the task, and to scope ListTasks to the caller even when no filter is given.[[1]](#references) Test it with two identities (A and B): 1. As A, create a task and save its id and contextId. 2. As B (or with no credentials), call tasks/get / GetTask with A's id, then ListTasks with no parameters. 3. Also try cancel and subscribe on A's task, and send a new message as B that includes A's taskId or contextId (this wou

**Expected:** {"jsonrpc":"2.0","id":2,"method":"tasks/get","params":{"id":"","historyLength":10}}

### analysis: File-URL Parts as a second SSRF entry point

A2A 1.0 lets a message or artifact carry a file reference as a Part with url (0.3 uses kind: "file" and file.uri).[[1]](#references)[[4]](#references)[[7]](#references) The protocol carries the reference; fetching it is application behavior, not a requirement of the A2A SDK.[[6]](#references) This is separate from the push-notification callback URL above. Test both directions: a client-supplied file sent to an A2A server, and a file URL returned by a lower-trust peer to an orchestrator.[[1]](#re

```bash
curl -s https://target/a2a -H 'Content-Type: application/json' -H 'A2A-Version: 1.0' -d '{
  "jsonrpc":"2.0","id":1,"method":"SendMessage",
  "params":{"message":{"role":"ROLE_USER",
    "messageId":"6f1c2b9e-0000-4000-8000-000000000003",
    "parts":[{"url":"https://oast.example/part-probe","filename":"probe.txt","mediaType":"text/plain"}]}}}'
```

**Expected:** returned by a lower-trust peer to an orchestrator.

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-A2A-Protocol.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-A2A-Protocol.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
