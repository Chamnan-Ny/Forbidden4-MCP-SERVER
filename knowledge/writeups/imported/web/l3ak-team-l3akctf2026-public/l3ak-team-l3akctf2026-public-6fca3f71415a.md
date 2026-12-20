# Squid writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E9BDEC50C92CB626`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: web/squid/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/web/squid/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `ssrf`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

The first thing to look at is /api/register. Our body gets parsed once with json then again with ujson: So the value that is checked at the beggining is not necessarily the value that ends up in the session. The installed ujson version is 5.0.0 and all it takes is a dangling surrogate to make the 2 parsers disagree: json keeps the broken character, meaning the value is not admin and the check passes fine. But ujson drops that part and gives us admin. So /api/me should now returns the admin role.

## Concept

The first thing to look at is /api/register. Our body gets parsed once with json then again with ujson: So the value that is checked at the beggining is not necessarily the value that ends up in the session. The installed ujson version is 5.0.0 and all it takes is a dangling surrogate to make the 2 parsers disagree: json keeps the broken character, meaning the value is not admin and the check passes fine. But ujson drops that part and gives us admin. So /api/me should now returns the admin role.

## Objective

Reproduce the documented solution for Squid writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- admin
- ssrf
- ssrf (command 2)
- ssrf (command 3)

## Tools

python, strings, file

## Phases

### analysis: admin

The first thing to look at is /api/register. Our body gets parsed once with json then again with ujson: So the value that is checked at the beggining is not necessarily the value that ends up in the session. The installed ujson version is 5.0.0 and all it takes is a dangling surrogate to make the 2 parsers disagree: json keeps the broken character, meaning the value is not admin and the check passes fine. But ujson drops that part and gives us admin. So /api/me should now returns the admin role.

```python
payload = json.loads(raw)
if payload.get("role", "user") == "admin":
    return jsonify({"error": "self-service accounts cannot request the admin role"}), 403

record = ujson.loads(raw)
role = record.get("role", "user")
session["role"] = role
```

**Expected:** {"username":"cea","password":"cea","role":"admin\ud887"}

### analysis: ssrf

With admin we can use the manifest importer. It has the same problem logic but this time with URL parsing: The URL we can use is as the following: For urllib.parse, the host will be manifests.buildfarm.internal which is allowed. But requests sees it differently and connects to 127.0.0.1:8000 instead. And this is the internal worker (which is running as root). Now take a look at what happens to build environment variables: The first clear choice is "Env to RCE", but there was not much to use (ig,

```python
mirror = urllib.parse.urlparse(url).hostname
if mirror not in TRUSTED_MIRRORS:
    return jsonify({"error": "mirror is not on the trusted list"}), 403

resp = requests.get(url, timeout=5, allow_redirects=False)
```

**Expected:** http://127.0.0.1:8000\@manifests.buildfarm.internal/x?spec=...

### analysis: ssrf (command 2)

With admin we can use the manifest importer. It has the same problem logic but this time with URL parsing: The URL we can use is as the following: For urllib.parse, the host will be manifests.buildfarm.internal which is allowed. But requests sees it differently and connects to 127.0.0.1:8000 instead. And this is the internal worker (which is running as root). Now take a look at what happens to build environment variables: The first clear choice is "Env to RCE", but there was not much to use (ig,

```python
resolved[key] = string.Template(val).safe_substitute(VAULT)
proc = spawn([sys.executable, "-I", RUNNER, "build", workdir, str(ttl)], child_env, workdir)
```

**Expected:** http://127.0.0.1:8000\@manifests.buildfarm.internal/x?spec=...

### analysis: ssrf (command 3)

With admin we can use the manifest importer. It has the same problem logic but this time with URL parsing: The URL we can use is as the following: For urllib.parse, the host will be manifests.buildfarm.internal which is allowed. But requests sees it differently and connects to 127.0.0.1:8000 instead. And this is the internal worker (which is running as root). Now take a look at what happens to build environment variables: The first clear choice is "Env to RCE", but there was not much to use (ig,

Documented artifact:
{
  "task": "build",
  "ttl": 90,
  "env": {
    "FLAG": "${FLAG}",
    ...
  }
}

**Expected:** http://127.0.0.1:8000\@manifests.buildfarm.internal/x?spec=...

### analysis: reading files

The app has this endpoint: There is no check after the join, and WORK is /work, so one .. gets us out: You can also access the /proc files from here. The PID of the runner generated by our manifest is the important piece of information, which can be read from /proc//cwd/build.log, as we have to check which logs contain the static buildfarm strings. At this point the straight solution looks like: The flag is in that file and the app can read it. BUT the response body is empty. It even returns 200

```python
path = os.path.join(WORK, target)
return send_file(path)
```

**Expected:** /download/%2e%2e/etc/passwd
...
/download/%2e%2e/proc//environ

### analysis: reading files (command 2)

The app has this endpoint: There is no check after the join, and WORK is /work, so one .. gets us out: You can also access the /proc files from here. The PID of the runner generated by our manifest is the important piece of information, which can be read from /proc//cwd/build.log, as we have to check which logs contain the static buildfarm strings. At this point the straight solution looks like: The flag is in that file and the app can read it. BUT the response body is empty. It even returns 200

```python
stat = os.stat(path)
size = stat.st_size

# some code later
file = open(path, "rb")
data = wrap_file(environ, file)

if size is not None:
    rv.content_length = size
```

**Expected:** /download/%2e%2e/etc/passwd
...
/download/%2e%2e/proc//environ

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `web/squid/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/web/squid/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
