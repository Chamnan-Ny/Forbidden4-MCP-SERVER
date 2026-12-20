# Frostline RLY-104 Feeder Guard RTU

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DA2E6D88F803BDCA`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: ics/Crownspire Transfer/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/ics/Crownspire%20Transfer/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** medium

## Description

Stormbound crews found a Frostline feeder RTU still guarding the Crownspire east transfer bus. The live HMI shows a loaded transfer pump and a transfer breaker held open by an interlock. Recover enough control to force the unsafe transfer and collect the checkpoint token from the resulting feeder-trip alarm.

## Concept

Stormbound crews found a Frostline feeder RTU still guarding the Crownspire east transfer bus. The live HMI shows a loaded transfer pump and a transfer breaker held open by an interlock. Recover enough control to force the unsafe transfer and collect the checkpoint token from the resulting feeder-trip alarm.

## Objective

Reproduce the documented solution for Frostline RLY-104 Feeder Guard RTU and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic TCP service enumeration
- Basic HTTP endpoint inspection
- Basic PCAP triage
- Ability to read simple IEC 60870-5-104 APDU fields
- Basic Python scripting for raw TCP protocols
- Basic use of a protocol library for IEC-104 commands

## Tools

nmap, curl, netcat, python, file, wireshark, tshark, tcpdump

## Phases

### enumeration: Step 1 - Enumerate The Exposed Services

Start with a TCP scan. The challenge exposes only the HMI and the field protocol service. Manual enumeration Useful output The important result is two exposed services. 18081/tcp is the HMI. 2404/tcp is IEC 60870-5-104. Confirm that the HMI is HTTP. Useful output Confirm that port 2404 behaves like IEC-104 by sending STARTDT act. Useful output The response 68 04 0b 00 00 00 is STARTDT con, so the target is ready to exchange IEC-104 data after STARTDT. The quick protocol detail needed at this poi

```bash
nmap -sT -Pn -p 2404,18081 127.0.0.1
```

**Expected:** Starting Nmap 7.98 ( https://nmap.org ) at 2026-06-07 11:58 +0300
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00011s latency).

PORT STATE SERVICE
2404/tcp open iec-104
18081/tcp open unknown

Nmap done: 1 IP address (1 host up) scanned in 0.02 seconds
...
HTTP/1.0 200 OK
Server: FrostlineHMI/2.8 Python/3.12.3
Date: Sun, 07 Jun 2026 08:58:52 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 17043
Cache-Control: no-store

html

Frostline RLY-104 Feeder Guard RTU
...
00000000: 68 04 0b 00 00 00 h.....

### enumeration: Step 1 - Enumerate The Exposed Services (command 2)

Start with a TCP scan. The challenge exposes only the HMI and the field protocol service. Manual enumeration Useful output The important result is two exposed services. 18081/tcp is the HMI. 2404/tcp is IEC 60870-5-104. Confirm that the HMI is HTTP. Useful output Confirm that port 2404 behaves like IEC-104 by sending STARTDT act. Useful output The response 68 04 0b 00 00 00 is STARTDT con, so the target is ready to exchange IEC-104 data after STARTDT. The quick protocol detail needed at this poi

```bash
printf 'GET / HTTP/1.1\r\nHost: 127.0.0.1:18081\r\nConnection: close\r\n\r\n' \
 | nc -w 3 127.0.0.1 18081 \
 | sed -n '1,18p'
```

**Expected:** Starting Nmap 7.98 ( https://nmap.org ) at 2026-06-07 11:58 +0300
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00011s latency).

PORT STATE SERVICE
2404/tcp open iec-104
18081/tcp open unknown

Nmap done: 1 IP address (1 host up) scanned in 0.02 seconds
...
HTTP/1.0 200 OK
Server: FrostlineHMI/2.8 Python/3.12.3
Date: Sun, 07 Jun 2026 08:58:52 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 17043
Cache-Control: no-store

html

Frostline RLY-104 Feeder Guard RTU
...
00000000: 68 04 0b 00 00 00 h.....

### enumeration: Step 1 - Enumerate The Exposed Services (command 3)

Start with a TCP scan. The challenge exposes only the HMI and the field protocol service. Manual enumeration Useful output The important result is two exposed services. 18081/tcp is the HMI. 2404/tcp is IEC 60870-5-104. Confirm that the HMI is HTTP. Useful output Confirm that port 2404 behaves like IEC-104 by sending STARTDT act. Useful output The response 68 04 0b 00 00 00 is STARTDT con, so the target is ready to exchange IEC-104 data after STARTDT. The quick protocol detail needed at this poi

```bash
printf '\x68\x04\x07\x00\x00\x00' | nc -w 2 127.0.0.1 2404 | xxd -g1 -l 32
```

**Expected:** Starting Nmap 7.98 ( https://nmap.org ) at 2026-06-07 11:58 +0300
Nmap scan report for localhost (127.0.0.1)
Host is up (0.00011s latency).

PORT STATE SERVICE
2404/tcp open iec-104
18081/tcp open unknown

Nmap done: 1 IP address (1 host up) scanned in 0.02 seconds
...
HTTP/1.0 200 OK
Server: FrostlineHMI/2.8 Python/3.12.3
Date: Sun, 07 Jun 2026 08:58:52 GMT
Content-Type: text/html; charset=utf-8
Content-Length: 17043
Cache-Control: no-store

html

Frostline RLY-104 Feeder Guard RTU
...
00000000: 68 04 0b 00 00 00 h.....

### enumeration: Step 2 - Enumerate The HMI Surface

Open the HMI in a browser and inspect the page source. The HMI itself shows the process, and the source reveals which public JSON endpoints back the live display. Useful output A wordlist is not required to solve once the page source is inspected, but I still checked common public route stems. I used the current SecLists DirBuster small list and verified locally that it contains status, identity, and alarms. I did not rely on hosted filenames being visible in the UI. Wordlist setup Compact route

```bash
curl -s http://127.0.0.1:18081/ \
 | rg -n 'fetch\("|status\.json|alarms|identity\.json'
```

**Expected:** 393:

415: fetch("/status.json", { cache: "no-store" }),
416: fetch("/alarms", { cache: "no-store" }),
451: const rows = alarmState.alarms.map(a => `

${escapeHtml(a.id)}

${escapeHtml(a.severity)}

${escapeHtml(a.message)}

`);
452: document.getElementById("alarms").innerHTML = rows.join("") || "

clear

";
...
/status.json 200 664
/identity.json 200 212
/alarms 200 121

### enumeration: Step 2 - Enumerate The HMI Surface (command 2)

Open the HMI in a browser and inspect the page source. The HMI itself shows the process, and the source reveals which public JSON endpoints back the live display. Useful output A wordlist is not required to solve once the page source is inspected, but I still checked common public route stems. I used the current SecLists DirBuster small list and verified locally that it contains status, identity, and alarms. I did not rely on hosted filenames being visible in the UI. Wordlist setup Compact route

```bash
curl -L \
 https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/DirBuster-2007_directory-list-2.3-small.txt \
 -o /tmp/DirBuster-2007_directory-list-2.3-small.txt

for word in status identity alarms; do
 rg -x "$word" /tmp/DirBuster-2007_directory-list-2.3-small.txt >/dev/null
done
```

**Expected:** 393:

415: fetch("/status.json", { cache: "no-store" }),
416: fetch("/alarms", { cache: "no-store" }),
451: const rows = alarmState.alarms.map(a => `

${escapeHtml(a.id)}

${escapeHtml(a.severity)}

${escapeHtml(a.message)}

`);
452: document.getElementById("alarms").innerHTML = rows.join("") || "

clear

";
...
/status.json 200 664
/identity.json 200 212
/alarms 200 121

### enumeration: Step 2 - Enumerate The HMI Surface (command 3)

Open the HMI in a browser and inspect the page source. The HMI itself shows the process, and the source reveals which public JSON endpoints back the live display. Useful output A wordlist is not required to solve once the page source is inspected, but I still checked common public route stems. I used the current SecLists DirBuster small list and verified locally that it contains status, identity, and alarms. I did not rely on hosted filenames being visible in the UI. Wordlist setup Compact route

```bash
python3 - <<'PY'
from urllib.error import HTTPError
from urllib.request import urlopen

base = "http://127.0.0.1:18081"
words = ["status", "identity", "alarms", "backup", "static", "api", "robots"]

for word in words:
 for suffix in ("", ".json"):
 path = "/" + word + suffix
 try:
 with urlopen(base + path, timeout=3) as response:
 body = response.read()
 print(f"{path:<18} {response.status:<3} {len(body)}")
 except HTTPError as error:
 body = error.read()
 if error.code != 404:
 print(f"{path:<18} {error.code:<3} {len(body)}")
PY
```

**Expected:** 393:

415: fetch("/status.json", { cache: "no-store" }),
416: fetch("/alarms", { cache: "no-store" }),
451: const rows = alarmState.alarms.map(a => `

${escapeHtml(a.id)}

${escapeHtml(a.severity)}

${escapeHtml(a.message)}

`);
452: document.getElementById("alarms").innerHTML = rows.join("") || "

clear

";
...
/status.json 200 664
/identity.json 200 212
/alarms 200 121

### analysis: Step 3 - Read The HMI State As Process Evidence

The HMI status endpoint identifies the controller and gives live process values. These values change as the scan loop runs, so exact numeric measurements vary between requests. The boolean states and relationships are what matter. Raw request Real response from a clean run The same PLC identity can be queried directly. Raw request Real response The alarm endpoint starts with only the interlock alarm. Raw request Real response from a clean run The observations from this step are enough to define

Documented artifact:
GET /status.json HTTP/1.1
Host: 127.0.0.1:18081
Connection: close

**Expected:** HTTP/1.0 200 OK
Server: FrostlineHMI/2.8 Python/3.12.3
Date: Sun, 07 Jun 2026 09:07:24 GMT
Content-Type: application/json
Content-Length: 664
Cache-Control: no-store

{"plc":{"vendor":"Frostline Controls","product":"RLY-104","model":"Frostline RLY-104 Feeder Guard RTU","revision":"2.8.4","application":"Crownspire East Feeder Transfer","common_address":17},"scan":35,"authorized":false,"authorized_ttl":0.0,"last_handoff":"none","last_command":"boot","process":{"main_breaker_closed":true,"tie_breaker_closed":false,"transfer_pump_running":true,"interlock_bypass":false,"feeder_trip":false,"bus_voltage_kv":11.19,"feeder_load_mw":3.68,"sync_angle_deg":12.5,"transformer_temp_c":68.7},"events":["PLC boot: Frostline RLY-104 feeder transfer image 2.8.4 loaded.","TRANSFER INHIBIT: breaker 52-T held open by phase-angle interlock."]}
...
HTTP/1.0 200 OK
Server: FrostlineHMI/2.8 Python/3.12.3
Date: Sun, 07 Jun 2026 09:07:25 GMT
Content-Type: application/json
Content-Length: 212
Cache-Control: no-store

{"vendor":"Frostline Controls","product":"RLY-104","model":"Frostline RLY-104 Feeder Guard RTU","revision":"2.8.4","application":"Crownspire East Feeder Transfer","protocol":"IEC 60870-5-104","comm

### analysis: Step 3 - Read The HMI State As Process Evidence (command 2)

The HMI status endpoint identifies the controller and gives live process values. These values change as the scan loop runs, so exact numeric measurements vary between requests. The boolean states and relationships are what matter. Raw request Real response from a clean run The same PLC identity can be queried directly. Raw request Real response The alarm endpoint starts with only the interlock alarm. Raw request Real response from a clean run The observations from this step are enough to define

Documented artifact:
GET /identity.json HTTP/1.1
Host: 127.0.0.1:18081
Connection: close

**Expected:** HTTP/1.0 200 OK
Server: FrostlineHMI/2.8 Python/3.12.3
Date: Sun, 07 Jun 2026 09:07:24 GMT
Content-Type: application/json
Content-Length: 664
Cache-Control: no-store

{"plc":{"vendor":"Frostline Controls","product":"RLY-104","model":"Frostline RLY-104 Feeder Guard RTU","revision":"2.8.4","application":"Crownspire East Feeder Transfer","common_address":17},"scan":35,"authorized":false,"authorized_ttl":0.0,"last_handoff":"none","last_command":"boot","process":{"main_breaker_closed":true,"tie_breaker_closed":false,"transfer_pump_running":true,"interlock_bypass":false,"feeder_trip":false,"bus_voltage_kv":11.19,"feeder_load_mw":3.68,"sync_angle_deg":12.5,"transformer_temp_c":68.7},"events":["PLC boot: Frostline RLY-104 feeder transfer image 2.8.4 loaded.","TRANSFER INHIBIT: breaker 52-T held open by phase-angle interlock."]}
...
HTTP/1.0 200 OK
Server: FrostlineHMI/2.8 Python/3.12.3
Date: Sun, 07 Jun 2026 09:07:25 GMT
Content-Type: application/json
Content-Length: 212
Cache-Control: no-store

{"vendor":"Frostline Controls","product":"RLY-104","model":"Frostline RLY-104 Feeder Guard RTU","revision":"2.8.4","application":"Crownspire East Feeder Transfer","protocol":"IEC 60870-5-104","comm

### analysis: Step 3 - Read The HMI State As Process Evidence (command 3)

The HMI status endpoint identifies the controller and gives live process values. These values change as the scan loop runs, so exact numeric measurements vary between requests. The boolean states and relationships are what matter. Raw request Real response from a clean run The same PLC identity can be queried directly. Raw request Real response The alarm endpoint starts with only the interlock alarm. Raw request Real response from a clean run The observations from this step are enough to define

Documented artifact:
GET /alarms HTTP/1.1
Host: 127.0.0.1:18081
Connection: close

**Expected:** HTTP/1.0 200 OK
Server: FrostlineHMI/2.8 Python/3.12.3
Date: Sun, 07 Jun 2026 09:07:24 GMT
Content-Type: application/json
Content-Length: 664
Cache-Control: no-store

{"plc":{"vendor":"Frostline Controls","product":"RLY-104","model":"Frostline RLY-104 Feeder Guard RTU","revision":"2.8.4","application":"Crownspire East Feeder Transfer","common_address":17},"scan":35,"authorized":false,"authorized_ttl":0.0,"last_handoff":"none","last_command":"boot","process":{"main_breaker_closed":true,"tie_breaker_closed":false,"transfer_pump_running":true,"interlock_bypass":false,"feeder_trip":false,"bus_voltage_kv":11.19,"feeder_load_mw":3.68,"sync_angle_deg":12.5,"transformer_temp_c":68.7},"events":["PLC boot: Frostline RLY-104 feeder transfer image 2.8.4 loaded.","TRANSFER INHIBIT: breaker 52-T held open by phase-angle interlock."]}
...
HTTP/1.0 200 OK
Server: FrostlineHMI/2.8 Python/3.12.3
Date: Sun, 07 Jun 2026 09:07:25 GMT
Content-Type: application/json
Content-Length: 212
Cache-Control: no-store

{"vendor":"Frostline Controls","product":"RLY-104","model":"Frostline RLY-104 Feeder Guard RTU","revision":"2.8.4","application":"Crownspire East Feeder Transfer","protocol":"IEC 60870-5-104","comm

### analysis: Step 4 - Triage The Provided Maintenance Capture

The release artifact is local to the challenge package. Useful output The capture is a real live capture from the service, not a synthetic byte dump. Useful output I checked the capture metadata next so I knew how much traffic had to be audited. Useful output The first IEC-104 exchange is a normal STARTDT enablement. In Wireshark, frame 4 is STARTDT act from the client and frame 6 is STARTDT con from the RTU. I used TShark to print the same first IEC-104 frames with packet numbers and endpoints.

```bash
ls -l release/backup.pcap
```

**Expected:** -rw-r--r--@ 1 lean staff 4667 Jun 6 23:10 release/backup.pcap
...
release/backup.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Linux cooked v2, capture length 262144)
23:10:22.713712 gif0 In IP {target_ip}.47504 > {target_ip}.2404: Flags [S], seq 1430301043, win 64240, options [mss 1460,sackOK,TS val 3477294473 ecr 0,nop,wscale 7], length 0
23:10:22.713716 gif0 Out IP {target_ip}.2404 > {target_ip}.47504: Flags [S.], seq 1523358773, ack 1430301044, win 65160, options [mss 1460,sackOK,TS val 4023471426 ecr 3477294473,nop,wscale 7], length 0
23:10:22.713722 gif0 In IP {target_ip}.47504 > {target_ip}.2404: Flags [.], ack 1, win 502, options [nop,nop,TS val 3477294473 ecr 4023471426], length 0
23:10:22.713788 gif0 In IP {target_ip}.47504 > {target_ip}.2404: Flags [P.], seq 1:7, ack 1, win 502, options [nop,nop,TS val 3477294473 ecr 4023471426], length 6
23:10:22.713789 gif0 Out IP {target_ip}.2404 > {target_ip}.47504: Flags [.], ack 7, win 510, options [nop,nop,TS val 4023471426 ecr 3477294473], length 0
23:10:22.722908 gif0 Out IP 172.17.
...
File name: release/backup.pcap
File type: Wireshark/tcpdump/... - pcap
File encapsulation: Linux cooked-mode capture v2

### analysis: Step 4 - Triage The Provided Maintenance Capture (command 2)

The release artifact is local to the challenge package. Useful output The capture is a real live capture from the service, not a synthetic byte dump. Useful output I checked the capture metadata next so I knew how much traffic had to be audited. Useful output The first IEC-104 exchange is a normal STARTDT enablement. In Wireshark, frame 4 is STARTDT act from the client and frame 6 is STARTDT con from the RTU. I used TShark to print the same first IEC-104 frames with packet numbers and endpoints.

```bash
file release/backup.pcap
tcpdump -nn -r release/backup.pcap 2>/dev/null | sed -n '1,12p'
```

**Expected:** -rw-r--r--@ 1 lean staff 4667 Jun 6 23:10 release/backup.pcap
...
release/backup.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Linux cooked v2, capture length 262144)
23:10:22.713712 gif0 In IP {target_ip}.47504 > {target_ip}.2404: Flags [S], seq 1430301043, win 64240, options [mss 1460,sackOK,TS val 3477294473 ecr 0,nop,wscale 7], length 0
23:10:22.713716 gif0 Out IP {target_ip}.2404 > {target_ip}.47504: Flags [S.], seq 1523358773, ack 1430301044, win 65160, options [mss 1460,sackOK,TS val 4023471426 ecr 3477294473,nop,wscale 7], length 0
23:10:22.713722 gif0 In IP {target_ip}.47504 > {target_ip}.2404: Flags [.], ack 1, win 502, options [nop,nop,TS val 3477294473 ecr 4023471426], length 0
23:10:22.713788 gif0 In IP {target_ip}.47504 > {target_ip}.2404: Flags [P.], seq 1:7, ack 1, win 502, options [nop,nop,TS val 3477294473 ecr 4023471426], length 6
23:10:22.713789 gif0 Out IP {target_ip}.2404 > {target_ip}.47504: Flags [.], ack 7, win 510, options [nop,nop,TS val 4023471426 ecr 3477294473], length 0
23:10:22.722908 gif0 Out IP 172.17.
...
File name: release/backup.pcap
File type: Wireshark/tcpdump/... - pcap
File encapsulation: Linux cooked-mode capture v2

### analysis: Step 4 - Triage The Provided Maintenance Capture (command 3)

The release artifact is local to the challenge package. Useful output The capture is a real live capture from the service, not a synthetic byte dump. Useful output I checked the capture metadata next so I knew how much traffic had to be audited. Useful output The first IEC-104 exchange is a normal STARTDT enablement. In Wireshark, frame 4 is STARTDT act from the client and frame 6 is STARTDT con from the RTU. I used TShark to print the same first IEC-104 frames with packet numbers and endpoints.

```bash
capinfos release/backup.pcap
```

**Expected:** -rw-r--r--@ 1 lean staff 4667 Jun 6 23:10 release/backup.pcap
...
release/backup.pcap: pcap capture file, microsecond ts (little-endian) - version 2.4 (Linux cooked v2, capture length 262144)
23:10:22.713712 gif0 In IP {target_ip}.47504 > {target_ip}.2404: Flags [S], seq 1430301043, win 64240, options [mss 1460,sackOK,TS val 3477294473 ecr 0,nop,wscale 7], length 0
23:10:22.713716 gif0 Out IP {target_ip}.2404 > {target_ip}.47504: Flags [S.], seq 1523358773, ack 1430301044, win 65160, options [mss 1460,sackOK,TS val 4023471426 ecr 3477294473,nop,wscale 7], length 0
23:10:22.713722 gif0 In IP {target_ip}.47504 > {target_ip}.2404: Flags [.], ack 1, win 502, options [nop,nop,TS val 3477294473 ecr 4023471426], length 0
23:10:22.713788 gif0 In IP {target_ip}.47504 > {target_ip}.2404: Flags [P.], seq 1:7, ack 1, win 502, options [nop,nop,TS val 3477294473 ecr 4023471426], length 6
23:10:22.713789 gif0 Out IP {target_ip}.2404 > {target_ip}.47504: Flags [.], ack 7, win 510, options [nop,nop,TS val 4023471426 ecr 3477294473], length 0
23:10:22.722908 gif0 Out IP 172.17.
...
File name: release/backup.pcap
File type: Wireshark/tcpdump/... - pcap
File encapsulation: Linux cooked-mode capture v2

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `ics/Crownspire Transfer/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/ics/Crownspire%20Transfer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
