# pngparser

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A0943DA856BA8E52`
> Repository: pwning/public-writeup
> Original path: codegate2017/pngparser/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2017/pngparser/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Codegate 2017
**Difficulty:** 

## Description

We are given a URL for a website that accepts either a PNG either via an upload or a URL and parses it. The result page includes the contents of the image file in base64. Specifying a file:// URL allows dumping the source of the web app: We find that it calls a binary called PNGParser on the input file, and dumped that file as well. It is a 32 bit binary with no interesting protections. Reversing the binary, we see that it calls parses a PNG and then calls system to print a success message for no good reason. This appears to have been a pattern in this CTF. The PNG chunk parsing code has a rather contrived bug (there is another contrived bug with an uninitialized function pointer in PLTE chunk handling, but we did not use this). The program repeatedly reads up to 0x10000 bytes from the input file and runs the following code to process what it read: For no good reason, it copies 2000 byte

## Concept

We are given a URL for a website that accepts either a PNG either via an upload or a URL and parses it. The result page includes the contents of the image file in base64. Specifying a file:// URL allows dumping the source of the web app: We find that it calls a binary called PNGParser on the input file, and dumped that file as well. It is a 32 bit binary with no interesting protections. Reversing the binary, we see that it calls parses a PNG and then calls system to print a success message for no good reason. This appears to have been a pattern in this CTF. The PNG chunk parsing code has a rather contrived bug (there is another contrived bug with an uninitialized function pointer in PLTE chunk handling, but we did not use this). The program repeatedly reads up to 0x10000 bytes from the input file and runs the following code to process what it read: For no good reason, it copies 2000 byte

## Objective

Reproduce the documented solution for pngparser and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- pngparser - Pwnable Challenge
- pngparser - Pwnable Challenge (command 2)
- pngparser - Pwnable Challenge (command 3)

## Tools

curl, file

## Phases

### analysis: pngparser - Pwnable Challenge

We are given a URL for a website that accepts either a PNG either via an upload or a URL and parses it. The result page includes the contents of the image file in base64. Specifying a file:// URL allows dumping the source of the web app: We find that it calls a binary called PNGParser on the input file, and dumped that file as well. It is a 32 bit binary with no interesting protections. Reversing the binary, we see that it calls parses a PNG and then calls system to print a success message for n

```bash
curl http://{target_ip}:2223/url -F protocol=file:// -F url=/app/app.py
```

**Expected:** sh3_1s_b3t1fu1_#$%

### analysis: pngparser - Pwnable Challenge (command 2)

We are given a URL for a website that accepts either a PNG either via an upload or a URL and parses it. The result page includes the contents of the image file in base64. Specifying a file:// URL allows dumping the source of the web app: We find that it calls a binary called PNGParser on the input file, and dumped that file as well. It is a 32 bit binary with no interesting protections. Reversing the binary, we see that it calls parses a PNG and then calls system to print a success message for n

```c
// data is a fixed heap buffer that 0x10000 bytes is repeatedly read into
  // len is the number of bytes read.
  size_t offset = 0;
  while ( offset = state->capacity - state->length )
      amount = state->capacity - state->length;
    else
      amount = 2000;
    ...
    memcpy(&state->buf[state->length], &data[offset], amount);
    state->length += amount;
    offset += amount;
    if ( state->length >= state->capacity )
    {
      ok = process_chunk(state);
      if ( !ok )
        return 0;
    }
  }
```

**Expected:** sh3_1s_b3t1fu1_#$%

### analysis: pngparser - Pwnable Challenge (command 3)

We are given a URL for a website that accepts either a PNG either via an upload or a URL and parses it. The result page includes the contents of the image file in base64. Specifying a file:// URL allows dumping the source of the web app: We find that it calls a binary called PNGParser on the input file, and dumped that file as well. It is a 32 bit binary with no interesting protections. Reversing the binary, we see that it calls parses a PNG and then calls system to print a success message for n

Documented artifact:
<REDACTED_FLAG>

**Expected:** sh3_1s_b3t1fu1_#$%

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2017/pngparser/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2017/pngparser/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
