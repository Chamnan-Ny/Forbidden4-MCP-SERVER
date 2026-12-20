# Hack.lu CTF 2014: Wanted: Translator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-382B0FE436A7B39B`
> Repository: ctfs/write-ups-2014
> Original path: hack-lu-ctf-2014/wanted-translator/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/wanted-translator/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hack Lu CTF 2014
**Difficulty:** 

## Description

In general, these challenges could be solved by connecting to wildwildweb.fluxfingers.net or {target_ip} using the correct ports, and then messing around with the protocol commands a little bit.

## Concept

In general, these challenges could be solved by connecting to wildwildweb.fluxfingers.net or {target_ip} using the correct ports, and then messing around with the protocol commands a little bit.

## Objective

Reproduce the documented solution for Hack.lu CTF 2014: Wanted: Translator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
telnet wildwildweb.fluxfingers.net 25
T: Trying {target_ip}...
T: Connected to wildwildweb.fluxfingers.net.
T: Escape character is '^]'.
S: 220 protocols FluxSMTPd (send a mail to our team's mail address)
C: HELO fluxmail
S: 250 protocols
C: MAIL FROM: 
S: 250 OK
C: RCPT TO:
S: 250 OK
C: DATA
S: 354 End data with .
C: from: my-name@example.com
C: subject: Can haz flag?
C:
C: Can haz flag?
C: .
S: 200 <REDACTED_FLAG>
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
telnet wildwildweb.fluxfingers.net 70
Trying {target_ip}...
Connected to wildwildweb.fluxfingers.net.
Escape character is '^]'.

0flag.txt 0 wildwildweb.fluxfingers.net 70
.
Connection closed by foreign host.

telnet wildwildweb.fluxfingers.net 70
Trying {target_ip}...
Connected to wildwildweb.fluxfingers.net.
Escape character is '^]'.
0
<REDACTED_FLAG>
Connection closed by foreign host.
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
telnet {target_ip} 110
Trying {target_ip}...
Connected to {target_ip}.
Escape character is '^]'.
+OK POP3 server ready (USER: flux, PASS: flux)
USER flux
+OK
PASS flux
+OK howdy
LIST
+OK 3 messages (57 octets)
0d 9
1d 39
2d 9
.
RETR 1
+OK 39 octets

Message 2 <REDACTED_FLAG>
.
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
telnet {target_ip} 79
Trying {target_ip}...
Connected to {target_ip}.
Escape character is '^]'.
r00t
Login name: r00t  In real life: r00t McR00ty
Office: Luxembourg  Home phone: foo-1337
Directory: /r00t  Shell: /bin/1337shell
Plan: <REDACTED_FLAG>
Connection closed by foreign host.
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
tftp {target_ip}
tftp> get FLAG
Received 1230 bytes in 0.1 seconds
tftp> ^D

cat FLAG
EXT. A JAIL IN MEXICO - DAY

It's an early Friday morning and a patrol car drives up an
unpaved road and parks next to a gutted police car on cinder
blocks. The camera pans with the OFFICER as he exits his car
and walks up to a ramp leading to the babay blue JAIL HOUSE.
He is carrying a greasy bag of fast food.

INT. JAIL LOBBY - DAY

The Officer enters the lobby, tosses the bag of food to his
PARTNER who is sitting at a desk. He grabs a tin cup and
walks over to barred entrance to Block A. Twenty or so
CRIMINALS, from drunks to drug dealers are sleeping
peacefully in their cell on Block A. The Officer rattles the
tin cup between the entrance bar.

INT. JAIL CELLS - DAY

The inmates stir, rubbing their dirty faces and trying to sit
up. The camera dollies slowly down the narrow hallway of the
block which has three cells: Two small ones side by side, and
one bigger cell that faces the block entrance. The sound of
scribbling and business dealing can be heard from inside the
cell. It is AZUL jottin ginto a business ledger while
chatting on his cellular phone. His cell is equipped with a
small desk and a refridgerator. He hangs up the phone and
continues writing.

<REDACTED_FLAG>
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
telnet {target_ip} 6667
Trying {target_ip}...
Connected to {target_ip}.
Escape character is '^]'.
nick x
user a a a a
:wildwildweb.fluxfingers.net 001 x :Hi, welcome to IRC
:wildwildweb.fluxfingers.net 002 x :Your host is wildwildweb.fluxfingers.net
:wildwildweb.fluxfingers.net 251 x :3 clients connected right now
:wildwildweb.fluxfingers.net 422 x :MOTD not set
list
:wildwildweb.fluxfingers.net 322 x #flagchannel 1 :Obtain the flag here
:wildwildweb.fluxfingers.net 323 x :End of LIST
JOIN #flagchannel
:x!a@127.0.0.1 JOIN #flagchannel
:wildwildweb.fluxfingers.net 331 x #flagchannel :Obtain the flag here
:wildwildweb.fluxfingers.net 353 x = #flagchannel :x flagbot
:wildwildweb.fluxfingers.net 366 x #flagchannel :End of NAMES list
:flagbot!flagbot@127.0.0.1 PRIVMSG x :The flag is <REDACTED_FLAG>
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hack-lu-ctf-2014/wanted-translator/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hack-lu-ctf-2014/wanted-translator/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
