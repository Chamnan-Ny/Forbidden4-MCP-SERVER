# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8CB2D6D5AFA865D9`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: forensics/Deception Strategy/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/forensics/Deception%20Strategy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Deception Strategy 28th June 2026 Prepared by: bquanman Challenge author: bquanman Difficulty: Easy Classification: Official

## Concept

Deception Strategy 28th June 2026 Prepared by: bquanman Challenge author: bquanman Difficulty: Easy Classification: Official

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic Wireshark or tshark filtering
- Windows Process Monitor analysis
- Process-tree and DLL-load analysis
- Basic static reverse engineering
- RC4 key recovery and traffic decryption

## Tools

python, wireshark, tshark

## Phases

### analysis: [1/8] What is the name of the process that originated the malicious behavior?

The protocol hierarchy shows that most traffic uses encrypted QUIC or TLS. However, the capture also contains four plaintext HTTP requests that stand out from the surrounding Telegram, Discord, and 3uTools traffic: All four requests target {target_ip} and carry high-entropy binary request bodies. Legitimate Discord experiment traffic uses HTTPS and JSON. The lookalike hostname, plaintext transport, and binary payload identify this flow as suspicious: The Discord-themed network indicators provi

**Expected:** 3702    Jun 27, 2026 21:28:12.192959000 +07    {target_ip}    {target_ip}    POST    discord-cdn.com /api/v9/experiments    Discord/1.0
8800    Jun 27, 2026 21:28:36.935784000 +07    {target_ip}    {target_ip}    POST    discord-cdn.com /api/v9/experiments    Discord/1.0
9590    Jun 27, 2026 21:29:09.982031000 +07    {target_ip}    {target_ip}    POST    discord-cdn.com /api/v9/experiments    Discord/1.0
12133   Jun 27, 2026 21:29:32.411803000 +07    {target_ip}    {target_ip}    POST    discord-cdn.com /api/v9/experiments    Discord/1.0
...
C2 candidate: {target_ip}:80
Host:         discord-cdn.com
URI:          /api/v9/experiments
User-Agent:   Discord/1.0

### analysis: [2/8] What is the Unix epoch timestamp when the malicious module was loaded?

Apply the following filters in Process Monitor: The results show d3d11.dll loading from a user-writable Discord application directory. Windows normally loads Microsoft's Direct3D library from C:\Windows\System32\d3d11.dll. The user-profile copy also lacks Microsoft's digital signature, which confirms that it is not the legitimate system module. The process tree shows Discord PID 7664 spawning PID 8152 with the following command line: The malicious Load Image event occurred at 2026-06-27 14:28:11

**Expected:** Process Name  is  Discord.exe    Include
Operation     is  Load Image     Include
...
rundll32.exe "C:\Users\admin\AppData\Local\Discord\app-1.0.9243\d3d11.dll",D3D11CreateDevice

### analysis: [3/8] Which exported function of the malicious module was invoked later?

The rundll32.exe command line names the export after the comma: Answer: D3D11CreateDevice

**Expected:** D3D11CreateDevice

### analysis: [4/8] What 16-byte registry value does the malware use to derive its RC4 key (00aa11bb...)?

Detect It Easy identifies UPX packing. Unpack the sample before analyzing it: Opening the unpacked DLL in IDA exposes the worker logic and its Windows API calls. RunWorker coordinates the malware's core behavior. It reads a 16-byte SessionToken from the registry, generates and stores one if necessary, and reverses the token to form the RC4 key. It then monitors the clipboard, encrypts each newly observed value, and sends the raw ciphertext to the C2 server over HTTP. The recovered execution chai

```bash
upx -d d3d11.dll -o d3d11-unpack.dll
```

**Expected:** Discord.exe loads d3d11.dll
  -> DllMain spawns rundll32.exe with export D3D11CreateDevice
  -> D3D11CreateDevice creates a named mutex
  -> RunWorker reads or generates a 16-byte SessionToken
  -> RunWorker monitors the clipboard for changes
  -> Rc4Crypt encrypts each new clipboard value
  -> SendTelemetry posts the raw ciphertext to the fake Discord endpoint
...
HKCU\Environment\SessionToken
...
Path       contains  SessionToken     Include
Operation  is        RegQueryValue    Include
...
Type:   REG_BINARY
Length: 16
Data:   1a a3 a6 58 ce 2c 4a 42 58 98 3e ba 18 53 f0 8c

### analysis: [5/8] What is the name of the mutex created by the malware?

The exported D3D11CreateDevice function creates a named mutex: The function checks for ERROR_ALREADY_EXISTS to prevent a second worker instance from running. Answer: Local\DiscordRuntimeCache

```cpp
MutexW = CreateMutexW(0, 1, L"Local\\DiscordRuntimeCache");
```

### analysis: [6/8] What is the MITRE ATT&CK technique ID for the collection method?

GetClipboardText calls the following Windows APIs: The worker polls the clipboard and processes each newly observed value. MITRE ATT&CK maps this collection behavior to Clipboard Data. Answer: T1115

**Expected:** OpenClipboard
GetClipboardData
GlobalLock
CloseClipboard

### exploitation: Reconstructing the decryption routine

RunWorker reverses the 16-byte registry value before passing it to Rc4Crypt. Persisted SessionToken: Effective RC4 key: The supplied decrypt_pcap.py script extracts and decrypts the request bodies: It selects the malicious requests with this display filter: The script extracts http.file_data and decrypts each body with RC4. The four plaintext clipboard entries are: The final entry contains the stolen twelve-word cryptocurrency wallet recovery phrase. Answer: glow fix connect talon title risk bar

```bash
python3 decrypt_pcap.py network.pcap
```

**Expected:** 1a a3 a6 58 ce 2c 4a 42 58 98 3e ba 18 53 f0 8c
...
8c f0 53 18 ba 3e 98 58 42 4a 2c ce 58 a6 a3 1a
...
Frame 3702:
In the ancient, chaotic infancy of the continent, humanity knew only iron
and blood. [...]

Frame 8800:
Under Astrael's silent vigil, roads replaced raids and grain was stored
instead of stolen. [...]

Frame 9590:
https://www.youtube.com/watch?v=zD2XAgiMajA&list=RDzD2XAgiMajA&start_radio=1

Frame 12133:
glow fix connect talon title risk barrel marine truth disease garbage cheese

### exploitation: Reconstructing the decryption routine (command 2)

RunWorker reverses the 16-byte registry value before passing it to Rc4Crypt. Persisted SessionToken: Effective RC4 key: The supplied decrypt_pcap.py script extracts and decrypts the request bodies: It selects the malicious requests with this display filter: The script extracts http.file_data and decrypts each body with RC4. The four plaintext clipboard entries are: The final entry contains the stolen twelve-word cryptocurrency wallet recovery phrase. Answer: glow fix connect talon title risk bar

Documented artifact:
http.host == "discord-cdn.com" &&
http.request.method == "POST" &&
http.request.uri == "/api/v9/experiments"

**Expected:** 1a a3 a6 58 ce 2c 4a 42 58 98 3e ba 18 53 f0 8c
...
8c f0 53 18 ba 3e 98 58 42 4a 2c ce 58 a6 a3 1a
...
Frame 3702:
In the ancient, chaotic infancy of the continent, humanity knew only iron
and blood. [...]

Frame 8800:
Under Astrael's silent vigil, roads replaced raids and grain was stored
instead of stolen. [...]

Frame 9590:
https://www.youtube.com/watch?v=zD2XAgiMajA&list=RDzD2XAgiMajA&start_radio=1

Frame 12133:
glow fix connect talon title risk barrel marine truth disease garbage cheese

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `forensics/Deception Strategy/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/forensics/Deception%20Strategy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
