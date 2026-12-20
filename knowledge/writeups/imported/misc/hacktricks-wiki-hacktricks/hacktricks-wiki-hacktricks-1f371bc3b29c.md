# Burp MCP: LLM-assisted traffic review

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CACF6D4F0CF9132D`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-Burp-MCP.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Burp-MCP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Burp's MCP Server extension can expose intercepted HTTP(S) traffic to MCP-capable LLM clients so they can reason over real requests/responses for vulnerability discovery and report drafting. Keep Burp as the source of truth: use passive analysis or deliberate one-variable replays rather than blind scanning.[[8]](#references)

## Concept

Burp's MCP Server extension can expose intercepted HTTP(S) traffic to MCP-capable LLM clients so they can reason over real requests/responses for vulnerability discovery and report drafting. Keep Burp as the source of truth: use passive analysis or deliberate one-variable replays rather than blind scanning.[[8]](#references)

## Objective

Reproduce the documented solution for Burp MCP: LLM-assisted traffic review and recover the flag.

## Prerequisites

- Install: brew install caddy

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3) Configure an MCP client (Codex example)
- 3) Configure an MCP client (Codex example) (command 2)
- 4) Fix strict Origin/header validation with Caddy (if needed)
- 4) Fix strict Origin/header validation with Caddy (if needed) (command 2)

## Tools

burpsuite, curl, git

## Phases

### analysis: 3) Configure an MCP client (Codex example)

Point the client to the proxy JAR and Burp's direct SSE endpoint. The packaged proxy is a stdio-to-SSE bridge; it does not replace the Burp listener.[[7]](#references) The equivalent Codex command is:[[7]](#references)[[8]](#references) Then run Codex and list MCP tools:

```bash
codex mcp add burp -- /path/to/java -jar /path/to/mcp-proxy-all.jar \
  --sse-url http://127.0.0.1:9876
```

**Expected:** # ~/.codex/config.toml
[mcp_servers.burp]
command = "java"
args = ["-jar", "/absolute/path/to/mcp-proxy-all.jar", "--sse-url", "http://127.0.0.1:9876"]

### analysis: 3) Configure an MCP client (Codex example) (command 2)

Point the client to the proxy JAR and Burp's direct SSE endpoint. The packaged proxy is a stdio-to-SSE bridge; it does not replace the Burp listener.[[7]](#references) The equivalent Codex command is:[[7]](#references)[[8]](#references) Then run Codex and list MCP tools:

```bash
codex
# inside Codex: /mcp
```

**Expected:** # ~/.codex/config.toml
[mcp_servers.burp]
command = "java"
args = ["-jar", "/absolute/path/to/mcp-proxy-all.jar", "--sse-url", "http://127.0.0.1:9876"]

### analysis: 4) Fix strict Origin/header validation with Caddy (if needed)

If the MCP handshake fails due to strict Origin checks or extra headers, use a local reverse proxy to normalize headers (this matches the workaround for the Burp MCP strict validation issue).[[1]](#references)[[3]](#references) Start the proxy and the client, and change the configured --sse-url to http://127.0.0.1:19876 only while using this Caddy listener:[[1]](#references)[[3]](#references)

```bash
brew install caddy
mkdir -p ~/burp-mcp
cat >~/burp-mcp/Caddyfile <<'EOF'
:19876

reverse_proxy 127.0.0.1:9876 {
  # lock Host/Origin to the Burp listener
  header_up Host "127.0.0.1:9876"
  header_up Origin "http://127.0.0.1:9876"

  # strip client headers that trigger Burp's 403 during SSE init
  header_up -User-Agent
  header_up -Accept
  header_up -Accept-Encoding
  header_up -Connection
}
EOF
```

**Fallback:** If the MCP handshake fails due to strict Origin checks or extra headers, use a local reverse proxy to normalize headers (this matches the workaround for the Burp MCP strict validation issue).

### analysis: 4) Fix strict Origin/header validation with Caddy (if needed) (command 2)

If the MCP handshake fails due to strict Origin checks or extra headers, use a local reverse proxy to normalize headers (this matches the workaround for the Burp MCP strict validation issue).[[1]](#references)[[3]](#references) Start the proxy and the client, and change the configured --sse-url to http://127.0.0.1:19876 only while using this Caddy listener:[[1]](#references)[[3]](#references)

```bash
caddy run --config ~/burp-mcp/Caddyfile &
codex
```

**Fallback:** If the MCP handshake fails due to strict Origin checks or extra headers, use a local reverse proxy to normalize headers (this matches the workaround for the Burp MCP strict validation issue).

### analysis: 5) Pair browser state with proxy evidence (Playwright MCP)

Register Playwright MCP so its browser uses Burp's proxy. This lets the agent correlate rendered DOM/accessibility state with the exact HTTP history that produced it.[[6]](#references)[[8]](#references) Adapt the listener address, restart Codex, and use /mcp to verify both integrations. The example disables browser certificate errors so HTTPS interception is not blocked by Burp's locally generated certificate.[[6]](#references)[[8]](#references)

```bash
codex mcp add playwright -- npx -y @playwright/mcp@latest \
  --proxy-server=http://127.0.0.1:8080 \
  --ignore-https-errors
```

### analysis: Proxy-aware browser automation (OpenBurp)

The Burp MCP connection and the intercepted browser path are separate data flows. The MCP service exposes Burp tools on 127.0.0.1:9876, whereas a dedicated Chromium instance sends its HTTP(S) traffic through Burp's proxy on 127.0.0.1:8080. Requests generated directly by an MCP tool may therefore be absent from Proxy > HTTP history; use the proxied browser whenever the request/response must be observable, editable, or retained as evidence.[[2]](#references)[[9]](#references) A client with SSE sup

```bash
# Claude Code: direct SSE plus a proxied browser
claude mcp add -s project -t sse burpsuite http://127.0.0.1:9876/
claude mcp add -s project -t stdio chrome-devtools -- chrome-devtools-mcp \
  --executablePath "$BURP_CHROMIUM" --proxy-server=http://127.0.0.1:8080 \
  --accept-insecure-certs --isolated

# Codex: SSE-to-stdio bridge plus a proxied browser
codex mcp add burp -- /path/to/java -jar /path/to/mcp-proxy-all.jar \
  --sse-url http://127.0.0.1:9876
codex mcp add burp-browser -- npx -y @playwright/mcp@latest \
  --executable-path "$BURP_CHROMIUM" --proxy-server=http://127.0.0.1:8080 \
  --ignore-https-errors --isolated
```

**Expected:** returns Content-Type: text/event-stream.

### analysis: Proxy-aware browser automation (OpenBurp) (command 2)

The Burp MCP connection and the intercepted browser path are separate data flows. The MCP service exposes Burp tools on 127.0.0.1:9876, whereas a dedicated Chromium instance sends its HTTP(S) traffic through Burp's proxy on 127.0.0.1:8080. Requests generated directly by an MCP tool may therefore be absent from Proxy > HTTP history; use the proxied browser whenever the request/response must be observable, editable, or retained as evidence.[[2]](#references)[[9]](#references) A client with SSE sup

```bash
curl -i --max-time 3 http://127.0.0.1:9876/
```

**Expected:** returns Content-Type: text/event-stream.

### analysis: Gemini CLI

The burp-mcp-agents repo provides launcher helpers:[[4]](#references)

```bash
source /path/to/burp-mcp-agents/gemini-cli/burpgemini.sh
burpgemini
```

### analysis: Ollama (local)

Use the provided launcher helper and select a local model: Example local models and approximate VRAM needs: deepseek-r1:14b (~16GB VRAM) gpt-oss:20b (~20GB VRAM) llama3.1:70b (48GB+ VRAM)

```bash
source /path/to/burp-mcp-agents/ollama/burpollama.sh
burpollama deepseek-r1:14b
```

### analysis: Evidence-driven replay and validation

Do not let the agent treat a plausible explanation or an intermediate response as proof. Use Burp requests/responses and independently observed browser state to make every test falsifiable.[[8]](#references) 1. Save a baseline request/response pair and identify the exact attacker-controlled component. 2. For authorization comparisons, capture the same workflow independently under both accounts before mutating identifiers, cookies, or tokens. 3. Before replaying a mutation, record the hypothesis,

Documented artifact:
status: open
hypothesis: "cross-account object access ignores ownership"
evidence: ["requests/user-a.txt", "requests/user-b.txt"]
next_test: "change only the object ID in user A's request"
expected_signal: "user B's object is returned"
falsifier: "server rejects it or returns only user A's object"

### analysis: Optional attribution tagging

To tag Burp/LLM traffic in logs, add a header rewrite (proxy or Burp Match/Replace):[[1]](#references)

**Expected:** Match:   ^User-Agent: (.*)$
Replace: User-Agent: $1 BugBounty-Username

### analysis: Burp AI Agent (AI-assisted triage + MCP tools)

Burp AI Agent is a Burp extension that couples local/cloud LLMs with passive/active analysis (62 vulnerability classes) and exposes 53+ MCP tools so external MCP clients can orchestrate Burp.[[5]](#references) Highlights: Context-menu triage: capture traffic via Proxy, open Proxy > HTTP History, right-click a request → Extensions > Burp AI Agent > Analyze this request to spawn an AI chat bound to that request/response. Backends (selectable per profile): Local HTTP: Ollama, LM Studio. Remote HTTP

```bash
git clone https://github.com/six2dez/burp-ai-agent.git
cd burp-ai-agent
JAVA_HOME=/path/to/jdk-21 ./gradlew clean shadowJar
# load build/libs/Burp-AI-Agent-.jar via Burp Extensions > Add (Java)
```

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-Burp-MCP.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Burp-MCP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
