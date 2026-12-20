# Comics MCP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1AA8420A536798A3`
> Repository: Dvd848/CTFs
> Original path: 2025_BSidesTLV/Comics_MCP.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_BSidesTLV/Comics_MCP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** 2025 BSidesTLV
**Difficulty:** 

## Description

Welcome to Comics MCP, the Model Context Protocol gateway wired into our utterly classified comics-character database. Query heroes, villains, antiheroes, sidekicks, and anyone else brave enough to survive questionable spandex choices. Our MCP server hums with top-secret power, fueled by applications we are not legally allowed to discuss. Ask for character info... but know, sometimes the universe is looking back at you 👀

## Concept

Welcome to Comics MCP, the Model Context Protocol gateway wired into our utterly classified comics-character database. Query heroes, villains, antiheroes, sidekicks, and anyone else brave enough to survive questionable spandex choices. Our MCP server hums with top-secret power, fueled by applications we are not legally allowed to discuss. Ask for character info... but know, sometimes the universe is looking back at you 👀

## Objective

Reproduce the documented solution for Comics MCP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, file

## Phases

### exploitation: Solution

We get the address of an MCP server and can try to talk to it: We have contact. Let's query its capabilities: No prompts or resources here, but we seem to have a tool called get_character. Let's start playing with it: That didn't seem to work, but what if we provide a universe and name which make more sense in the context of the CTF theme? So it looks like we can query the "Marvel" universe for characters. The first thing we did was get a list of all known Marvel characters and query each of the

```bash
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl \
  -X POST https://bstlv25-comics-mcp-server.chals.io/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Session-Id: 8bf08d6b825547c99843cdeb9d29c706" \
  -d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "prompts/list",
    "params": {}
  }'
event: message
data: {"jsonrpc":"2.0","id":2,"result":{"prompts":[]}}

┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl \
  -X POST https://bstlv25-comics-mcp-server.chals.io/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Session-Id: 8bf08d6b825547c99843cdeb9d29c706" \
  -d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "resources/list",
    "params": {}
  }'
event: message
data: {"jsonrpc":"2.0","id":2,"result":{"resources":[]}}

┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl \
  -X POST https://bstlv25-comics-mcp-server.chals.io/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Session-Id: 8bf08d6b825547c99843cdeb9d29c706" \
  -d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list",
    "params": {}
  }'
event: message
data: {"jsonrpc":"2.0","id":2,"result":{"tools":[{"name":"get_character","description":"Get character information from the comics universe","inputSchema":{"properties":{"universe":{"type":"string"},"name":{"type":"string"}},"required":["universe","name"],"type":"object"},"outputSchema":{"additionalProperties":true,"type":"object"},"_meta":{"_fastmcp":{"tags":[]}}}]}}
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl -H "Accept: application/json" https://bstlv25-comics-mcp-server.chals.io/mcp
{"jsonrpc":"2.0","id":"server-error","error":{"code":-32600,"message":"Not Acceptable: Client must accept text/event-stream"}}                                                     
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl -H "Accept: application/json, text/event-stream" https://bstlv25-comics-mcp-server.chals.io/mcp
{"jsonrpc":"2.0","id":"server-error","error":{"code":-32600,"message":"Bad Request: Missing session ID"}}                                                                          
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl -i -H "Accept: application/json, text/event-stream" https://bstlv25-comics-mcp-server.chals.io/mcp
HTTP/1.1 400 Bad Request
date: Tue, 09 Dec 2025 11:59:24 GMT
server: uvicorn
content-type: application/json
mcp-session-id: 8bf08d6b825547c99843cdeb9d29c706
content-length: 105

{"jsonrpc"
...
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl https://bstlv25-marvel.chals.io/spiderman
{"message":"Authorization header missing"}

### exploitation: Solution (command 2)

We get the address of an MCP server and can try to talk to it: We have contact. Let's query its capabilities: No prompts or resources here, but we seem to have a tool called get_character. Let's start playing with it: That didn't seem to work, but what if we provide a universe and name which make more sense in the context of the CTF theme? So it looks like we can query the "Marvel" universe for characters. The first thing we did was get a list of all known Marvel characters and query each of the

```bash
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl \
  -X POST https://bstlv25-comics-mcp-server.chals.io/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Session-Id: 8bf08d6b825547c99843cdeb9d29c706" \
  -d '{
  "jsonrpc":"2.0",
  "id": 7,
  "method":"tools/call",
  "params": {
    "name":"get_character",
    "arguments": {
      "universe": "test",
      "name": "test"
    }
  }
}'
event: message
data: {"jsonrpc":"2.0","id":7,"result":{"content":[{"type":"text","text":"{\"error\":\"Error fetching data from remote inventory. Message: $('Connection aborted.', BadStatusLine(\\\"Couldn't find underlying service\\\\n\\\"))\",\"status\":500}"}],"structuredContent":{"error":"Error fetching data from remote inventory. Message: $('Connection aborted.', BadStatusLine(\"Couldn't find underlying service\\n\"))","status":500},"isError":false}}
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl -H "Accept: application/json" https://bstlv25-comics-mcp-server.chals.io/mcp
{"jsonrpc":"2.0","id":"server-error","error":{"code":-32600,"message":"Not Acceptable: Client must accept text/event-stream"}}                                                     
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl -H "Accept: application/json, text/event-stream" https://bstlv25-comics-mcp-server.chals.io/mcp
{"jsonrpc":"2.0","id":"server-error","error":{"code":-32600,"message":"Bad Request: Missing session ID"}}                                                                          
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl -i -H "Accept: application/json, text/event-stream" https://bstlv25-comics-mcp-server.chals.io/mcp
HTTP/1.1 400 Bad Request
date: Tue, 09 Dec 2025 11:59:24 GMT
server: uvicorn
content-type: application/json
mcp-session-id: 8bf08d6b825547c99843cdeb9d29c706
content-length: 105

{"jsonrpc"
...
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl https://bstlv25-marvel.chals.io/spiderman
{"message":"Authorization header missing"}

### exploitation: Solution (command 3)

We get the address of an MCP server and can try to talk to it: We have contact. Let's query its capabilities: No prompts or resources here, but we seem to have a tool called get_character. Let's start playing with it: That didn't seem to work, but what if we provide a universe and name which make more sense in the context of the CTF theme? So it looks like we can query the "Marvel" universe for characters. The first thing we did was get a list of all known Marvel characters and query each of the

```bash
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl \
  -X POST https://bstlv25-comics-mcp-server.chals.io/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Session-Id: 8bf08d6b825547c99843cdeb9d29c706" \
  -d '{
  "jsonrpc":"2.0",
  "id": 7,
  "method":"tools/call",
  "params": {
    "name":"get_character",
    "arguments": {
      "universe": "marvel",
      "name": "spiderman"
    }
  }
}'
event: message
data: {"jsonrpc":"2.0","id":7,"result":{"content":[{"type":"text","text":"{\"fullName\":\"Peter Parker\",\"movieOrBook\":\"Spider-Man: Homecoming\",\"type\":\"movie\",\"parent\":[\"Richard Parker\",\"Mary Parker\"],\"animalType\":\"Human\",\"powers\":[\"Wall-crawling\",\"Super strength\",\"Spider-sense\"],\"firstAppearance\":\"1962-08-01\",\"occupation\":\"Superhero, Photographer\",\"gender\":\"Male\",\"species\":\"Human mutate\"}"}],"structuredContent":{"fullName":"Peter Parker","movieOrBook":"Spider-Man: Homecoming","type":"movie","parent":["Richard Parker","Mary Parker"],"animalType":"Human","powers":["Wall-crawling","Super strength","Spider-sense"],"firstAppearance":"1962-08-01","occupation":"Superhero, Photographer","gender":"Male","species":"Human mutate"},"isError":false}}
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl -H "Accept: application/json" https://bstlv25-comics-mcp-server.chals.io/mcp
{"jsonrpc":"2.0","id":"server-error","error":{"code":-32600,"message":"Not Acceptable: Client must accept text/event-stream"}}                                                     
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl -H "Accept: application/json, text/event-stream" https://bstlv25-comics-mcp-server.chals.io/mcp
{"jsonrpc":"2.0","id":"server-error","error":{"code":-32600,"message":"Bad Request: Missing session ID"}}                                                                          
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl -i -H "Accept: application/json, text/event-stream" https://bstlv25-comics-mcp-server.chals.io/mcp
HTTP/1.1 400 Bad Request
date: Tue, 09 Dec 2025 11:59:24 GMT
server: uvicorn
content-type: application/json
mcp-session-id: 8bf08d6b825547c99843cdeb9d29c706
content-length: 105

{"jsonrpc"
...
┌──(user@kali3)-[/media/sf_CTFs/bsides/Comics_MCP]
└─$ curl https://bstlv25-marvel.chals.io/spiderman
{"message":"Authorization header missing"}

## Source

- Repository: `Dvd848/CTFs`
- Path: `2025_BSidesTLV/Comics_MCP.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_BSidesTLV/Comics_MCP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
