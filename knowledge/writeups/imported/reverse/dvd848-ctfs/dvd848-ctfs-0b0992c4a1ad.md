# CyberTank Telework

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D0A6851F01AD0642`
> Repository: Dvd848/CTFs
> Original path: 2020_Deloitte_CyberTank/CyberTank_Telework.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Deloitte_CyberTank/CyberTank_Telework.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2020 Deloitte CyberTank
**Difficulty:** 

## Description

CyberTank engineers can now work from home! The security team will soon realize shared systems can be hazardous... URL: https://{target_ip}/ - You need to register and then use RDWeb to log in. The flag is in the root directory. Flag format: <REDACTED_FLAG> Visiting the website, we get a form that allows us to sign up to the RDP service and get a username and password: We can then login to an RDWeb service using these credentials. We receive access to: Which is a *.rdp file, used to launce a remote desktop session. Using this file we can launch a remote application locally via the RDP protocol: Once the app launces, we actually get the CyberTank Window Controller application from the reversing c

## Concept

CyberTank engineers can now work from home! The security team will soon realize shared systems can be hazardous... URL: https://{target_ip}/ - You need to register and then use RDWeb to log in. The flag is in the root directory. Flag format: <REDACTED_FLAG> Visiting the website, we get a form that allows us to sign up to the RDP service and get a username and password: We can then login to an RDWeb service using these credentials. We receive access to: Which is a *.rdp file, used to launce a remote desktop session. Using this file we can launch a remote application locally via the RDP protocol: Once the app launces, we actually get the CyberTank Window Controller application from the reversing c

## Objective

Reproduce the documented solution for CyberTank Telework and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Breakout (100 points)
- Breakout (100 points) (command 2)

## Tools

file, dig

## Phases

### analysis: Breakout (100 points)

CyberTank engineers can now work from home! The security team will soon realize shared systems can be hazardous... URL: https://{target_ip}/ - You need to register and then use RDWeb to log in. The flag is in the root directory. Flag format: <REDACTED_FLAG> Visiting the website, we get a form that allows us to sign up to the RDP service and get a username and password: We can then login to an RDWeb service using these credentials. We receive access to: Which is a *.rdp file, used to launce a remote

Documented artifact:
Request remote access
As our valued employee, please request remote access to CyberTank systems here:

Success! Your account has been activated.

Username: CYBERTANK\teleworker54
Password: <REDACTED_SECRET>

**Expected:** remoteapplicationprogram:s:||CyberTankWindowApp
remoteapplicationname:s:CyberTank Window Controller
remoteapplicationcmdline:s:
...
remoteapplicationmode:i:1

### analysis: Breakout (100 points) (command 2)

CyberTank engineers can now work from home! The security team will soon realize shared systems can be hazardous... URL: https://{target_ip}/ - You need to register and then use RDWeb to log in. The flag is in the root directory. Flag format: <REDACTED_FLAG> Visiting the website, we get a form that allows us to sign up to the RDP service and get a username and password: We can then login to an RDWeb service using these credentials. We receive access to: Which is a *.rdp file, used to launce a remote

Documented artifact:
redirectclipboard:i:1
redirectprinters:i:1
redirectcomports:i:0
redirectsmartcards:i:1
devicestoredirect:s:*
drivestoredirect:s:*
redirectdrives:i:1
session bpp:i:32
prompt for credentials on client:i:1
span monitors:i:1
use multimon:i:1
remoteapplicationmode:i:1
server port:i:3389
allow font smoothing:i:1
promptcredentialonce:i:0
videoplaybackmode:i:1
audiocapturemode:i:1
gatewayusagemethod:i:0
gatewayprofileusagemethod:i:1
gatewaycredentialssource:i:0
full address:s:EC2AMAZ-GKADDAA.CYBERTANK.TLV
alternate full address:s:{target_ip}
alternate shell:s:||CyberTankWindowApp
remoteapplicationprogram:s:||CyberTankWindowApp
remoteapplicationname:s:CyberTank Window Controller
remoteapplicationcmdline:s:
workspace id:s:EC2AMAZ-GKADDAA.cybertank.tlv
use redirection server name:i:1
loadbalanceinfo:s:tsv://MS Terminal Services Plugin.1.CyberTankApps

**Expected:** remoteapplicationprogram:s:||CyberTankWindowApp
remoteapplicationname:s:CyberTank Window Controller
remoteapplicationcmdline:s:
...
remoteapplicationmode:i:1

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Deloitte_CyberTank/CyberTank_Telework.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Deloitte_CyberTank/CyberTank_Telework.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
