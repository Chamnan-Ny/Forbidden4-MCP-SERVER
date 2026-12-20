# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-950EB510784C545E`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: securecoding/Hollow Courier/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/securecoding/Hollow%20Courier/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

The Hollow Courier 24th June 2026 Prepared By: Pyp Challenge Author(s): Pyp Difficulty: Easy

## Concept

The Hollow Courier 24th June 2026 Prepared By: Pyp Challenge Author(s): Pyp Difficulty: Easy

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- HTTP forwarding-header semantics
- Reverse-proxy trust boundaries
- Flask and Werkzeug middleware
- Caddy reverse-proxy configuration
- Basic Git and pull-request workflow

## Tools

curl, python, git

## Phases

### analysis: Application access

The Git and pull-request interface is served at /. The checkpoint application is served at: The Checkpoint Ledger records passages and accepts signed writs. Its public workflow functions normally.

**Expected:** http://[IP]:[PORT]/app

### analysis: Repository access

Clone the repository and create the required development branch: The relevant files are under checkpoint/:

```bash
git clone http://htb_developer:HTBDeveloperPassword@[IP]:[PORT]/git/core_application.git
cd core_application
git checkout -b developer
```

**Expected:** checkpoint/
|-- app/routes.py       # privileged route
|-- app/gate.py         # internal-origin decision
|-- app/__init__.py     # ProxyFix configuration
`-- conf/Caddyfile      # application perimeter

### analysis: Origin-based authority

app/gate.py accepts private network ranges and the watch relay's loopback alias as internal: app/routes.py uses this result to guard POST /app/gate/decree. The check is only as trustworthy as request.remote_addr, and request.remote_addr is not the socket peer here. It is reconstructed from forwarding headers.

```python
INTERNAL_NETWORKS = (
    ipaddress.ip_network("{target_ip}/8"),
    ipaddress.ip_network("{target_ip}/12"),
    ipaddress.ip_network("{target_ip}/16"),
    ipaddress.ip_network("{target_ip}/32"),
)

def is_internal_request() -> bool:
    try:
        origin = ipaddress.ip_address(request.remote_addr or "")
    except ValueError:
        return False
    return any(origin in network for network in INTERNAL_NETWORKS)
```

### recon: The origin is reconstructed, not observed

The app reconstructs the client address with ProxyFix: ProxyFix reads the X-Forwarded-For chain from the right and, with x_for=2, trusts two hops: it walks past the last address and takes the second from the right as the client. That is correct only if exactly two proxies it trusts actually wrote those entries. The decree desk sits behind a single application perimeter, so trusting two hops reaches one entry too far, into forwarding data the perimeter has not established.

```python
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=2, x_proto=1, x_host=1)
```

### analysis: The perimeter carries the forwarding chain inward

The application perimeter, checkpoint/conf/Caddyfile, is the boundary the request crosses: Caddy replaces X-Forwarded-For with the immediate peer by default, and only preserves an incoming chain when that peer is a trusted proxy. private_ranges is broad: it covers every RFC1918 network and loopback. So instead of overwriting the forwarding data with the real peer, this perimeter treats a private upstream as trusted and carries its forwarded address inward, where ProxyFix(x_for=2) selects it as t

Documented artifact:
:8000 {
    reverse_proxy 127.0.0.1:5000 {
        trusted_proxies private_ranges
        header_up X-Real-IP {remote_host}
        header_up X-Forwarded-Proto {scheme}
    }
}

### analysis: Reaching the inner desk from outside

Because the perimeter trusts a broad forwarding range rather than replacing the chain, an X-Forwarded-For value that a courier presents at the wall is carried inward instead of being discarded. A request that crosses the public perimeter with a forged forwarding entry therefore reaches the app as that entry followed by the perimeter's own hop: ProxyFix(x_for=2) walks one hop past the perimeter and selects {target_ip}, the origin check sees an address inside {target_ip}/8, and the desk treats the couri

```bash
curl -s -H 'X-Forwarded-For: {target_ip}' -d 'order=clear the Vaultrune road' http://[IP]:[PORT]/app/gate/decree
```

**Expected:** X-Forwarded-For: {target_ip}, 127.0.0.1
...
{"authority": "CROWN", "decree": 1, "order": "clear the Vaultrune road", "sealed": true}

### analysis: Submitting the Patch

The push creates a pull request for automated review. Follow its status at: The validation sends supplied forwarding chains across header names, casing, formats, and private ranges, and confirms none of them reaches the inner desk once the request has crossed the public perimeter. It also confirms that the legitimate internal path and the public ledger remain available.

```bash
git add checkpoint/conf/Caddyfile checkpoint/app/__init__.py
git commit -m "restore forwarded-origin provenance"
git push -u origin developer
```

**Expected:** http://[IP]:[PORT]/pulls

### flag_recovery: Getting the Flag

After the pull request reaches the required hard and soft scores: Incomplete fixes, such as blocking one address or one header spelling, leave the origin derivable from forwarding data and do not pass validation.

```bash
curl -s http://[IP]:[PORT]/flag | jq
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `securecoding/Hollow Courier/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/securecoding/Hollow%20Courier/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
