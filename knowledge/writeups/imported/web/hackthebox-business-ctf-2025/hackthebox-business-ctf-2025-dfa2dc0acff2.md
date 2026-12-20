# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0845BF01ECFF51F1`
> Repository: hackthebox/business-ctf-2025
> Original path: web/novacore/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/web/novacore/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `file_upload`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

NovaCore 10th November 2024 ​Prepared By: Lean ​Challenge Author(s): Lean & 0x3dee ​Difficulty: Insane ​Classification: Official

## Concept

NovaCore 10th November 2024 ​Prepared By: Lean ​Challenge Author(s): Lean & 0x3dee ​Difficulty: Insane ​Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Prerequisites

- Install: apt-get install -y python3 python3-pip supervisor gcc curl unzip exiftool && \; apt-get install -y ./google-chrome-stable_125.0.6422.141-1_amd64.deb

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understanding of Python and Flask.
- Vulnerability researching skills.
- Understanding of C and basic memory management.
- Understanding of Javascript and CSP directives.
- Understanding of the TAR format.
- Understanding of the ELF format.
- Basic understanding of Assembly.

## Tools

curl, netcat, python, gdb, strings, file, exiftool, foremost, docker

## Phases

### analysis: Application Overview

Visiting the challenge's page we are greeted by a landing page of "NovaCore", we see a navbar linking to more pages and a panel showcasing "live" trades made by their AI. Visiting the "User Dashboard" page prompts us with a login panel asking for an email a password, we don't have any credentials at the moment so we will keep looking around. The "Get an Account" page explains the process of obtaining an account on the platform. It appears that we would need to contact staff from the company in o

```bash
docker exec -it web_nova_core bash
root@c6f910b1e851:/#
```

**Expected:** we see a navbar linking to more pages and a panel showcasing "live" trades made by their AI.

### analysis: Application Overview (command 2)

Visiting the challenge's page we are greeted by a landing page of "NovaCore", we see a navbar linking to more pages and a panel showcasing "live" trades made by their AI. Visiting the "User Dashboard" page prompts us with a login panel asking for an email a password, we don't have any credentials at the moment so we will keep looking around. The "Get an Account" page explains the process of obtaining an account on the platform. It appears that we would need to contact staff from the company in o

```bash
root@c6f910b1e851:/# ps aux
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
root           1  0.0  0.0   4116   484 pts/0    Ss+  Dec06   0:00 /bin/bash /entrypoint.sh
root          21  0.0  0.0  28104  3028 pts/0    S+   Dec06   0:00 /usr/bin/python3 /usr/bin/supervisord -c /etc/sup
root          23  0.0  0.0 830880  1836 pts/0    Sl   Dec06   0:00 /cache/aetherCache 6379
root          24  0.0  0.3 628632 57764 pts/0    Sl   Dec06   0:19 python3 /app/run.py
root          25  0.0  0.2 850128 39756 pts/0    Sl   Dec06   0:01 /usr/local/bin/traefik --configFile=/etc/traefik/
root          53  0.0  0.0   4244  1744 pts/1    Ss   Dec06   0:00 bash
root        8953  0.2  0.0 33627960 15216 pts/0  Sl   05:59   0:00 /usr/local/bin/chromedriver-linux64/chromedriver
root        8959  0.6  0.0      0     0 pts/0    Z    05:59   0:00 [chrome] 
root        9061  0.0  0.0   5900  2548 pts/1    R+   05:59   0:00 ps aux
```

**Expected:** we see a navbar linking to more pages and a panel showcasing "live" trades made by their AI.

### analysis: Application Overview (command 3)

Visiting the challenge's page we are greeted by a landing page of "NovaCore", we see a navbar linking to more pages and a panel showcasing "live" trades made by their AI. Visiting the "User Dashboard" page prompts us with a login panel asking for an email a password, we don't have any credentials at the moment so we will keep looking around. The "Get an Account" page explains the process of obtaining an account on the platform. It appears that we would need to contact staff from the company in o

```bash
root@c6f910b1e851:/# cat /proc/24/environ
HOSTNAME=c6f910b1e851ADMIN_PASS=fc9e62695def29ccdb9eb3fed5b4c8c8PWD=/ADMIN_EMAIL=57db7d68d5335b52d5153a4e01adaa6b@novacore.htbHOME=/rootTERM=xtermSHLVL=1PYTHONDONTWRITEBYTECODE=1PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/binDEBIAN_FRONTEND=noninteractive_=/usr/bin/supervisordLC_CTYPE=C.UTF-8SUPERVISOR_ENABLED=1SUPERVISOR_PROCES
```

**Expected:** we see a navbar linking to more pages and a panel showcasing "live" trades made by their AI.

### exploitation: Source code audit

Let's start by the heart of challenges, the Dockerfile. Some self explanatory commands are executed initially. The ubuntu:20.04 base image is used, DEBIAN_FRONTEND and PYTHONDONTWRITEBYTECODE are set and then the flag file is copied to the root directory. Then some packages are installed using apt-get, after that Traefik is downloaded and installed followed by chromedriver and chrome. The working directory of the application is set up, source files are copied there and then the Python dependenci

Documented artifact:
# Use the official Ubuntu base image
FROM ubuntu:20.04

# Set non-interactive frontend for automated installs
ENV DEBIAN_FRONTEND=noninteractive

# Disable pycache
ENV PYTHONDONTWRITEBYTECODE=1

# Copy flag
COPY flag.txt /flag.txt

**Expected:** [supervisord]
user=root
nodaemon=true
logfile=/dev/null
logfile_maxbytes=0
pidfile=/run/supervisord.pid

[program:flask]
command=python3 /app/run.py
user=root
autorestart=true
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0

[program:traefik]
command=/usr/local/bin/traefik --configFile=/etc/traefik/traefik.yml
user=root
autostart=true
autorestart=true
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0

[program:cache]
command=/cache/aetherCache 6379
user=root
autostart=true
autorestart=true
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0

### exploitation: Source code audit (command 2)

Let's start by the heart of challenges, the Dockerfile. Some self explanatory commands are executed initially. The ubuntu:20.04 base image is used, DEBIAN_FRONTEND and PYTHONDONTWRITEBYTECODE are set and then the flag file is copied to the root directory. Then some packages are installed using apt-get, after that Traefik is downloaded and installed followed by chromedriver and chrome. The working directory of the application is set up, source files are copied there and then the Python dependenci

Documented artifact:
# Install Traefik, Python, Supervisor, and other dependencies
RUN apt-get update && \
    apt-get install -y python3 python3-pip supervisor gcc curl unzip exiftool && \
    curl -sSL https://github.com/traefik/traefik/releases/download/v2.10.4/traefik_v2.10.4_linux_amd64.tar.gz | tar -xz -C /usr/local/bin && \
    chmod +x /usr/local/bin/traefik && \
    curl -sSL https://storage.googleapis.com/chrome-for-testing-public/125.0.6422.141/linux64/chromedriver-linux64.zip -o chromedriver-linux64.zip && \
    unzip chromedriver-linux64.zip -d /usr/local/bin && \
    chmod +x /usr/local/bin/chromedriver-linux64/chromedriver && \
    curl https://dl.google.com/linux/chrome/deb/pool/main/g/google-chrome-stable/google-chrome-stable_125.0.6422.141-1_amd64.deb -o google-chrome-stable_125.0.6422.141-1_amd64.deb && \
    apt-get install -y ./google-chrome-stable_125.0.6422.141-1_amd64.deb

**Expected:** [supervisord]
user=root
nodaemon=true
logfile=/dev/null
logfile_maxbytes=0
pidfile=/run/supervisord.pid

[program:flask]
command=python3 /app/run.py
user=root
autorestart=true
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0

[program:traefik]
command=/usr/local/bin/traefik --configFile=/etc/traefik/traefik.yml
user=root
autostart=true
autorestart=true
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0

[program:cache]
command=/cache/aetherCache 6379
user=root
autostart=true
autorestart=true
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0

### exploitation: Source code audit (command 3)

Let's start by the heart of challenges, the Dockerfile. Some self explanatory commands are executed initially. The ubuntu:20.04 base image is used, DEBIAN_FRONTEND and PYTHONDONTWRITEBYTECODE are set and then the flag file is copied to the root directory. Then some packages are installed using apt-get, after that Traefik is downloaded and installed followed by chromedriver and chrome. The working directory of the application is set up, source files are copied there and then the Python dependenci

Documented artifact:
# Setup app
RUN mkdir -p /app

# Switch working environment
WORKDIR /app

# Add application
COPY challenge/src .

# Install dependencies
RUN pip install -r requirements.txt

**Expected:** [supervisord]
user=root
nodaemon=true
logfile=/dev/null
logfile_maxbytes=0
pidfile=/run/supervisord.pid

[program:flask]
command=python3 /app/run.py
user=root
autorestart=true
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0

[program:traefik]
command=/usr/local/bin/traefik --configFile=/etc/traefik/traefik.yml
user=root
autostart=true
autorestart=true
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0

[program:cache]
command=/cache/aetherCache 6379
user=root
autostart=true
autorestart=true
stderr_logfile=/dev/stderr
stderr_logfile_maxbytes=0
stdout_logfile=/dev/stdout
stdout_logfile_maxbytes=0

### exploitation: Bypassing Traefik reverse-proxy with CVE-2024-45410

Since we have no valid user, and there is no way to create one it is a good idea to assume that we need to find a way to bypass authentication, either on the api or on the web interface. Let's have a better look at thge authentication middleware for the api. First of all we can see that if the X-Real-IP header is present, the check for the Authorization header token is completely skipped. However after some research and debugging we can find out that the X-Real-IP is set by default on backends a

```py
def token_required(f):
	@wraps(f)
	def decorated_function(*args, **kwargs):
		client_ip = request.headers.get("X-Real-IP")

		if not client_ip:
			return f(*args, **kwargs)

		token = <REDACTED_SECRET>"Authorization")
		if not token:
			<REDACTED_SECRET> jsonify({"error": "API token is missing"}), 401

		db_session = Database()
		valid, user = db_session.validate_token(token)
		if not valid:
			return jsonify({"error": "Invalid API token"}), 401

		g.user = user
		return f(*args, **kwargs)
	return decorated_function
```

**Expected:** We see that version 2.

### exploitation: Bypassing Traefik reverse-proxy with CVE-2024-45410 (command 2)

Since we have no valid user, and there is no way to create one it is a good idea to assume that we need to find a way to bypass authentication, either on the api or on the web interface. Let's have a better look at thge authentication middleware for the api. First of all we can see that if the X-Real-IP header is present, the check for the Authorization header token is completely skipped. However after some research and debugging we can find out that the X-Real-IP is set by default on backends a

```py
@api.route("/copy_signal_trade", methods=["POST"])
@token_required
def copy_signal_trade():
	if not request.json:
		return jsonify({"error": "No JSON data provided"}), 400

	cache_session = AetherCacheClient()

	user_id = g.user.id if g.get("user") else "sys_admin"

	data = request.json
	signal_id = data.get("signal_id")

	if not signal_id:
		return jsonify({"error": "Signal ID is required"}), 400

	signal_data = cache_session.get(f"signal:{signal_id}")
	if not signal_data:
		return jsonify({"error": "Signal not found"}), 404

	trade_id = str(uuid.uuid4())
	trade_data = signal_data
	cache_session.set(f"user:{user_id}:trade:{trade_id}", trade_data)

	return jsonify({"message": "Trade copied successfully", "trade_id": trade_id})
```

**Expected:** We see that version 2.

### exploitation: Bypassing Traefik reverse-proxy with CVE-2024-45410 (command 3)

Since we have no valid user, and there is no way to create one it is a good idea to assume that we need to find a way to bypass authentication, either on the api or on the web interface. Let's have a better look at thge authentication middleware for the api. First of all we can see that if the X-Real-IP header is present, the check for the Authorization header token is completely skipped. However after some research and debugging we can find out that the X-Real-IP is set by default on backends a

Documented artifact:
# Copy flag
COPY flag.txt /flag.txt

# Install Traefik, Python, Supervisor, and other dependencies
RUN apt-get update && \
    apt-get install -y python3 python3-pip supervisor gcc curl unzip exiftool && \
    curl -sSL https://github.com/traefik/traefik/releases/download/v2.10.4/traefik_v2.10.4_linux_amd64.tar.gz | tar -xz -C /usr/local/bin && \
    chmod +x /usr/local/bin/traefik && \
    curl -sSL https://storage.googleapis.com/chrome-for-testing-public/125.0.6422.141/linux64/chromedriver-linux64.zip -o chromedriver-linux64.zip && \
    unzip chromedriver-linux64.zip -d /usr/local/bin && \
    chmod +x /usr/local/bin/chromedriver-linux64/chromedriver && \
    curl https://dl.google.com/linux/chrome/deb/pool/main/g/google-chrome-stable/google-chrome-stable_125.0.6422.141-1_amd64.deb -o google-chrome-stable_125.0.6422.141-1_amd64.deb && \
    apt-get install -y ./google-chrome-stable_125.0.6422.141-1_amd64.deb

**Expected:** We see that version 2.

### analysis: Taking a deeper look at the cache

Let's have a look at the cache api and how it's used to handle trades, the wrapper for the cache service is located at src/application/util/cache.py. Initializes the AetherCacheClient instance by setting up the connection parameters and establishing a socket connection to the cache server. Establishes a connection to the cache server using the socket initialized in the init method. Validates that the input text contains only printable ASCII characters (space to tilde). Sends a command to the cac

```py
class AetherCacheClient:
	def __init__(self):
    self.host = "127.0.0.1"
    self.port = 6379
    self.timeout = 5.0
    self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    self.sock.settimeout(self.timeout)
    self.connect()
```

**Expected:** def migrate(self):
    signals = [
        {"symbol": "AAPL", "action": "buy", "price": "150.236"},
        {"symbol": "GOOGL", "action": "sell", "price": "2800.12"},
        {"symbol": "TSLA", "action": "buy", "price": "761.01"},
        {"symbol": "AMZN", "action": "sell", "price": "3321.10"},
        {"symbol": "NFLX", "action": "buy", "price": "550.67"}
    ]

    for signal in signals:
        signal_id = str(uuid.uuid4())
        signal_data = format_signal_data(signal["symbol"], signal["action"], signal["price"])
        self.set(f"signal:{signal_id}", signal_data)

### analysis: Taking a deeper look at the cache (command 2)

Let's have a look at the cache api and how it's used to handle trades, the wrapper for the cache service is located at src/application/util/cache.py. Initializes the AetherCacheClient instance by setting up the connection parameters and establishing a socket connection to the cache server. Establishes a connection to the cache server using the socket initialized in the init method. Validates that the input text contains only printable ASCII characters (space to tilde). Sends a command to the cac

```py
def connect(self):
    try:
        self.sock.connect((self.host, self.port))
    except socket.timeout:
        return None
    except Exception as e:
        self.sock.close()
```

**Expected:** def migrate(self):
    signals = [
        {"symbol": "AAPL", "action": "buy", "price": "150.236"},
        {"symbol": "GOOGL", "action": "sell", "price": "2800.12"},
        {"symbol": "TSLA", "action": "buy", "price": "761.01"},
        {"symbol": "AMZN", "action": "sell", "price": "3321.10"},
        {"symbol": "NFLX", "action": "buy", "price": "550.67"}
    ]

    for signal in signals:
        signal_id = str(uuid.uuid4())
        signal_data = format_signal_data(signal["symbol"], signal["action"], signal["price"])
        self.set(f"signal:{signal_id}", signal_data)

### analysis: Taking a deeper look at the cache (command 3)

Let's have a look at the cache api and how it's used to handle trades, the wrapper for the cache service is located at src/application/util/cache.py. Initializes the AetherCacheClient instance by setting up the connection parameters and establishing a socket connection to the cache server. Establishes a connection to the cache server using the socket initialized in the init method. Validates that the input text contains only printable ASCII characters (space to tilde). Sends a command to the cac

```py
def validate_input(self, text):
    if re.match(r"^[\x20-\x7E]+$", text):
        return True
    else:
        return False
```

**Expected:** def migrate(self):
    signals = [
        {"symbol": "AAPL", "action": "buy", "price": "150.236"},
        {"symbol": "GOOGL", "action": "sell", "price": "2800.12"},
        {"symbol": "TSLA", "action": "buy", "price": "761.01"},
        {"symbol": "AMZN", "action": "sell", "price": "3321.10"},
        {"symbol": "NFLX", "action": "buy", "price": "550.67"}
    ]

    for signal in signals:
        signal_id = str(uuid.uuid4())
        signal_data = format_signal_data(signal["symbol"], signal["action"], signal["price"])
        self.set(f"signal:{signal_id}", signal_data)

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `web/novacore/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/web/novacore/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
