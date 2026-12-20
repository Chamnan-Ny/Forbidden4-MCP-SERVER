# Pyramid Of Pain

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1807DCD0D6DFC5FB`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Pyramid Of Pain.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Pyramid%20Of%20Pain.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

This well-renowned concept is being applied to cybersecurity solutions like Cisco Security, SentinelOne, and SOCRadar to improve the effectiveness of CTI (Cyber Threat Intelligence), threat hunting, and incident response exercises. Understanding the Pyramid of Pain concept as a Threat Hunter, Incident Responder, or SOC Analyst is important. Are you ready to explore what hides inside the Pyramid of Pain?

## Concept

This well-renowned concept is being applied to cybersecurity solutions like Cisco Security, SentinelOne, and SOCRadar to improve the effectiveness of CTI (Cyber Threat Intelligence), threat hunting, and incident response exercises. Understanding the Pyramid of Pain concept as a Threat Hunter, Incident Responder, or SOC Analyst is important. Are you ready to explore what hides inside the Pyramid of Pain?

## Objective

Reproduce the documented solution for Pyramid Of Pain and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Hash Values (Trivial)
- Hash Values (Trivial) (command 2)

## Tools

curl, strings, file, wireshark, tshark, responder

## Phases

### analysis: Hash Values (Trivial)

As per Microsoft, the hash value is a numeric value of a fixed length that uniquely identifies data. A hash value is the result of a hashing algorithm. The following are some of the most common hashing algorithms: MD5 (Message Digest, defined by RFC 1321) - was designed by Ron Rivest in 1992 and is a widely used cryptographic hash function with a 128-bit hash value. MD5 hashes are NOT considered cryptographically secure. In 2011, the IETF published RFC 6151, "Updated Security Considerations for

```bash
curl 'https://api.metadefender.com/v4/ip/{target_ip}' \
    -H 'apikey: <REDACTED_SECRET>'

{"address":"{target_ip}","lookup_results":{"start_time":"2022-12-01T04:03:04.101Z","detected_by":0,"sources":[{"provider":"webroot.com","assessment":"trustworthy","detect_time":"","update_time":"2022-12-01T04:03:04.169Z","status":0},{"provider":"avira.com","assessment":"","detect_time":"","update_time":"2022-12-01T04:03:04.115Z","status":5},{"provider":"reputation.alienvault.com","assessment":"","detect_time":"","update_time":"2022-12-01T04:03:04.139Z","status":5},{"provider":"danger.rulez.sk","assessment":"","detect_time":"","update_time":"2022-12-01T04:03:04.139Z","status":5},{"provider":"feodotracker.abuse.ch","assessment":"","detect_time":"","update_time":"2022-12-01T04:03:04.139Z","status":5},{"provider":"spamhaus.org","assessment":"","detect_time":"","update_time":"2022-12-01T04:03:04.139Z","status":5},{"provider":"isc.sans.edu","assessment":"","detect_time":"","update_time":"2022-12-01T04:03:04.139Z","status":5}]},"geo_info":{}}
```

**Expected:** ┌──(kali㉿kali)-[~]
└─$ curl 'https://api.metadefender.com/v4/hash/63625702e63e333f235b5025078cea1545f29b1ad42b1e46031911321779b6be' \
    -H 'apikey: <REDACTED_SECRET>'
{"scan_result_history_length":8,"malware_family":"cryptor","malware_type":["trojan","ransom","backdoor"],"threat_name":"Trojan/Cryptor!UKA5wFNU","votes":{"up":0,"down":2},"sandbox":false,"file_id":"bzIyMDExMWUxSi1KYXA2Qw","data_id":"bzIyMDExMWUxSi1KYXA2Q3h2WXdtdWdSQjA","sanitized":{"result":"Error","reason":"File is not sanitizable","progress_percentage":100},"process_info":{"post_processing":{"actions_failed":"","actions_ran":"","converted_destination":"","converted_to":"","copy_move_destination":""},"blocked_reason":"Infected","file_type_skipped_scan":false,"profile":"multiscan_sanitize","progress_percentage":100,"result":"Blocked"},"scan_results":{"scan_details":{"AhnLab":{"def_time":"2022-01-12T00:00:00.000Z","scan_result_i":1,"scan_time":320,"threat_found":"Malware/Win32.Generic"},"Antiy":{"def_time"

### analysis: Hash Values (Trivial) (command 2)

As per Microsoft, the hash value is a numeric value of a fixed length that uniquely identifies data. A hash value is the result of a hashing algorithm. The following are some of the most common hashing algorithms: MD5 (Message Digest, defined by RFC 1321) - was designed by Ron Rivest in 1992 and is a widely used cryptographic hash function with a 128-bit hash value. MD5 hashes are NOT considered cryptographically secure. In 2011, the IETF published RFC 6151, "Updated Security Considerations for

Documented artifact:
PS C:\Users\THM\Downloads> Get-FileHash .\OpenVPN_2.5.1_I601_amd64.msi -Algorithm MD5
Algorithm Hash                             Path                                                 
_________ ____                             ____                                                 
MD5       D1A008E3A606F24590A02B853E955CF7 C:\Users\THM\Downloads\OpenVPN_2.5.1_I601_amd64.msi

File Hash (After Modification)

PS C:\Users\THM\Downloads> echo "AppendTheHash" >> .\OpenVPN_2.5.1_I601_amd64.msi
PS C:\Users\THM\Downloads> Get-FileHash .\OpenVPN_2.5.1_I601_amd64.msi -Algorithm MD5
Algorithm Hash                             Path                                                 
_________ ____                             ____                                                 
MD5       9D52B46F5DE41B73418F8E0DACEC5E9F C:\Users\THM\Downloads\OpenVPN_2.5.1_I601_amd64.msi

PS C:\Users\User\Desktop> Get-FileHash .\ospf.txt -Algorithm MD5

Algorithm       Hash

**Expected:** ┌──(kali㉿kali)-[~]
└─$ curl 'https://api.metadefender.com/v4/hash/63625702e63e333f235b5025078cea1545f29b1ad42b1e46031911321779b6be' \
    -H 'apikey: <REDACTED_SECRET>'
{"scan_result_history_length":8,"malware_family":"cryptor","malware_type":["trojan","ransom","backdoor"],"threat_name":"Trojan/Cryptor!UKA5wFNU","votes":{"up":0,"down":2},"sandbox":false,"file_id":"bzIyMDExMWUxSi1KYXA2Qw","data_id":"bzIyMDExMWUxSi1KYXA2Q3h2WXdtdWdSQjA","sanitized":{"result":"Error","reason":"File is not sanitizable","progress_percentage":100},"process_info":{"post_processing":{"actions_failed":"","actions_ran":"","converted_destination":"","converted_to":"","copy_move_destination":""},"blocked_reason":"Infected","file_type_skipped_scan":false,"profile":"multiscan_sanitize","progress_percentage":100,"result":"Blocked"},"scan_results":{"scan_details":{"AhnLab":{"def_time":"2022-01-12T00:00:00.000Z","scan_result_i":1,"scan_time":320,"threat_found":"Malware/Win32.Generic"},"Antiy":{"def_time"

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Pyramid Of Pain.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Pyramid%20Of%20Pain.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
