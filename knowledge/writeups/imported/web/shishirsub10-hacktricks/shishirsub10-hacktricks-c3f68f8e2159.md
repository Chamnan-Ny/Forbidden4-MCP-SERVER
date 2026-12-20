# Pentesting VoIP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C7E8B07B1D58EFF7`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-voip/README.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-voip/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

sip.conf -> Contains the password of SIP users. If the Asterisk server is running as root, you could compromise root mysql root user might doesn't have any password. this could be used to create a new mysql user as backdoor FreePBX amportal.conf -> Contains the password of the web panel administrator (FreePBX) FreePBX.conf -> Constains the password of the user FreePBXuser used to access the database this could be used to create a new mysql user as backdoor Elastix Elastix.conf -> Contains several passwords in clear text like mysql root pass, IMAPd pass, web admin pass Several folders will belong to the compromised asterisk user (if not running as root). This user can read the previous files

## Concept

The SIP Digest Leak is a vulnerability that affects a large number of SIP Phones, including both hardware and software IP Phones as well as phone adapters (VoIP to analogue). The vulnerability allows leakage of the Digest authentication response, which is computed from the password. An offline password attack is then possible and can recover most passwords based on the challenge response. Vulnerability scenario from here: 1. An IP Phone (victim) is listening on any port (for example: 5060), accepting phone calls 2. The attacker sends an INVITE to the IP Phone 3. The victim phone starts ringing and someone picks up and hangs up (because no one answers the phone at the other end) 4. When the p

## Objective

sip.conf -> Contains the password of SIP users. If the Asterisk server is running as root, you could compromise root mysql root user might doesn't have any password. this could be used to create a new mysql user as backdoor FreePBX amportal.conf -> Contains the password of the web panel administrator (FreePBX) FreePBX.conf -> Constains the password of the user FreePBXuser used to access the database this could be used to create a new mysql user as backdoor Elastix Elastix.conf -> Contains several passwords in clear text like mysql root pass, IMAPd pass, web admin pass Several folders will belong to the compromised asterisk user (if not running as root). This user can read the previous files

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Response Codes
- Response Codes (command 2)
- Response Codes (command 3)
- Network Enumeration

## Tools

nmap, file, wireshark, tshark, tcpdump

## Phases

### analysis: Response Codes

1xx—Provisional Responses 2xx—Successful Responses 3xx—Redirection Responses 4xx—Client Failure Responses 5xx—Server Failure Responses 6xx—Global Failure Responses

Documented artifact:
100 Trying
180 Ringing
181 Call is Being Forwarded
182 Queued
183 Session Progress
199 Early Dialog Terminated

**Expected:** 200 OK
202 Accepted
204 No Notification

### analysis: Response Codes (command 2)

1xx—Provisional Responses 2xx—Successful Responses 3xx—Redirection Responses 4xx—Client Failure Responses 5xx—Server Failure Responses 6xx—Global Failure Responses

Documented artifact:
300 Multiple Choices
301 Moved Permanently
302 Moved Temporarily
305 Use Proxy
380 Alternative Service

**Expected:** 200 OK
202 Accepted
204 No Notification

### analysis: Response Codes (command 3)

1xx—Provisional Responses 2xx—Successful Responses 3xx—Redirection Responses 4xx—Client Failure Responses 5xx—Server Failure Responses 6xx—Global Failure Responses

Documented artifact:
400 Bad Request
401 Unauthorized
402 Payment Required
403 Forbidden
404 Not Found
405 Method Not Allowed
406 Not Acceptable
407 Proxy Authentication Required
408 Request Timeout
409 Conflict
410 Gone
411 Length Required
412 Conditional Request Failed
413 Request Entity Too Large
414 Request-URI Too Long
415 Unsupported Media Type
416 Unsupported URI Scheme
417 Unknown Resource-Priority
420 Bad Extension
421 Extension Required
422 Session Interval Too Small
423 Interval Too Brief
424 Bad Location Information
425 Bad Alert Message
428 Use Identity Header
429 Provide Referrer Identity
430 Flow Failed
433 Anonymity Disallowed
436 Bad Identity-Info
437 Unsupported Certificate
438 Invalid Identity Header
439 First Hop Lacks Outbound Support
440 Max-Breadth Exceeded
469 Bad Info Package
470 Consent Needed
480 Temporarily Unavailable
481 Call/Transaction Does Not Exist
482 Loop Detected
483 Too Many Hops
484 Address Incomplete
485 Ambiguous
486 Busy Here
487 Request Terminated
488 Not Acceptable Here
489 Bad Event
491 Request Pending
493 Undecipherable
494 Security Agreement Required

**Expected:** 200 OK
202 Accepted
204 No Notification

### enumeration: Network Enumeration

nmap is capable of scanning UDP services, but because of the number of UDP services being scanned, it's very slow and might not be very accurate with this kind of services. svmap from SIPVicious (sudo apt install sipvicious): Will locate SIP services in the indicated network. svmap is easy to block because it uses the User-Agent friendly-scanner, but you could modify the code from /usr/share/sipvicious/sipvicious and change it. SIPPTS scan from sippts: SIPPTS scan is a very fast scanner for SIP

```bash
sudo nmap --script=sip-methods -sU -p 5060 {target_ip}/24
```

**Expected:** sippts scan -i {target_ip}/24 -p all -r 5060-5080 -th 200 -ua Cisco [-m REGISTER]

[!] IP/Network: {target_ip}/24
[!] Port range: 5060-5080
[!] Protocol: UDP, TCP, TLS
[!] Method to scan: REGISTER
[!] Customized User-Agent: Cisco
[!] Used threads: 200
...
auxiliary/scanner/sip/options_tcp normal  No     SIP Endpoint Scanner (TCP)
auxiliary/scanner/sip/options     normal  No     SIP Endpoint Scanner (UDP)

### enumeration: Network Enumeration (command 2)

nmap is capable of scanning UDP services, but because of the number of UDP services being scanned, it's very slow and might not be very accurate with this kind of services. svmap from SIPVicious (sudo apt install sipvicious): Will locate SIP services in the indicated network. svmap is easy to block because it uses the User-Agent friendly-scanner, but you could modify the code from /usr/share/sipvicious/sipvicious and change it. SIPPTS scan from sippts: SIPPTS scan is a very fast scanner for SIP

```bash
# Use --fp to fingerprint the services
svmap {target_ip}/24 -p 5060-5070 [--fp]
```

**Expected:** sippts scan -i {target_ip}/24 -p all -r 5060-5080 -th 200 -ua Cisco [-m REGISTER]

[!] IP/Network: {target_ip}/24
[!] Port range: 5060-5080
[!] Protocol: UDP, TCP, TLS
[!] Method to scan: REGISTER
[!] Customized User-Agent: Cisco
[!] Used threads: 200
...
auxiliary/scanner/sip/options_tcp normal  No     SIP Endpoint Scanner (TCP)
auxiliary/scanner/sip/options     normal  No     SIP Endpoint Scanner (UDP)

### enumeration: Methods Enumeration

It's possible to find which methods are available to use in the PBX using SIPPTS enumerate from sippts

```bash
sippts enumerate -i {target_ip}
```

### analysis: Analysing server responses

It is very important to analyse the headers that a server sends back to us, depending on the type of message and headers that we send. With SIPPTS send from sippts we can send personalised messages, manipulating all the headers, and analyse the response. It is also possible to obtain data if the server uses websockets. With SIPPTS wssend from sippts we can send personalised WS messages.

```bash
sippts send -i {target_ip} -m INVITE -ua Grandstream -fu 200 -fn Bob -fd {target_ip} -tu 201 -fn Alice -td {target_ip} -header "Allow-Events: presence" -sdp
```

### analysis: Analysing server responses (command 2)

It is very important to analyse the headers that a server sends back to us, depending on the type of message and headers that we send. With SIPPTS send from sippts we can send personalised messages, manipulating all the headers, and analyse the response. It is also possible to obtain data if the server uses websockets. With SIPPTS wssend from sippts we can send personalised WS messages.

```bash
sippts wssend -i {target_ip} -r 443 -path /ws
```

### enumeration: Extension Enumeration

Extensions in a PBX (Private Branch Exchange) system refer to the unique internal identifiers assigned to individual phone lines, devices, or users within an organization or business. Extensions make it possible to route calls within the organization efficiently, without the need for individual external phone numbers for each user or device. svwar from SIPVicious (sudo apt install sipvicious): svwar is a free SIP PBX extension line scanner. In concept it works similar to traditional wardialers b

```bash
svwar {target_ip} -p5060 -e100-300 -m REGISTER
```

**Expected:** auxiliary/scanner/sip/enumerator_tcp  normal  No     SIP Username Enumerator (TCP)
auxiliary/scanner/sip/enumerator      normal  No     SIP Username Enumerator (UDP)

### enumeration: Extension Enumeration (command 2)

Extensions in a PBX (Private Branch Exchange) system refer to the unique internal identifiers assigned to individual phone lines, devices, or users within an organization or business. Extensions make it possible to route calls within the organization efficiently, without the need for individual external phone numbers for each user or device. svwar from SIPVicious (sudo apt install sipvicious): svwar is a free SIP PBX extension line scanner. In concept it works similar to traditional wardialers b

```bash
sippts exten -i {target_ip} -r 5060 -e 100-200
```

**Expected:** auxiliary/scanner/sip/enumerator_tcp  normal  No     SIP Username Enumerator (TCP)
auxiliary/scanner/sip/enumerator      normal  No     SIP Username Enumerator (UDP)

### enumeration: Extension Enumeration (command 3)

Extensions in a PBX (Private Branch Exchange) system refer to the unique internal identifiers assigned to individual phone lines, devices, or users within an organization or business. Extensions make it possible to route calls within the organization efficiently, without the need for individual external phone numbers for each user or device. svwar from SIPVicious (sudo apt install sipvicious): svwar is a free SIP PBX extension line scanner. In concept it works similar to traditional wardialers b

```bash
enumiax -d /usr/share/wordlists/metasploit/unix_users.txt {target_ip} # Use dictionary
enumiax -v -m3 -M3 {target_ip}
```

**Expected:** auxiliary/scanner/sip/enumerator_tcp  normal  No     SIP Username Enumerator (TCP)
auxiliary/scanner/sip/enumerator      normal  No     SIP Username Enumerator (UDP)

### exploitation: Password Brute-Force - online

Having discovered the PBX and some extensions/usernames, a Red Team could try to authenticate via the REGISTER method to an extension using a dictionary of common passwords to brute force the authentication. {% hint style="danger" %} Note that a username can be the same as the extension, but this practice may vary depending on the PBX system, its configuration, and the organization's preferences... If the username is not the same as the extension, you will need to figure out the username to brut

```bash
svcrack -u100 -d dictionary.txt udp://{target_ip}:5080 #Crack known username
svcrack -u100 -r1-9999 -z4 {target_ip} #Check username in extensions
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-voip/README.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-voip/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
