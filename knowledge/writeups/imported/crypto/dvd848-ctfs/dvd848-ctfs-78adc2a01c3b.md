# TLS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4DD1CDE1DB8B3C3`
> Repository: Dvd848/CTFs
> Original path: 2024_GoogleCTF_BQ/TLS.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/TLS.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2024 GoogleCTF BQ
**Difficulty:** 

## Description

Let's see if you can crack this Mutual TLS authentication. Use curl in insecure mode with port 1337.

## Concept

Let's see if you can crack this Mutual TLS authentication. Use curl in insecure mode with port 1337.

## Objective

Reproduce the documented solution for TLS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, python, file, wireshark, tshark, openssl

## Phases

### exploitation: Solution

Let's start by trying, as suggested, to connect to the server via curl in insecure mode: We got an alert, i.e. a failure. We can capture the output with WireShark and view it: Since this is a TLS connection, at some point the payload is encrypted and WireShark can't show us the details. But we can instruct curl to save the encryption details to a debug file and use it when inspecting the network capture: Now we can see the alert: Alert (Level: Fatal, Description: Certificate Required). This mean

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/TLS]
└─$ tshark -r capture1.pcapng
    1 0.000000000    {target_ip} → {target_ip}     DNS 90 Standard query 0xe2af A tls.2024-bq.ctfcompetition.com
    2 0.000240994    {target_ip} → {target_ip}     DNS 90 Standard query 0x5da9 AAAA tls.2024-bq.ctfcompetition.com
    3 0.012038664     {target_ip} → {target_ip}    DNS 106 Standard query response 0xe2af A tls.2024-bq.ctfcompetition.com A {target_ip}
    4 0.012038906     {target_ip} → {target_ip}    DNS 90 Standard query response 0x5da9 AAAA tls.2024-bq.ctfcompetition.com
    5 0.012459683    {target_ip} → {target_ip} TCP 74 42062 → 1337 [SYN] Seq=0 Win=64240 Len=0 MSS=1460 SACK_PERM TSval=4081519264 TSecr=0 WS=128
    6 0.071910934 {target_ip} → {target_ip}    TCP 60 1337 → 42062 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0 MSS=1460
    7 0.072027165    {target_ip} → {target_ip} TCP 54 42062 → 1337 [ACK] Seq=1 Ack=1 Win=64240 Len=0
    8 0.074541111    {target_ip} → {target_ip} TLSv1 484 Client Hello (SNI=tls.2024-bq.ctfcompetition.com)
    9 0.082884131 {target_ip} → {target_ip}    TCP 60 1337 → 42062 [ACK] Seq=1 Ack=431 Win=65535 Len=0
   10 0.146425028 {target_ip} → {target_ip}    TLSv1.3 2934 Server Hello, Change Cipher Spec, Application Data, Application Data, Application Data
   11 0.146466949    {target_ip} → {target_ip} TCP 54 42062 → 1337 [ACK] Seq=431 Ack=2881 Win=65535 Len=0
   12 0.146676253    {target_ip} → {target_ip} TLSv1.3 60 Change Cipher Spec
   13 0.146904419 {target_ip} → {target_ip}    TLSv1.3 503 Application Data, Application Data
   14 0.146904501 {target_ip} → {target_ip}    TCP 60 1337 → 42062 [ACK] Seq=3330 Ack=437 Win=65535 Len=0
   15 0.148006266    {target_ip} → {target_ip} TLSv1.3 84 Application Data
   16 0.148058925    {target_ip} → {target_ip} TLSv1.3 112 Application Data
   17 0.148210099 {target_ip} → {target_ip}    TCP 60 1337 → 42062 [ACK] Seq=3330 Ack=525 Win=65535 Len=0
   18 0.148879849    {target_ip} → {target_ip} TLSv1.3 194 Application Data
   19 0.149072471 {target_ip} → {target_ip}    TCP 60 1337 → 42062 [ACK] Seq=3330 Ack=665 Win=65535 Len=0
   20 0.207057539 {target_ip} → {target_ip}    TLSv1.3 78 Application Data
   21 0.207057635 {target_ip} → {target_ip}    TCP 60 1337 → 42062 [FIN, ACK] Seq=3354 Ack=665 Win=65535 Len=0
   22 0.207228565    {target_ip} → {target_ip} TCP 54 42062 → 1337 [FIN, ACK] Seq=665 Ack=3355 Win=65535 Len=0
   23 0.207649744 {target_ip} → {target_ip}    TCP 60 1337 → 42062 [ACK] Seq=3355 Ack=666 Win=65535 Len=0
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/google/TLS]
└─$ curl -k https://tls.2024-bq.ctfcompetition.com:1337
curl: (56) GnuTLS recv error (-12): A TLS fatal alert has been received.
...
┌──(py_ctf_env)─(user@kali3)-[/media/sf_CTFs/google/TLS]
└─$ python3 RsaCtfTool/RsaCtfTool.py -p 89884656743115795386465259539451236680898848947115328636715040578866337902750484598616137708088516025823585994686025863313986846698764657502915661884986403377838628930019378658051512073715573921213766867969662464632717290719130076168131592150888862486113302007173567965244388546763845682906661647228625485857 -q 90235768683518591462193639459527218074183610075814997889202208706127534535183100634972809905974095229351307162357320493981072208174423968712230057957704785088059674213092623486087004417727144362590734101539053643608719856442322673680034296833223264817813700752568111957733325623343615611536918274774558310401 -e 65537 --private --output root_key.pem
['/tmp/tmp06m_ec6o']

Results for /tmp/tmp06m_ec6o:

Private key :
-----BEGIN RSA PRIVATE KEY-----
MIIEoQIBAAKCAQBAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABAQAAA
AgIAAAAAgIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAAAAAAAAAAAAAAAAAAAAAAg
AAAAAAAEAAAA

### exploitation: Solution (command 2)

Let's start by trying, as suggested, to connect to the server via curl in insecure mode: We got an alert, i.e. a failure. We can capture the output with WireShark and view it: Since this is a TLS connection, at some point the payload is encrypted and WireShark can't show us the details. But we can instruct curl to save the encryption details to a debug file and use it when inspecting the network capture: Now we can see the alert: Alert (Level: Fatal, Description: Certificate Required). This mean

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/TLS]
└─$ export SSLKEYLOGFILE=tls_key_curl_1

┌──(user@kali3)-[/media/sf_CTFs/google/TLS]
└─$ curl -k https://tls.2024-bq.ctfcompetition.com:1337
curl: (56) GnuTLS recv error (-12): A TLS fatal alert has been received.

┌──(user@kali3)-[/media/sf_CTFs/google/TLS]
└─$ tshark -r capture2.pcapng -o "tls.keylog_file: tls_key_curl_1"
    1 0.000000000    {target_ip} → {target_ip}     DNS 90 Standard query 0x7587 A tls.2024-bq.ctfcompetition.com
    2 0.000214620    {target_ip} → {target_ip}     DNS 90 Standard query 0xbd84 AAAA tls.2024-bq.ctfcompetition.com
    3 0.012235227     {target_ip} → {target_ip}    DNS 106 Standard query response 0x7587 A tls.2024-bq.ctfcompetition.com A {target_ip}
    4 0.012235527     {target_ip} → {target_ip}    DNS 90 Standard query response 0xbd84 AAAA tls.2024-bq.ctfcompetition.com
    5 0.013136133    {target_ip} → {target_ip} TCP 74 54998 → 1337 [SYN] Seq=0 Win=64240 Len=0 MSS=1460 SACK_PERM TSval=4082214480 TSecr=0 WS=128
    6 0.072946786 {target_ip} → {target_ip}    TCP 60 1337 → 54998 [SYN, ACK] Seq=0 Ack=1 Win=65535 Len=0 MSS=1460
    7 0.073052114    {target_ip} → {target_ip} TCP 54 54998 → 1337 [ACK] Seq=1 Ack=1 Win=64240 Len=0
    8 0.075882547    {target_ip} → {target_ip} TLSv1 484 Client Hello (SNI=tls.2024-bq.ctfcompetition.com)
    9 0.076416489 {target_ip} → {target_ip}    TCP 60 1337 → 54998 [ACK] Seq=1 Ack=431 Win=65535 Len=0
   10 0.146673965 {target_ip} → {target_ip}    TLSv1.3 2934 Server Hello, Change Cipher Spec, Encrypted Extensions, Certificate Request, Certificate
   11 0.146844332    {target_ip} → {target_ip} TCP 54 54998 → 1337 [ACK] Seq=431 Ack=2881 Win=65535 Len=0
   12 0.147922624    {target_ip} → {target_ip} TLSv1.3 60 Change Cipher Spec
   13 0.149376627 {target_ip} → {target_ip}    TLSv1.3 503 Certificate Verify, Finished
   14 0.149377153 {target_ip} → {target_ip}    TCP 60 1337 → 54998 [ACK] Seq=3330 Ack=437 Win=65535 Len=0
   15 0.151246942    {target_ip} → {target_ip} TLSv1.3 84 Certificate
   16 0.151302739    {target_ip} → {target_ip} TLSv1.3 112 Finished
   17 0.154851169 {target_ip} → {target_ip}    TCP 60 1337 → 54998 [ACK] Seq=3330 Ack=525 Win=65535 Len=0
   18 0.159663394    {target_ip} → {target_ip} HTTP2 194 Magic, SETTINGS[0], WINDOW_UPDATE[0], HEADERS[1]: GET /
   19 0.160123672 {target_ip} → {target_ip}    TCP 60 1337 → 54998 [ACK] Seq=3330 Ack=665 Win=65535 Len=0
   20 0.210183155 {target_ip} → {target_ip}    TLSv1.3 78 Alert (Level: Fatal, Description: Certificate Required)
   21 0.210183858 {target_ip} → {target_ip}    TCP 60 1337 → 54998 [FIN, ACK] Seq=3354 Ack=665 Win=65535 Len=0
   22 0.211651815    {target_ip} → {target_ip} TCP 54 54998 → 1337 [FIN, ACK] Seq=665 Ack=3355 Win=65535 Len=0
   23 0.222921416 {target_ip} → {target_ip}    TCP 60 1337 → 54998 [ACK] Seq=3355 Ack=666 Win=65535 Len=0
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/google/TLS]
└─$ curl -k https://tls.2024-bq.ctfcompetition.com:1337
curl: (56) GnuTLS recv error (-12): A TLS fatal alert has been received.
...
┌──(py_ctf_env)─(user@kali3)-[/media/sf_CTFs/google/TLS]
└─$ python3 RsaCtfTool/RsaCtfTool.py -p 89884656743115795386465259539451236680898848947115328636715040578866337902750484598616137708088516025823585994686025863313986846698764657502915661884986403377838628930019378658051512073715573921213766867969662464632717290719130076168131592150888862486113302007173567965244388546763845682906661647228625485857 -q 90235768683518591462193639459527218074183610075814997889202208706127534535183100634972809905974095229351307162357320493981072208174423968712230057957704785088059674213092623486087004417727144362590734101539053643608719856442322673680034296833223264817813700752568111957733325623343615611536918274774558310401 -e 65537 --private --output root_key.pem
['/tmp/tmp06m_ec6o']

Results for /tmp/tmp06m_ec6o:

Private key :
-----BEGIN RSA PRIVATE KEY-----
MIIEoQIBAAKCAQBAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABAQAAA
AgIAAAAAgIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAAAAAAAAAAAAAAAAAAAAAAg
AAAAAAAEAAAA

### exploitation: Solution (command 3)

Let's start by trying, as suggested, to connect to the server via curl in insecure mode: We got an alert, i.e. a failure. We can capture the output with WireShark and view it: Since this is a TLS connection, at some point the payload is encrypted and WireShark can't show us the details. But we can instruct curl to save the encryption details to a debug file and use it when inspecting the network capture: Now we can see the alert: Alert (Level: Fatal, Description: Certificate Required). This mean

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/TLS]
└─$ openssl s_client -showcerts -connect tls.2024-bq.ctfcompetition.com:1337
Connecting to {target_ip}
CONNECTED(00000003)
depth=1 C=US, ST=California, L=Mountain View, O=Google Inc., OU=CTF, CN=ca.crypto-tls.2024-bq.ctfcompetition.com
verify error:num=19:self-signed certificate in certificate chain
verify return:1
depth=1 C=US, ST=California, L=Mountain View, O=Google Inc., OU=CTF, CN=ca.crypto-tls.2024-bq.ctfcompetition.com
verify return:1
depth=0 C=US, ST=California, L=Mountain View, O=Google, OU=CTF, CN=crypto-tls.2024-bq.ctfcompetition.com
verify return:1
---
Certificate chain
 0 s:C=US, ST=California, L=Mountain View, O=Google, OU=CTF, CN=crypto-tls.2024-bq.ctfcompetition.com
   i:C=US, ST=California, L=Mountain View, O=Google Inc., OU=CTF, CN=ca.crypto-tls.2024-bq.ctfcompetition.com
   a:PKEY: rsaEncryption, 4096 (bit); sigalg: RSA-SHA256
   v:NotBefore: Jul 29 12:25:38 2024 GMT; NotAfter: Jul 27 12:25:38 2034 GMT
-----BEGIN CERTIFICATE-----
MIIE7DCCA9SgAwIBAgIUQnzKKh7pg0oNNfE3orKz1cl8jTEwDQYJKoZIhvcNAQEL
BQAwgZExCzAJBgNVBAYTAlVTMRMwEQYDVQQIDApDYWxpZm9ybmlhMRYwFAYDVQQH
DA1Nb3VudGFpbiBWaWV3MRQwEgYDVQQKDAtHb29nbGUgSW5jLjEMMAoGA1UECwwD
Q1RGMTEwLwYDVQQDDChjYS5jcnlwdG8tdGxzLjIwMjQtYnEuY3RmY29tcGV0aXRp
b24uY29tMB4XDTI0MDcyOTEyMjUzOFoXDTM0MDcyNzEyMjUzOFowgYkxCzAJBgNV
BAYTAlVTMRMwEQYDVQQIDApDYWxpZm9ybmlhMRYwFAYDVQQHDA1Nb3VudGFpbiBW
aWV3MQ8wDQYDVQQKDAZHb29nbGUxDDAKBgNVBAsMA0NURjEuMCwGA1UEAwwlY3J5
cHRvLXRscy4yMDI0LWJxLmN0ZmNvbXBldGl0aW9uLmNvbTCCAiIwDQYJKoZIhvcN
AQEBBQADggIPADCCAgoCggIBALZDqF53koRP+RN2E0bSkqAAKxfdhIR1YAt6d1fw
i8cTVbaxPoSPffDKMXd+slp2CeDBe/RG0N5vpB08JmWOM08PLP8PnUrjK3gF+Z9Y
Bt/Ns6f37IG346tDZP1nNngIu3LT5snTZgFVckuKcUpXlkNwkivbbHjv8+iAWJQw
UnJ0upYAP+4QkUNIK+xxcbcPavjuZjIl94T7BTXdzvSke03uOPjGC7XvPU2M+Jvc
J5RolbtMxXIotAYhqc9i4XhkLONQDM0lsTkxp/guzWAMzOyeFkHusQJTGJITUKW7
hklTI6Wi6k+E3MKAyQ+XVoUAVUxVogr8IxzrI4fWBlxwYtU36TbPGVDIF4OgLFx3
HSAD0fueKkCW3By8TQsk96O3yr+9lahNu2V3W3+wUNn22QAo3ZakTb+XabVMrlZV
lPtF+ywuQAuMjwq0KJZUXwa8vWkw4FhTV/uQOqKF5zP8jV+x2mZSvfOMeBC4mtCB
h5Tk8tNe80XVnCasfx+JahvBJ5/CiWW4lTHDS/Ts7iOIxoemGPNuD8AZAAmvTc77
r8+uTf52zlM58xegm+z+YA06A+2Yprld5WFh/k3JSlkuiWZpKutUbHtiC3iiQ5N5
UmzRQrK/CKzy3ZeHuoySjqhRdOpR4fg64qDUcH59pGsTfzsdrNcWLiLLHPDtKnv5
YGATAgMBAAGjQjBAMB0GA1UdDgQWBBS3FX2t04ch/D8ZhjqRQUPirAUDyjAfBgNV
HSMEGDAWgBQuG1YbgYbWYmZvGzJ67tRgIIjlWjANBgkqhkiG9w0BAQsFAAOCAQEA
PilsT3O7aFoHFNbJhIqAFl99bqQqKLoVjD8RUctfHD//ttG/AWq1l2s/krd/FMQt
5GQdN/dQlDxOjrqkxOSLizHCj4rUZDAjX2I2keVmVDG4h3ZhDOsQ+aDTo3JE3S92
Z4lfUT8zIKiuw+2e5GaYpSgAHkroTHwOsWSA7XGXCS/pzX3Wx/pOdon7jeG4LGTm
TUVC7oiQpXWU8wmgIYhX/9+a1b5sLBiAeCYifRSXwRAPnuomYxcIq4CcqcMe7Sr8
8dRIO0J0VoR6S4wVk5lRYvU9e2U0Vli0cqfsnlYmgaioGG5cweh0U7WeWDGmMmzf
pUgrYXlQ8hs181QH9Hhs5w==
-----END CERTIFICATE-----
 1 s:C=US, ST=California, L=Mountain View, O=Google Inc., OU=CTF, CN=ca.crypto-tls.2024-bq.ctfcompetition.com
   i:C=US, ST=California, L=Mountain View, O=Google Inc., OU=CTF, CN=ca.crypto-tls.2024-bq.ctfcompetition.com
   a:PKEY: rsaEncryption, 204
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/google/TLS]
└─$ curl -k https://tls.2024-bq.ctfcompetition.com:1337
curl: (56) GnuTLS recv error (-12): A TLS fatal alert has been received.
...
┌──(py_ctf_env)─(user@kali3)-[/media/sf_CTFs/google/TLS]
└─$ python3 RsaCtfTool/RsaCtfTool.py -p 89884656743115795386465259539451236680898848947115328636715040578866337902750484598616137708088516025823585994686025863313986846698764657502915661884986403377838628930019378658051512073715573921213766867969662464632717290719130076168131592150888862486113302007173567965244388546763845682906661647228625485857 -q 90235768683518591462193639459527218074183610075814997889202208706127534535183100634972809905974095229351307162357320493981072208174423968712230057957704785088059674213092623486087004417727144362590734101539053643608719856442322673680034296833223264817813700752568111957733325623343615611536918274774558310401 -e 65537 --private --output root_key.pem
['/tmp/tmp06m_ec6o']

Results for /tmp/tmp06m_ec6o:

Private key :
-----BEGIN RSA PRIVATE KEY-----
MIIEoQIBAAKCAQBAQAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABAQAAA
AgIAAAAAgIAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAAAAAAAAAAAAAAAAAAAAAAg
AAAAAAAEAAAA

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_GoogleCTF_BQ/TLS.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/TLS.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
