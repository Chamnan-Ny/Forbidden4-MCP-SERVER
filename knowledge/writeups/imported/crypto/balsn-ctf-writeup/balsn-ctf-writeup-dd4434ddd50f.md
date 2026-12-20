# Midnight Sun CTF 2019 Quals

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA8D5ED559C68580`
> Repository: balsn/ctf_writeup
> Original path: 20190406-midnightsunctf/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190406-midnightsunctf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 20190406 Midnightsunctf
**Difficulty:** 

## Description

The mbr code is in dos.img Use IDA then you can reverse the code You can find a jump table and the offset based on your input character Only nine characters have some check operations and you can easily find out that it indicate the order of those characters. Finally, you will find the password sojupwner And the flag is <REDACTED_FLAG>

## Concept

The mbr code is in dos.img Use IDA then you can reverse the code You can find a jump table and the offset based on your input character Only nine characters have some check operations and you can easily find out that it indicate the order of those characters. Finally, you will find the password sojupwner And the flag is <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Midnight Sun CTF 2019 Quals and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Marcodowno
- Marcodowno (command 2)
- Marcodowno (command 3)

## Tools

curl, python, pwntools, gdb, file

## Phases

### analysis: Marcodowno

This challenge filter and replace our input: function markdown(text){ text = text.replace(/[') .replace(/> ?([^\n]+)/g, '$1') .replace(/\*\*([^*]+)\*\*/g, '$1') .replace(/([^_]+)/g, '$1') .replace(/\*([^\s][^*]+)\*/g, '$1') .replace(/\* ([^*]+)/g, '$1') .replace(/##### ([^#\n]+)/g, '$1') .replace(/#### ([^#\n]+)/g, '$1') .replace(/### ([^#\n]+)/g, '$1') .replace(/## ([^#\n]+)/g, '$1') .replace(/# ([^#\n]+)/g, '$1') .replace(/(?$1') .replace(/!\[([^\]]+)\]\((https?:\/\/[a-zA-Z0-9./?#]+)\)/g, '')

Documented artifact:
- Our goal is to pop `alert(1)` on chrome environment.
- We can close double quote of ``'s `alt` attribute.
- Payload:
    - ``
- `<REDACTED_FLAG>`

### Bigspin

- This challenge give us four link: `/admin/`, `/uberadmin/`, `/user/`, `/pleb/`
	- `/admin/` => 404
	- `/uberadmin/` => 403
	- `/user/` => 403
	- `/pleb/` => 200
- The content of `/pleb/` is:
	- 
	- same as `example.com`
- Fuzzing it!
	- `/pleb./` => 200
	- `/ple%62/` => 200
	- `/pleb` => 404
	- `/pleb:` => 500
	- `/pleb../` => 502
	- `/pleba/` => 502
	- ...
- So we can guess the proxy rule may look like:
	- `/pleb[INPUT]` => `example.com[INPUT]`
	- Testing with DNS LOG: `/pleb.kaibro.tw`
	- Received a request: `example.com.kaibro.tw`
- Set `example.com.gg.kaibro.tw` to point `127.0.0.1`
	- Then we can visit `/pleb.gg.kaibro.tw/user/` now.
	- There is only one file `nginx.c%C3%B6nf%20` under `/user/`
	- Double encode the filename and read it:

**Expected:** And the user's information is saved at `http://cloudb-01.play.midnightsunctf.se/userinfo/dw0fjw02@dw0fjw02.dw/info.json`:
...
If we randomly type a email, the server will return a Amazon S3 bucket error message. It seems to reversely proxy the request.
...
An error occurs when decrypting `msg2.gpg`. However, we get a hint from `dec3.txt`:
...
Observe the session keys used in `msg1.gpg` and `msg3.gpg`
...
which are
...
And we can guess the session key used in `msg2.gpg`:
...
If m is the multiplicative order of `Z*/qZ*`, k will be one.
However, there's a assertion prevents us to send such `m`:
...
Instead, we can let k be an element in a small subgroup of `Z*/qZ*`, so we can try all possible `k`.
Possible sizes of subgroup is the factor of the order:

### analysis: Marcodowno (command 2)

This challenge filter and replace our input: function markdown(text){ text = text.replace(/[') .replace(/> ?([^\n]+)/g, '$1') .replace(/\*\*([^*]+)\*\*/g, '$1') .replace(/([^_]+)/g, '$1') .replace(/\*([^\s][^*]+)\*/g, '$1') .replace(/\* ([^*]+)/g, '$1') .replace(/##### ([^#\n]+)/g, '$1') .replace(/#### ([^#\n]+)/g, '$1') .replace(/### ([^#\n]+)/g, '$1') .replace(/## ([^#\n]+)/g, '$1') .replace(/# ([^#\n]+)/g, '$1') .replace(/(?$1') .replace(/!\[([^\]]+)\]\((https?:\/\/[a-zA-Z0-9./?#]+)\)/g, '')

Documented artifact:
- `/admin` is `internal;`
	- only allow internal requests
- `/uberadmin` only allow IP `{target_ip}`

- How to bypass these restrictions?
	- `X-Accel-Redirect` header can bypass the `internal` restriction.
	- https://www.nginx.com/resources/wiki/start/topics/examples/x-accel/
	- > X-accel allows for internal redirection to a location determined by a header returned from a backend.
- Run a web server and send header with `proxy_pass` to bypass `/admin` restriction:

**Expected:** And the user's information is saved at `http://cloudb-01.play.midnightsunctf.se/userinfo/dw0fjw02@dw0fjw02.dw/info.json`:
...
If we randomly type a email, the server will return a Amazon S3 bucket error message. It seems to reversely proxy the request.
...
An error occurs when decrypting `msg2.gpg`. However, we get a hint from `dec3.txt`:
...
Observe the session keys used in `msg1.gpg` and `msg3.gpg`
...
which are
...
And we can guess the session key used in `msg2.gpg`:
...
If m is the multiplicative order of `Z*/qZ*`, k will be one.
However, there's a assertion prevents us to send such `m`:
...
Instead, we can let k be an element in a small subgroup of `Z*/qZ*`, so we can try all possible `k`.
Possible sizes of subgroup is the factor of the order:

### analysis: Marcodowno (command 3)

This challenge filter and replace our input: function markdown(text){ text = text.replace(/[') .replace(/> ?([^\n]+)/g, '$1') .replace(/\*\*([^*]+)\*\*/g, '$1') .replace(/([^_]+)/g, '$1') .replace(/\*([^\s][^*]+)\*/g, '$1') .replace(/\* ([^*]+)/g, '$1') .replace(/##### ([^#\n]+)/g, '$1') .replace(/#### ([^#\n]+)/g, '$1') .replace(/### ([^#\n]+)/g, '$1') .replace(/## ([^#\n]+)/g, '$1') .replace(/# ([^#\n]+)/g, '$1') .replace(/(?$1') .replace(/!\[([^\]]+)\]\((https?:\/\/[a-zA-Z0-9./?#]+)\)/g, '')

Documented artifact:
- the content of `/admin/flag.txt`:
	- `hmmm, should admins really get flags? seems like an uberadmin thing to me`
	- so we need to bypass `/uberadmin`

- There is a **Path Traversal vulnerability** in the Nginx config:
	- `/admin` alias to `/var/www/html/admin/`
	- No trailing slash on `/admin`
	- We can visit parent directory by `/admin../`

**Expected:** And the user's information is saved at `http://cloudb-01.play.midnightsunctf.se/userinfo/dw0fjw02@dw0fjw02.dw/info.json`:
...
If we randomly type a email, the server will return a Amazon S3 bucket error message. It seems to reversely proxy the request.
...
An error occurs when decrypting `msg2.gpg`. However, we get a hint from `dec3.txt`:
...
Observe the session keys used in `msg1.gpg` and `msg3.gpg`
...
which are
...
And we can guess the session key used in `msg2.gpg`:
...
If m is the multiplicative order of `Z*/qZ*`, k will be one.
However, there's a assertion prevents us to send such `m`:
...
Instead, we can let k be an element in a small subgroup of `Z*/qZ*`, so we can try all possible `k`.
Possible sizes of subgroup is the factor of the order:

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20190406-midnightsunctf/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190406-midnightsunctf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
