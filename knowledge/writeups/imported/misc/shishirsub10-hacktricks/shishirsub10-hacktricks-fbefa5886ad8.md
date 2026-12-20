# SIP (Session Initiation Protocol)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-213FE3452ADF9D3B`
> Repository: shishirsub10/hacktricks
> Original path: network-services-pentesting/pentesting-voip/basic-voip-protocols/sip-session-initiation-protocol.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-voip/basic-voip-protocols/sip-session-initiation-protocol.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

SIP (Session Initiation Protocol) is a signaling and call control protocol widely used for establishing, modifying, and terminating multimedia sessions, including voice, video, and instant messaging, over IP networks. Developed by the Internet Engineering Task Force (IETF), SIP is defined in RFC 3261 and has become the de facto standard for VoIP and unified communications. Some key features of SIP include: 1. Text-based Protocol: SIP is a text-based protocol, which makes it human-readable and easier to debug. It is based on a request-response model, similar to HTTP, and uses methods like INVITE, ACK, BYE, and CANCEL for controlling call sessions. 2. Scalability and Flexibility: SIP is highly

## Concept

SIP (Session Initiation Protocol) is a signaling and call control protocol widely used for establishing, modifying, and terminating multimedia sessions, including voice, video, and instant messaging, over IP networks. Developed by the Internet Engineering Task Force (IETF), SIP is defined in RFC 3261 and has become the de facto standard for VoIP and unified communications. Some key features of SIP include: 1. Text-based Protocol: SIP is a text-based protocol, which makes it human-readable and easier to debug. It is based on a request-response model, similar to HTTP, and uses methods like INVITE, ACK, BYE, and CANCEL for controlling call sessions. 2. Scalability and Flexibility: SIP is highly

## Objective

Reproduce the documented solution for SIP (Session Initiation Protocol) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SIP INVITE Example
- SIP REGISTER Example
- SIP REGISTER Example (command 2)
- SIP REGISTER Example (command 3)

## Tools

netcat, python, john

## Phases

### analysis: SIP INVITE Example

Each Param Explained 1. Request-Line: INVITE sip:jdoe@example.com SIP/2.0 - This line indicates the method (INVITE), the request URI (sip:jdoe@example.com), and the SIP version (SIP/2.0). 2. Via: Via: SIP/2.0/UDP pc33.example.com;branch=z9hG4bK776asdhds - The Via header specifies the transport protocol (UDP) and the client's address (pc33.example.com). The "branch" parameter is used for loop detection and transaction matching. 3. Max-Forwards: Max-Forwards: 70 - This header field limits the numb

Documented artifact:
INVITE sip:jdoe@example.com SIP/2.0
Via: SIP/2.0/UDP pc33.example.com;branch=z9hG4bK776asdhds
Max-Forwards: 70
To: John Doe 
From: Jane Smith ;tag=1928301774
Call-ID: a84b4c76e66710
CSeq: 314159 INVITE
Contact: 
User-Agent: ExampleSIPClient/1.0
Allow: INVITE, ACK, CANCEL, OPTIONS, BYE, REFER, NOTIFY, MESSAGE, SUBSCRIBE, INFO
Content-Type: application/sdp
Content-Length: 142

v=0
o=jsmith 2890844526 2890842807 IN IP4 pc33.example.com
s=-
c=IN IP4 pc33.example.com
t=0 0
m=audio 49170 RTP/AVP 0
a=rtpmap:0 PCMU/8000te

### analysis: SIP REGISTER Example

The REGISTER method is used in Session Initiation Protocol (SIP) to allow a user agent (UA), such as a VoIP phone or a softphone, to register its location with a SIP registrar server. This process lets the server know where to route incoming SIP requests destined for the registered user. The registrar server is usually part of a SIP proxy server or a dedicated registration server. Here's a detailed example of the SIP messages involved in a REGISTER authentication process: 1. Initial REGISTER req

Documented artifact:
REGISTER sip:example.com SIP/2.0
Via: SIP/2.0/UDP {target_ip}:5060;branch=z9hG4bK776asdhds
Max-Forwards: 70
From: Alice ;tag=565656
To: Alice 
Call-ID: 1234567890@{target_ip}
CSeq: 1 REGISTER
Contact: ;expires=3600
Expires: 3600
Content-Length: 0

### analysis: SIP REGISTER Example (command 2)

The REGISTER method is used in Session Initiation Protocol (SIP) to allow a user agent (UA), such as a VoIP phone or a softphone, to register its location with a SIP registrar server. This process lets the server know where to route incoming SIP requests destined for the registered user. The registrar server is usually part of a SIP proxy server or a dedicated registration server. Here's a detailed example of the SIP messages involved in a REGISTER authentication process: 1. Initial REGISTER req

Documented artifact:
cssCopy codeSIP/2.0 401 Unauthorized
Via: SIP/2.0/UDP {target_ip}:5060;branch=z9hG4bK776asdhds
From: Alice ;tag=565656
To: Alice ;tag=7878744
Call-ID: 1234567890@{target_ip}
CSeq: 1 REGISTER
WWW-Authenticate: Digest realm="example.com", nonce="abcdefghijk", algorithm=MD5, qop="auth"
Content-Length: 0

### analysis: SIP REGISTER Example (command 3)

The REGISTER method is used in Session Initiation Protocol (SIP) to allow a user agent (UA), such as a VoIP phone or a softphone, to register its location with a SIP registrar server. This process lets the server know where to route incoming SIP requests destined for the registered user. The registrar server is usually part of a SIP proxy server or a dedicated registration server. Here's a detailed example of the SIP messages involved in a REGISTER authentication process: 1. Initial REGISTER req

Documented artifact:
REGISTER sip:example.com SIP/2.0
Via: SIP/2.0/UDP {target_ip}:5060;branch=z9hG4bK776asdhds
Max-Forwards: 70
From: Alice ;tag=565656
To: Alice 
Call-ID: 1234567890@{target_ip}
CSeq: 2 REGISTER
Contact: ;expires=3600
Expires: 3600
Authorization: Digest username="alice", realm="example.com", nonce="abcdefghijk", uri="sip:example.com", response="65a8e2285879283831b664bd8b7f14d4", algorithm=MD5, cnonce="lmnopqrst", qop=auth, nc=00000001
Content-Length: 0

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `network-services-pentesting/pentesting-voip/basic-voip-protocols/sip-session-initiation-protocol.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/network-services-pentesting/pentesting-voip/basic-voip-protocols/sip-session-initiation-protocol.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
