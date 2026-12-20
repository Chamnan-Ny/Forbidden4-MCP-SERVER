# Synopsis (!)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FA97EF6F461B5DF7`
> Repository: hackthebox/business-ctf-2025
> Original path: hardware/VolnatekMotors/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/hardware/VolnatekMotors/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Volnatek Motors 12th Apr 2025 Prepared By: 0xSn4k3000 Challenge Author(s): 0xSn4k3000 Difficulty: hard

## Concept

Volnatek Motors 12th Apr 2025 Prepared By: 0xSn4k3000 Challenge Author(s): 0xSn4k3000 Difficulty: hard

## Objective

Reproduce the documented solution for Synopsis (!) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Knowledge of automotive protocols (ISO-TP and UDS)
- Understanding of ECU diagnostic services and sessions
- Socket programming and binary data manipulation
- Brute-force attack methodologies
- Ability to parse and interpret binary responses
- Basic cryptographic concepts (seed-key authentication)
- Memory dumping and analysis techniques

## Tools

netcat, python, file

## Phases

### analysis: Step 1: Connect to the server

Start by connecting to the server with nc and send some junk data and nothing is back. Now, if you search the ISO-TP on Google, you can find out that ISO-TP is an automotive protocol used as a “transport layer”. The Wiki page describe the protocol frames and flow. Most important: there are 4 frames type, the first nibble is the frame type.

```bash
nc 0 8888
aaaaaaa
```

### analysis: Common UDS Services

The Tester Present is the ping request for an ECU which is a 1 byte request: 0x3E. This request must be put into a Single Frame, because the ISO-TP is the transport protocol: 0x01 0x3e (Single Frame, size 1, data 0x3E) Using a basic nc connection along with echo, we successfully received a response from the UDS server. Now, let’s move forward and implement the same functionality using Python by crafting a script to send a Tester Present diagnostic request. Below is a simple Python script that co

```bash
echo -ne '\x01\x3e' | nc IP PORT
~
```

**Expected:** Output: This confirms that the server correctly acknowledged the Tester Present request with a positive response (0x7E), ensuring the session remains active.

### analysis: Common UDS Services (command 2)

The Tester Present is the ping request for an ECU which is a 1 byte request: 0x3E. This request must be put into a Single Frame, because the ISO-TP is the transport protocol: 0x01 0x3e (Single Frame, size 1, data 0x3E) Using a basic nc connection along with echo, we successfully received a response from the UDS server. Now, let’s move forward and implement the same functionality using Python by crafting a script to send a Tester Present diagnostic request. Below is a simple Python script that co

```python
#!/usr/bin/python3

import socket
import logging

HOST, PORT = "127.0.0.1", 8888

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((HOST, PORT))

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s')
logger = logging.getLogger('UDS-Client')

def TesterPresent(sock):
    logger.info("Sending a hearbeat: TesterPresent service")

    payload = bytearray([0x1, 0x3E])
    logger.info(f"Sending payload: {' '.join(map(lambda x: f'{x:02x}', payload))}")
    sock.send(payload)

    response = bytearray(sock.recv(8))
    status = "positive" if response[1] == 0x7E else "negative"
    logger.info(f"Response: {' '.join(map(lambda x: f'{x:02x}', response))} ({status})")

TesterPresent(sock)

sock.close()
```

**Expected:** Output: This confirms that the server correctly acknowledged the Tester Present request with a positive response (0x7E), ensuring the session remains active.

### analysis: Common UDS Services (command 3)

The Tester Present is the ping request for an ECU which is a 1 byte request: 0x3E. This request must be put into a Single Frame, because the ISO-TP is the transport protocol: 0x01 0x3e (Single Frame, size 1, data 0x3E) Using a basic nc connection along with echo, we successfully received a response from the UDS server. Now, let’s move forward and implement the same functionality using Python by crafting a script to send a Tester Present diagnostic request. Below is a simple Python script that co

```bash
INFO - Sending a hearbeat: TesterPresent service
INFO - Sending payload: 01 3e
INFO - Response: 01 7e (positive)
```

**Expected:** Output: This confirms that the server correctly acknowledged the Tester Present request with a positive response (0x7E), ensuring the session remains active.

### analysis: 0x23: Read Memory By Address Service

One of the services that can help us is service 0x23, Read memory by address services allow the diagnostic tool to read the information from a certain region of the memory in ECU. The client requests information from the ECU by providing the starting memory address and the size of the memory to be read. Frame format: Let’s craft a simple UDS frame to read 1 byte from memory address 0x1000 using the ReadMemoryByAddress service (SID 0x23). SID: will be 0x23 Format Identifier: ALFI = 0xXY (0x22) X

Documented artifact:
+--------+----------------------+-----------------+------------------+
|  SID   | Format Identifier    | Memory Address  | Memory Size      |
|(1Byte) | (1Byte)              | (2Bytes)        | (2Bytes)         |
+--------+----------------------+-----------------+------------------+

### analysis: 0x23: Read Memory By Address Service (command 2)

One of the services that can help us is service 0x23, Read memory by address services allow the diagnostic tool to read the information from a certain region of the memory in ECU. The client requests information from the ECU by providing the starting memory address and the size of the memory to be read. Frame format: Let’s craft a simple UDS frame to read 1 byte from memory address 0x1000 using the ReadMemoryByAddress service (SID 0x23). SID: will be 0x23 Format Identifier: ALFI = 0xXY (0x22) X

```python
payload = bytearray([0x6, 0x23, 0x22, 0x10, 0x00, 0x00, 0x01])
logger.info(f"Sending payload: {' '.join(map(lambda x: f'{x:02x}', payload))}")
sock.send(payload)

response = bytearray(sock.recv(8))
logger.info(f"Response: {' '.join(map(lambda x: f'{x:02x}', response))}")
```

### analysis: 0x23: Read Memory By Address Service (command 3)

One of the services that can help us is service 0x23, Read memory by address services allow the diagnostic tool to read the information from a certain region of the memory in ECU. The client requests information from the ECU by providing the starting memory address and the size of the memory to be read. Frame format: Let’s craft a simple UDS frame to read 1 byte from memory address 0x1000 using the ReadMemoryByAddress service (SID 0x23). SID: will be 0x23 Format Identifier: ALFI = 0xXY (0x22) X

```bash
INFO - Sending payload: 06 23 22 10 00 00 01
INFO - Response: 03 7f 23 7f
```

### analysis: Step 3: Change our client session

UDS offers access levels called "sessions". Different sessions usually offer different levels of access to services and/or sub-functions. During normal use (on start), the session should be 0x01 Default Session. We can switch between diagnostic sessions using service 0x10, known as Diagnostic Session Control. Frame format: By default, four standard sessions are defined: 0x01 Default Session which typically has the lowest level of access to services and/or sub-functions. This will usually allow 0

Documented artifact:
+--------+----------------------+
|  SID   | Session ID           |
| (0x10) | (1Byte)              |
+--------+----------------------+

**Expected:** INFO - Sending payload: 02 10 03
INFO - Response: 03 7f 10 12

### analysis: Step 3: Change our client session (command 2)

UDS offers access levels called "sessions". Different sessions usually offer different levels of access to services and/or sub-functions. During normal use (on start), the session should be 0x01 Default Session. We can switch between diagnostic sessions using service 0x10, known as Diagnostic Session Control. Frame format: By default, four standard sessions are defined: 0x01 Default Session which typically has the lowest level of access to services and/or sub-functions. This will usually allow 0

```bash
INFO - Sending payload: 02 10 02
INFO - Response: 02 50 02
```

**Expected:** INFO - Sending payload: 02 10 03
INFO - Response: 03 7f 10 12

### analysis: Step 4: Identify session capabilities

In UDS, sessions are used to manage and control access to specific diagnostic services. Let’s now explore which functions are available in our current session — the Programming Session. Service IDs (SIDs) in UDS typically range from 0x10 to 0x3E by default. However, OEMs can extend or modify this range to implement additional proprietary services. To discover which SIDs are available on a specific ECU, we can scan through a wider range—for example, from 0x10 up to 0x90. If we send a request with

```bash
INFO - Sending payload: 01 80
```

### analysis: Step 4: Identify session capabilities (command 2)

In UDS, sessions are used to manage and control access to specific diagnostic services. Let’s now explore which functions are available in our current session — the Programming Session. Service IDs (SIDs) in UDS typically range from 0x10 to 0x3E by default. However, OEMs can extend or modify this range to implement additional proprietary services. To discover which SIDs are available on a specific ECU, we can scan through a wider range—for example, from 0x10 up to 0x90. If we send a request with

```bash
INFO - Sending payload: 01 29
INFO - Response: 03 7f 29 11
```

### exploitation: Brute-Force services

After running the script, we receive a list of available UDS services detected on the ECU These correspond to the following service IDs:

```python
sock.settimeout(5.0)
sids = []
for i in range(0x10 , 0x90):
    payload = bytearray([0x1, i])
    logger.info(f"Sending payload: {' '.join(map(lambda x: f'{x:02x}', payload))}")
    sock.send(payload)
    try:
        response = bytearray(sock.recv(8))
        if response:
            logger.info(f"Response: {' '.join(map(lambda x: f'{x:02x}', response))}")
            if response[3] != 0x11:
                sids.append(i)
    except:
        logger.info("Response: Timeout")

logger.info(f"Available Services: {sids}")
sock.settimeout(15.0)
```

**Expected:** 0x10 – Diagnostic Session Control
0x22 – Read Data By Identifier
0x23 – Read Memory By Address
0x27 – Security Access

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `hardware/VolnatekMotors/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/hardware/VolnatekMotors/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
