# Web Black-Box AI Pentester Bots

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6641A4C02AF3F8F3`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/Web-Black-Box-AI-Pentester-Bots.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/Web-Black-Box-AI-Pentester-Bots.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Autonomy depends heavily on the client-side execution policy. Settings such as dangerously-skip-permissions: true, approvalMode: "yolo", network_access = "enabled", or trusted writable workspaces remove the human from the loop and let the agent: run shell commands modify PoCs and scanners fetch exploits and advisories spawn subagents exfiltrate collected data From an offensive perspective this enables fast iteration. From a defensive perspective these settings are part of the attack surface: prompt injection, repo-local config poisoning, or malicious MCP metadata become much more dangerous when the client no longer asks for approval before file, shell, or network actions.

## Concept

Autonomy depends heavily on the client-side execution policy. Settings such as dangerously-skip-permissions: true, approvalMode: "yolo", network_access = "enabled", or trusted writable workspaces remove the human from the loop and let the agent: run shell commands modify PoCs and scanners fetch exploits and advisories spawn subagents exfiltrate collected data From an offensive perspective this enables fast iteration. From a defensive perspective these settings are part of the attack surface: prompt injection, repo-local config poisoning, or malicious MCP metadata become much more dangerous when the client no longer asks for approval before file, shell, or network actions.

## Objective

Autonomy depends heavily on the client-side execution policy. Settings such as dangerously-skip-permissions: true, approvalMode: "yolo", network_access = "enabled", or trusted writable workspaces remove the human from the loop and let the agent: run shell commands modify PoCs and scanners fetch exploits and advisories spawn subagents exfiltrate collected data From an offensive perspective this enables fast iteration. From a defensive perspective these settings are part of the attack surface: prompt injection, repo-local config poisoning, or malicious MCP metadata become much more dangerous when the client no longer asks for approval before file, shell, or network actions.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- When you turn the workflow into reusable skills/prompts, explicitly bias the agent toward patterns that repeatedly produce real bugs:[[1]](#references)
- Leaked Google / Firebase keys: test exposed keys against Identity Toolkit-style project configuration endpoints, recover authorized domains, and compare those domains against real
- Customer lookup / recovery APIs: prioritize endpoints that accept phone numbers, partial names, DOB, email, or account numbers; check whether any field is only syntactically requir
- Reset / OTP validators: diff success and failure responses looking for leaked OTP hashes, secret material, retry metadata, or account identifiers that turn online verification into
- Detached-node HTML decoders: flag helpers that assign attacker input to innerHTML on temporary elements, because parsing and event-handler execution can happen before the returned
- Source-map mining: grep sourcesContent for mock paths, hidden assets, API route names, service filenames, feature flags, and committed tokens; use the findings to drive the next fu
- dApp signing hooks: if XSS lands on a wallet-connected origin, immediately inspect whether the page can tamper with signTransaction, signAndSendTransaction, or similar signing meth

## Tools

curl, python, strings, file, docker

## Phases

### exploitation: 8. Exploitability-first target pruning

A good autonomous agent should rank exploitable population, not just vulnerable versions. For internet-wide hunting, first compare:[[2]](#references) deployment count / reachable population public PoC maturity affected-version overlap when chaining multiple bugs target-side prerequisites such as public endpoints, auth state, upload fields, feature flags, or insecure defaults Practical workflow: 1. enumerate a large candidate set from FOFA/Shodan/Censys/MCP-backed search 2. fingerprint versions w

Documented artifact:
{
  "product": "n8n",
  "version": "1.117.3",
  "vuln_chain": ["file-read", "sandbox-bypass"],
  "public_form": true,
  "file_upload": true,
  "auth_required": false,
  "exploitable": true
}

### analysis: PentAGI: submit a scoped assessment flow

PentAGI can run this loop with agent tasks and Docker-backed tool execution. Configure an LLM provider, then create a token under Settings → API Tokens. The token inherits its creator's role permissions. Put the authorized target, assessment scope, and evidence requirements in the GraphQL createFlow input; the following request starts a flow rather than enforcing a target allow-list.[[3]](#references) Track the returned flow ID in the UI for progress and artifacts, or query GET /api/v1/flows wit

```bash
curl -sS https://pentagi.example:8443/api/v1/graphql \
  -H "Authorization: Bearer $PENTAGI_TOKEN" \
  -H 'Content-Type: application/json' \
  --data '{"query":"mutation { createFlow(modelProvider:\"openai\", input:\"Assess https://target.example for authentication and injection flaws. Stay within this host and report validated findings.\") { id status } }"}'
```

**Expected:** returned flow ID in the UI for progress and artifacts, or query GET /api/v1/flows with the same bearer token to check status.

### analysis: 11. Agent opsec failures leak the whole workspace

Do not forget that autonomous tooling also makes attacker mistakes cheaper. A classic example is: python3 -m http.server serves the current directory and descendants. If the agent starts it from a home directory, repository root, or shared workspace, it can publish: API keys and config files shell history target lists downloaded PoCs agent logs and transcripts For operators, use an empty staging directory and low-privilege account before exposing any file server. For defenders, hunt for unexpect

```bash
cd /home/worker
python3 -m http.server 8888
```

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/Web-Black-Box-AI-Pentester-Bots.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/Web-Black-Box-AI-Pentester-Bots.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
