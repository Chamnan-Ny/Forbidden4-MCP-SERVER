# Media Server

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E879DA74DD044F8`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2023/Media Server/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202023/Media%20Server/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** AIS 3 Pre Exam 2023
**Difficulty:** 

## Description

A simple HTTP server written in Python for serving media efficiently!

## Concept

A simple HTTP server written in Python for serving media efficiently!

## Objective

Reproduce the documented solution for Media Server and recover the flag.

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

一開始可以發現 do_media 有機會讓你讀任意檔案: 例如 self.path 是 /../etc/passwd 就能讀到 /etc/passwd。(但 //etc/passwd 不行[^1]) 但 do_GET 裡面有檢察 self.path 是否是 /media 開頭，所以 GET /../etc/passwd 是無效的: 不過只要進去讀 BaseHTTPRequestHandler 的 source code 的話可以發現它裡面是會自動找 do_$HTTPMETHOD 的函數來當作 handler 的: source 所以這邊只要用 media 當作 HTTP method 就可以 bypass 這個檢查了。 現在可以任意讀檔了，但還是拿不到 flag，因為 flag 只能透過執行 /readflag 才能讀取，而在沒有 RCE 的方法之下唯一能讀 flag 的方法是靠 do_GET 裡面的這段 code: 而其中的 secret_path 是在 server 啟動時用 secret_path = "/flag_" + os.urandom(16).hex() 生成的隨機 p

```python
def do_media(self):
        filepath = self.path[1:]
        if os.path.exists(filepath):
            # ...
```

### exploitation: Solution (command 2)

一開始可以發現 do_media 有機會讓你讀任意檔案: 例如 self.path 是 /../etc/passwd 就能讀到 /etc/passwd。(但 //etc/passwd 不行[^1]) 但 do_GET 裡面有檢察 self.path 是否是 /media 開頭，所以 GET /../etc/passwd 是無效的: 不過只要進去讀 BaseHTTPRequestHandler 的 source code 的話可以發現它裡面是會自動找 do_$HTTPMETHOD 的函數來當作 handler 的: source 所以這邊只要用 media 當作 HTTP method 就可以 bypass 這個檢查了。 現在可以任意讀檔了，但還是拿不到 flag，因為 flag 只能透過執行 /readflag 才能讀取，而在沒有 RCE 的方法之下唯一能讀 flag 的方法是靠 do_GET 裡面的這段 code: 而其中的 secret_path 是在 server 啟動時用 secret_path = "/flag_" + os.urandom(16).hex() 生成的隨機 p

```python
def do_GET(self):
        if re.fullmatch(r"/media/[a-zA-Z0-9.]+", self.path):
            return self.do_media()
        # ...
```

### exploitation: Solution (command 3)

一開始可以發現 do_media 有機會讓你讀任意檔案: 例如 self.path 是 /../etc/passwd 就能讀到 /etc/passwd。(但 //etc/passwd 不行[^1]) 但 do_GET 裡面有檢察 self.path 是否是 /media 開頭，所以 GET /../etc/passwd 是無效的: 不過只要進去讀 BaseHTTPRequestHandler 的 source code 的話可以發現它裡面是會自動找 do_$HTTPMETHOD 的函數來當作 handler 的: source 所以這邊只要用 media 當作 HTTP method 就可以 bypass 這個檢查了。 現在可以任意讀檔了，但還是拿不到 flag，因為 flag 只能透過執行 /readflag 才能讀取，而在沒有 RCE 的方法之下唯一能讀 flag 的方法是靠 do_GET 裡面的這段 code: 而其中的 secret_path 是在 server 啟動時用 secret_path = "/flag_" + os.urandom(16).hex() 生成的隨機 p

```bash
curl -X media --path-as-is 'http://chals1.ais3.org:25519/../etc/passwd'
root:x:0:0:root:/root:/bin/ash
bin:x:1:1:bin:/bin:/sbin/nologin
...
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2023/Media Server/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202023/Media%20Server/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
