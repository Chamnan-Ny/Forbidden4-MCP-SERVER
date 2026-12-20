# Ghost in the Shellcode 2014: Radioactive

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D8B2E6F14DC35F7A`
> Repository: ctfs/write-ups-2014
> Original path: ghost-in-the-shellcode-2014/radioactive/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2014/radioactive/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Ghost In The Shellcode 2014
**Difficulty:** 

## Description

Write-up by Matir. The headers of the provided radioactive-684d33ba06af30b9ad1a79abb3c6cecec74db18e file contain 7zXZ, indicating it’s xz-compressed data. So, extract the file using the built-in xz or unxz commands: xz -dc radioactive.txt unxz radioactive.txt Alternatively, extract the provided file using p7zip: Then, you can see that the included code is a Python script, the core of which is below: So, it looks for a tag:command pair, where the tag is hex-encoded and the command is base64-encoded. The command must be valid Python, passed through compile and eval, so you’ll need to send a response back to yourself via self.request.send(). So how’s the tag calculated? Every 16-byte block of t

## Concept

Write-up by Matir. The headers of the provided radioactive-684d33ba06af30b9ad1a79abb3c6cecec74db18e file contain 7zXZ, indicating it’s xz-compressed data. So, extract the file using the built-in xz or unxz commands: xz -dc radioactive.txt unxz radioactive.txt Alternatively, extract the provided file using p7zip: Then, you can see that the included code is a Python script, the core of which is below: So, it looks for a tag:command pair, where the tag is hex-encoded and the command is base64-encoded. The command must be valid Python, passed through compile and eval, so you’ll need to send a response back to yourself via self.request.send(). So how’s the tag calculated? Every 16-byte block of t

## Objective

Reproduce the documented solution for Ghost in the Shellcode 2014: Radioactive and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, file

## Phases

### analysis: Write-up

Write-up by Matir. The headers of the provided radioactive-684d33ba06af30b9ad1a79abb3c6cecec74db18e file contain 7zXZ, indicating it’s xz-compressed data. So, extract the file using the built-in xz or unxz commands: xz -dc radioactive.txt unxz radioactive.txt Alternatively, extract the provided file using p7zip: Then, you can see that the included code is a Python script, the core of which is below: So, it looks for a tag:command pair, where the tag is hex-encoded and the command is base64-encod

```bash
7z x radioactive-684d33ba06af30b9ad1a79abb3c6cecec74db18e
```

### analysis: Write-up (command 2)

Write-up by Matir. The headers of the provided radioactive-684d33ba06af30b9ad1a79abb3c6cecec74db18e file contain 7zXZ, indicating it’s xz-compressed data. So, extract the file using the built-in xz or unxz commands: xz -dc radioactive.txt unxz radioactive.txt Alternatively, extract the provided file using p7zip: Then, you can see that the included code is a Python script, the core of which is below: So, it looks for a tag:command pair, where the tag is hex-encoded and the command is base64-encod

```python
class RadioactiveHandler(SocketServer.BaseRequestHandler):
  def handle(self):
    key = open("secret", "rb").read()
    cipher = AES.new(key, AES.MODE_ECB)

    self.request.send("Waiting for command:\n")
    tag, command = self.request.recv(1024).strip().split(':')
    command = binascii.a2b_base64(command)
    pad = "\x00" * (16 - (len(command) % 16))
    command += pad

    blocks = [command[x:x+16] for x in xrange(0, len(command), 16)]
    cts = [str_to_bytes(cipher.encrypt(block)) for block in blocks]
    for block in cts:
      print ''.join(chr(x) for x in block).encode('hex')

    command = command[:-len(pad)]

    t = reduce(lambda x, y: [xx^yy for xx, yy in zip(x, y)], cts)
    t = ''.join([chr(x) for x in t]).encode('hex')

    match = True
    print tag, t
    for i, j in zip(tag, t):
      if i != j:
        match = False

    del key
    del cipher

    if not match:
      self.request.send("Checks failed!\n")
    eval(compile(command, "script", "exec"))

    return
```

### analysis: Write-up (command 3)

Write-up by Matir. The headers of the provided radioactive-684d33ba06af30b9ad1a79abb3c6cecec74db18e file contain 7zXZ, indicating it’s xz-compressed data. So, extract the file using the built-in xz or unxz commands: xz -dc radioactive.txt unxz radioactive.txt Alternatively, extract the provided file using p7zip: Then, you can see that the included code is a Python script, the core of which is below: So, it looks for a tag:command pair, where the tag is hex-encoded and the command is base64-encod

```python
import os

self.request.send("Send command to eval: \n")
cmd = self.request.recv(1024).strip()

good = True
for b in cmd:
  if b not in '0123456789+-=/%^* ()':
    good = False

if good:
  self.request.send(str(eval(cmd)) + "\n")
else:
  self.request.send("???\n")
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `ghost-in-the-shellcode-2014/radioactive/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/ghost-in-the-shellcode-2014/radioactive/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
