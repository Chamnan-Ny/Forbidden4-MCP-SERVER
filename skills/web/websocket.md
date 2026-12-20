---
id: gap-web-websocket
name: WebSocket probing
description: Connect to a WebSocket endpoint, send JSON frames, and inspect responses.
category: web
triggers: [websocket, ws, socket, frames]
tools: [python3, websockets]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-login-bypass-37376e]
references: [skill:web-category-overview, skill:challenge-login-bypass-37376e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# WebSocket

## Steps

### 1. Connect and send frames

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
    async with websockets.connect(url) as socket:
        for payload in ({"type": "ping"}, {"action": "get_flag"}, {"role": "admin"}):
            await socket.send(json.dumps(payload))
            print(payload, await asyncio.wait_for(socket.recv(), timeout=8))

asyncio.run(main())
```

## Expected

Server frames containing auth data, admin responses, or the flag.
