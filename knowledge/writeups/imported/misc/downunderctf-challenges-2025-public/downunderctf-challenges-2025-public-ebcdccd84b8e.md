# fishy website

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8D64F4E00EE64524`
> Repository: downunderctf/Challenges_2025_Public
> Original path: misc/fishy_website/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/misc/fishy_website/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Challenges 2025 Public
**Difficulty:** 

## Description

Fishy Website ============ From the given website, we can infer that it is a phishing website that tries to make the user to run a PowerShell script. The PowerShell script is stored on the /verify/script endpoint. After deobfuscation, we can identify that the PowerShell script will start up a C2 client that uses fake TLS headers to hide communication. C2 communications are also encrypted using RC4 using the key f16ecdc6794c66d102f833c486e7a4358d69bdd21d50f5fbdfecaf0b9e53a4d3. When the C2 client is sending data to the server, it will prepend 0x02,0x04,0x06,0x08 to mark the end of the data. To find the TLS communications, we can find any packets that contains the endpoint of the PowerShell script by using this Wireshark filter. From that filter, we can find the attacker IP of {target_ip}. To decrypt the C2 communications, we need to filter out TLS packets between the attacker IP and the vi

## Concept

Fishy Website ============ From the given website, we can infer that it is a phishing website that tries to make the user to run a PowerShell script. The PowerShell script is stored on the /verify/script endpoint. After deobfuscation, we can identify that the PowerShell script will start up a C2 client that uses fake TLS headers to hide communication. C2 communications are also encrypted using RC4 using the key f16ecdc6794c66d102f833c486e7a4358d69bdd21d50f5fbdfecaf0b9e53a4d3. When the C2 client is sending data to the server, it will prepend 0x02,0x04,0x06,0x08 to mark the end of the data. To find the TLS communications, we can find any packets that contains the endpoint of the PowerShell script by using this Wireshark filter. From that filter, we can find the attacker IP of {target_ip}. To decrypt the C2 communications, we need to filter out TLS packets between the attacker IP and the vi

## Objective

Reproduce the documented solution for fishy website and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file, wireshark, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** _ws.col contains "/verify/script"

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
# decrypt_traffic.py

from pyshark import *
from binascii import unhexlify
from Crypto.Cipher import ARC4

SECRET = b"\xf1n\xcd\xc6yLf\xd1\x02\xf83\xc4\x86\xe7\xa45\x8di\xbd\xd2\x1dP\xf5\xfb\xdf\xec\xaf\x0b\x9eS\xa4\xd3"

packets = FileCapture("../publish/capture.pcapng", display_filter="ip.addr == {target_ip} && tls.app_data")

for packet in packets:
    rc4 = ARC4.new(SECRET)
    packet_bytes = unhexlify(packet.tls.app_data.replace(":", ""))
    if packet.ip.dst == "{target_ip}":
        packet_bytes = packet_bytes[:-4]
    payload = rc4.decrypt(packet_bytes).decode()
    if packet.ip.dst == "{target_ip}":
        print(payload)
    else:
        print(f"> {payload}")
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
❯ python decrypt_traffic.py
> $env:COMPUTERNAME
DESKTOP-PIVSTG0
> $env:USERNAME
jdoe
> [System.Net.Dns]::GetHostByName($env:COMPUTERNAME)
HostName        Aliases AddressList
--------        ------- -----------
DESKTOP-PIVSTG0 {}      {{target_ip}}
> (Get-CimInstance Win32_OperatingSystem).Caption
Microsoft Windows 10 Home
> whoami /priv
PRIVILEGES INFORMATION
----------------------

Privilege Name                Description                          State
============================= ==================================== ========
SeShutdownPrivilege           Shut down the system                 Disabled
SeChangeNotifyPrivilege       Bypass traverse checking             Enabled
SeUndockPrivilege             Remove computer from docking station Disabled
SeIncreaseWorkingSetPrivilege Increase a process working set       Disabled
SeTimeZonePrivilege           Change the time zone                 Disabled
> net session 2>&1 | Out-Null; if ($LASTEXITCODE -eq 0) {"Admin"} else {"Standard User"}
Standard User
> ls $HOME
Directory: C:\Users\jdoe

Mode                 LastWriteTime         Length Name                             
----                 -------------         ------ ----

## Source

- Repository: `downunderctf/Challenges_2025_Public`
- Path: `misc/fishy_website/solve/WRITEUP.md`
- Commit: `f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b`
- URL: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/misc/fishy_website/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
