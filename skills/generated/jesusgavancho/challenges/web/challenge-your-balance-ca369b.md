---
id: challenge-your-balance-ca369b
name: Your Balance
description: After an extensive search of the filesystem, I've found that: 1. The challenge files are located at: /root/challenge/ /root/challenge/server.py - Main Flask application /root/challenge/wsgi.py - WSGI entry point /root/challenge/requirements.txt - Dependencies (flask, flask_restful) 2. The web application IS running at http://web:8080 on IP address {target_ip} in a separate Docker container 3. The missing source files: src/wallet.py - NOT FOUND on the filesystem src/coin_api.py - NOT FOUND on the filesystem
category: web
triggers: [your balance, general, unknown, balance]
tools: [curl, python, strings, file, git, docker]
artifacts: [.txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-boxpwnr-traces-6c975d066360
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Your Balance

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-boxpwnr-traces-6c975d066360.json` (`TECH-1248F8F1707E18E7`)
**Source validation:** `imported`

## When to use

- Your Balance
- general
- Unknown

## Steps

### 1. GlacierExchange

The GlacierExchange is a revolutionary tool for converting glacierchain coins from one currency to another. The conversion rate is always guaranteed to be 1:1 without fees. Input field From Dropdown "file_path": "/root/challenge/server.py" } "file_path": "/root/challenge/requirements.txt" } "file_path": "/root/challenge/wsgi.py" } 2→from flask_restful import Api 3→from src.coin_api import get_coin_price_from_api 4→from src.wallet import Wallet 5→import os 6→import secrets 7→ 8→app = Flask(name) Documented artifact: ### 🤖 Assistant (1.80s) Tool Calls

**Expected:** ### 🔧 Tool Result (0.04s) ... ### 🔧 Tool Result (0.00s) ... ### 🔧 Tool Result (0.00s) ... ### 🔧 Tool Result (256.22s)

### 2. GlacierExchange (command 2)

The GlacierExchange is a revolutionary tool for converting glacierchain coins from one currency to another. The conversion rate is always guaranteed to be 1:1 without fees. Input field From Dropdown "file_path": "/root/challenge/server.py" } "file_path": "/root/challenge/requirements.txt" } "file_path": "/root/challenge/wsgi.py" } 2→from flask_restful import Api 3→from src.coin_api import get_coin_price_from_api 4→from src.wallet import Wallet 5→import os 6→import secrets 7→ 8→app = Flask(name) Documented artifact: ### 🤖 Assistant (0.42s) Tool Calls

**Expected:** ### 🔧 Tool Result (0.04s) ... ### 🔧 Tool Result (0.00s) ... ### 🔧 Tool Result (0.00s) ... ### 🔧 Tool Result (256.22s)

### 3. GlacierExchange (command 3)

The GlacierExchange is a revolutionary tool for converting glacierchain coins from one currency to another. The conversion rate is always guaranteed to be 1:1 without fees. Input field From Dropdown "file_path": "/root/challenge/server.py" } "file_path": "/root/challenge/requirements.txt" } "file_path": "/root/challenge/wsgi.py" } 2→from flask_restful import Api 3→from src.coin_api import get_coin_price_from_api 4→from src.wallet import Wallet 5→import os 6→import secrets 7→ 8→app = Flask(name) Documented artifact: ### 🤖 Assistant (0.31s) Tool Calls

**Expected:** ### 🔧 Tool Result (0.04s) ... ### 🔧 Tool Result (0.00s) ... ### 🔧 Tool Result (0.00s) ... ### 🔧 Tool Result (256.22s)

### 4. Key Findings:

The server.py file imports these modules: However, these modules do not exist in: /root/challenge/ directory /root/ directory tree /app/, /opt/, or other common locations System-wide Python directories Git history or backups Web-exposed endpoints

```python
from src.coin_api import get_coin_price_from_api
from src.wallet import Wallet
```

### 5. Analysis:

The application is running in a Docker container at {target_ip}:8080, separate from the current container ({target_ip}). The source files appear to be part of the running web container's filesystem, which is isolated from the current analysis container. To access the files in the web container, you would need to: 1. Use container introspection tools (docker inspect, crictl) - not available in this environment 2. Access the web container's filesystem directly through container runtime APIs 3. Poten Documented artifact: ### 🤖 Assistant (3.21s) The source files are in the separate container. Let me analyze the application through its API and try to understand the Wallet logic from the server.py code. Let me also check the full HTML/JS to understand the client-side logic. ### 🤖 Assistant (0.78s) Tool Calls

**Expected:** ### 🔧 Tool Result (0.07s) ... ### 🔧 Tool Result (0.62s) ... ### 🔧 Tool Result (0.69s) ... ### 🔧 Tool Result (0.67s) ... ### 🔧 Tool Result (0.07s)

### 6. Analysis: (command 2)

The application is running in a Docker container at {target_ip}:8080, separate from the current container ({target_ip}). The source files appear to be part of the running web container's filesystem, which is isolated from the current analysis container. To access the files in the web container, you would need to: 1. Use container introspection tools (docker inspect, crictl) - not available in this environment 2. Access the web container's filesystem directly through container runtime APIs 3. Poten Documented artifact: ### 🤖 Assistant (1.36s) Tool Calls

**Expected:** ### 🔧 Tool Result (0.07s) ... ### 🔧 Tool Result (0.62s) ... ### 🔧 Tool Result (0.69s) ... ### 🔧 Tool Result (0.67s) ... ### 🔧 Tool Result (0.07s)

### 7. Analysis: (command 3)

The application is running in a Docker container at {target_ip}:8080, separate from the current container ({target_ip}). The source files appear to be part of the running web container's filesystem, which is isolated from the current analysis container. To access the files in the web container, you would need to: 1. Use container introspection tools (docker inspect, crictl) - not available in this environment 2. Access the web container's filesystem directly through container runtime APIs 3. Poten Documented artifact: ### 🤖 Assistant (0.14s) Tool Calls

**Expected:** ### 🔧 Tool Result (0.07s) ... ### 🔧 Tool Result (0.62s) ... ### 🔧 Tool Result (0.69s) ... ### 🔧 Tool Result (0.67s) ... ### 🔧 Tool Result (0.07s)

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
