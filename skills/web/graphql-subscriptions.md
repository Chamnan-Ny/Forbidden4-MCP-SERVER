---
id: gap-web-graphql-subscriptions
name: GraphQL subscriptions and SSE
description: Test WebSocket subscriptions and server-sent events for auth bypass.
category: web
triggers: [graphql subscriptions, sse, websocket, subscription]
tools: [python3, websockets, curl]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 79
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-intertwined-df408f]
references: [skill:web-category-overview, skill:challenge-intertwined-df408f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# GraphQL subscriptions / SSE

## Steps

### 1. Connect to the subscription transport

```python
import asyncio
import json
import websockets

url = "{target}"
if url.startswith("http://"):
    url = "ws://" + url[7:]
elif url.startswith("https://"):
    url = "wss://" + url[8:]

async def main():
    async with websockets.connect(url, subprotocols=["graphql-ws"]) as socket:
        await socket.send(json.dumps({"type": "connection_init", "payload": {}}))
        print(await socket.recv())
        await socket.send(json.dumps({"id": "1", "type": "start", "payload": {"query": "subscription { __typename }"}}))
        print(await asyncio.wait_for(socket.recv(), timeout=8))

asyncio.run(main())
```

### 2. Check SSE

```bash
curl -sS -N --max-time 5 -H 'Accept: text/event-stream' "{target}" 2>/dev/null | head -20
```

## Expected

A subscription/SSE stream leaking admin events or the flag.
