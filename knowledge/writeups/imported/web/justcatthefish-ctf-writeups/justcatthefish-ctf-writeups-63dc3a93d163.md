# easylfi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB6FDA5252D5D2D7`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-11-12-SECCONQuals/easylfi/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/easylfi/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `lfi`
**Platform:** 2022 11 12 SECCONQuals
**Difficulty:** 

## Description

To debug, test and finally solve the challenge I have used docker, burp and curl documentation. Without testing the challenge locally, I wouldn't have been able to solve it.

## Concept

To debug, test and finally solve the challenge I have used docker, burp and curl documentation. Without testing the challenge locally, I wouldn't have been able to solve it.

## Objective

Reproduce the documented solution for easylfi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Application
- LFI - Local File Inclusion
- Parameters
- First step - Path Traversal check bypass

## Tools

burpsuite, curl, python, file, docker

## Phases

### analysis: Application

The application is a simple web application written in python3 using flask framework. The only available endpoint was index, where the user could have curl files from the server and template them using query parameters surrounded by { }. (e.g.: {test}=1 would replace all '{test}' in the file with '1'). The main function looks as follows: As there is a call to subprocess.run we might suspect RCE, but it wasn't the case, the chall itself was even called easylfi, right?

**Expected:** @app.route("/")
@app.route("/")
def index(filename: str = "index.html"):
    if ".." in filename or "%" in filename:
        return "Do not try path traversal :("

    try:
        proc = subprocess.run(
            ["curl", f"file://{os.getcwd()}/public/{filename}"],
            capture_output=True,
            timeout=1,
        )
    except subprocess.TimeoutExpired:
        return "Timeout"

    if proc.returncode != 0:
        return "Something wrong..."
    return template(proc.stdout.decode(), request.args)

### analysis: LFI - Local File Inclusion

is a vulnerability that allows an attacker to read files from the server. In this case, the attacker can read any file from the server, as long as it is in the public directory. The curl command is used to read the file, but the filename parameter is sanitized, so the attacker couldn't just use ../ to go up in the directory tree and read any file from the server. That was the first obstacle. The second obstacle was that there was a after_reqest decorator that looked as follows: So if the respons

```python
@app.after_request
def waf(response: Response):
    if b"SECCON" in b"".join(response.response):
        return Response("Try harder")
    return response
```

### analysis: Parameters

The only parameters that were acceptable for template replacement were determined by the following function: So the parameters had to be surrounded by { } and couldn't contain { or }. So there was no possibility to replace SECCON in any way (Or was it?), as it was not surrounded by { }.

```python
def validate(key: str) -> bool:
    # E.g. key == "{name}" -> True
    #      key == "name"   -> False
    if len(key) == 0:
        return False
    is_valid = True
    for i, c in enumerate(key):
        if i == 0:
            is_valid &= c == "{"
        elif i == len(key) - 1:
            is_valid &= c == "}"
        else:
            is_valid &= c != "{" and c != "}"
    return is_valid
```

### exploitation: First step - Path Traversal check bypass

The first step was to make a path traversal. If we will look in to curl's man page, we can see that anything in the second argument *([options / URLs])* surrounded by curly braces, is treated as a list of possible options. Means that curl will make requests to http://site.one.com, http://site.two.com and http://site.three.com consecutively. So if we will use the following query: it would have only one option (single dot) everywhere, and there will be our bypass to path traversal: It's always goo

Documented artifact:
"http://site.{one,two,three}.com"

**Expected:** {.}{.}/{.}{.}/flag.txt

### exploitation: First step - Path Traversal check bypass (command 2)

The first step was to make a path traversal. If we will look in to curl's man page, we can see that anything in the second argument *([options / URLs])* surrounded by curly braces, is treated as a list of possible options. Means that curl will make requests to http://site.one.com, http://site.two.com and http://site.three.com consecutively. So if we will use the following query: it would have only one option (single dot) everywhere, and there will be our bypass to path traversal: It's always goo

```python
if ".." in filename or "%" in filename:
    return "Do not try path traversal :("
```

**Expected:** {.}{.}/{.}{.}/flag.txt

### exploitation: Second step - Bypass WAF

The second step was to bypass the WAF. The WAF was checking for the string SECCON in the response, so we had to replace it with something else. The only way to do that was to use the template function, which was replacing the parameters in the file. The only problem was that the parameters had to be surrounded by { } and couldn't contain { or }. So we had to find a way to bypass that. Again - curl feature came in handy. If we have more than one option: Subproccess will catch stdout from both a/f

```bash
./flag.txt{\{,}
```

**Expected:** {a,b}/flag.txt

### exploitation: Second step - Bypass WAF (command 2)

The second step was to bypass the WAF. The WAF was checking for the string SECCON in the response, so we had to replace it with something else. The only way to do that was to use the template function, which was replacing the parameters in the file. The only problem was that the parameters had to be surrounded by { } and couldn't contain { or }. So we had to find a way to bypass that. Again - curl feature came in handy. If we have more than one option: Subproccess will catch stdout from both a/f

Documented artifact:
--_curl_--file:///app/public/../../flag.txt{
--_curl_--file:///app/public/../../flag.txt
<REDACTED_FLAG>

**Expected:** {a,b}/flag.txt

### exploitation: Second step - Bypass WAF (command 3)

The second step was to bypass the WAF. The WAF was checking for the string SECCON in the response, so we had to replace it with something else. The only way to do that was to use the template function, which was replacing the parameters in the file. The only problem was that the parameters had to be surrounded by { } and couldn't contain { or }. So we had to find a way to bypass that. Again - curl feature came in handy. If we have more than one option: Subproccess will catch stdout from both a/f

Documented artifact:
?{=}{

**Expected:** {a,b}/flag.txt

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-11-12-SECCONQuals/easylfi/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-11-12-SECCONQuals/easylfi/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
