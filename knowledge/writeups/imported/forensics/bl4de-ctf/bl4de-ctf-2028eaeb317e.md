# In Recorded Conversation (Forensic, 25pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49C29CFAA9D110F7`
> Repository: bl4de/ctf
> Original path: 2016/Google_CTF_2016/In_Recorded_Conversation_Forensic_25/README.md
> Source: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2016/Google_CTF_2016/In_Recorded_Conversation_Forensic_25/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** 2016
**Difficulty:** 

## Description

We get _pcap_ (irc.pcap) file with some IRC conversation. Quick "Follow the stream" reveals this fragment: And we can simply collect fragments of the flag:

## Concept

We get _pcap_ (irc.pcap) file with some IRC conversation. Quick "Follow the stream" reveals this fragment: And we can simply collect fragments of the flag:

## Objective

Reproduce the documented solution for In Recorded Conversation (Forensic, 25pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

file

## Phases

### exploitation: Solution

We get _pcap_ (irc.pcap) file with some IRC conversation. Quick "Follow the stream" reveals this fragment: And we can simply collect fragments of the flag:

Documented artifact:
:andrewg!~poppopret@agriffiths.c.gctf-2015-admins.google.com.internal PRIVMSG #ctf :<REDACTED_FLAG>
PING irc.capturetheflag.withgoogle.com
:irc.capturetheflag.withgoogle.com PONG irc.capturetheflag.withgoogle.com :irc.capturetheflag.withgoogle.com
:itsl0wk3y!~poppopret@itsl0wk3y.c.gctf-2015-admins.google.com.internal PRIVMSG #ctf :some_
PRIVMSG #ctf :leaks_
:andrewg!~poppopret@agriffiths.c.gctf-2015-admins.google.com.internal PRIVMSG #ctf :are_
PRIVMSG #ctf :good_
:itsl0wk3y!~poppopret@itsl0wk3y.c.gctf-2015-admins.google.com.internal PRIVMSG #ctf :leaks_
:andrewg!~poppopret@agriffiths.c.gctf-2015-admins.google.com.internal PRIVMSG #ctf :}
PING irc.capturetheflag.withgoogle.com

### exploitation: Solution (command 2)

We get _pcap_ (irc.pcap) file with some IRC conversation. Quick "Follow the stream" reveals this fragment: And we can simply collect fragments of the flag:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `bl4de/ctf`
- Path: `2016/Google_CTF_2016/In_Recorded_Conversation_Forensic_25/README.md`
- Commit: `7e48b1a697a898ac7a1e6856a91041afa529a8be`
- URL: https://github.com/bl4de/ctf/blob/7e48b1a697a898ac7a1e6856a91041afa529a8be/2016/Google_CTF_2016/In_Recorded_Conversation_Forensic_25/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
