---
id: challenge-objective-12-microsoft-kc7-6761ba
name: OBJECTIVE 12 - Microsoft KC7
description: Difficulty: ❄️❄️❄️ Direct Link
category: misc
triggers: [objective 12 - microsoft kc7, networking, sans holiday hack challenge 2024, objective, microsoft, kc7]
tools: [file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: beta-j-sans-holiday-hack-challenge-2024-47bf342dbe03
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# OBJECTIVE 12 - Microsoft KC7

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `beta-j-sans-holiday-hack-challenge-2024-47bf342dbe03.json` (`TECH-D0E4312636D9C8F1`)
**Source validation:** `imported`

## When to use

- OBJECTIVE 12 - Microsoft KC7
- networking
- SANS Holiday Hack Challenge 2024

## Steps

### 1. SECTION 1

S1 Q1. Can you find out the name of the Chief Toy Maker? S1Q2. How many emails did Angel Candysalt receive? S1Q3. How many distinct recipients were seen in the email logs from twinkle_frostington@santaworkshopgeeseislands.org? S1Q4. How many distinct websites did Twinkle Frostington visit? S1Q5: How many distinct domains in the PassiveDns records contain the word green? S1Q6: How many distinct URLs did elves with the first name Twinkle visit? Documented artifact: Employees | where role=="Chief Toy Maker"

### 2. SECTION 1 (command 2)

S1 Q1. Can you find out the name of the Chief Toy Maker? S1Q2. How many emails did Angel Candysalt receive? S1Q3. How many distinct recipients were seen in the email logs from twinkle_frostington@santaworkshopgeeseislands.org? S1Q4. How many distinct websites did Twinkle Frostington visit? S1Q5: How many distinct domains in the PassiveDns records contain the word green? S1Q6: How many distinct URLs did elves with the first name Twinkle visit? Documented artifact: Employees | where name=="Angel Candysalt"; Email | where recipient == "angel_candysalt@santaworkshopgeeseislands.org" | count

### 3. SECTION 1 (command 3)

S1 Q1. Can you find out the name of the Chief Toy Maker? S1Q2. How many emails did Angel Candysalt receive? S1Q3. How many distinct recipients were seen in the email logs from twinkle_frostington@santaworkshopgeeseislands.org? S1Q4. How many distinct websites did Twinkle Frostington visit? S1Q5: How many distinct domains in the PassiveDns records contain the word green? S1Q6: How many distinct URLs did elves with the first name Twinkle visit? Documented artifact: Email | where sender has "twinkle_frostington@santaworkshopgeeseislands.org" | distinct recipient | count

### 4. SECTION 2

S2Q1: Who was the sender of the phishing email that set this plan into motion? S2Q2: How many elves from Team Wombley received the phishing email? S2Q3: What was the filename of the document that Team Alabaster distributed in their phishing email? S2Q4: Who was the first person from Team Wombley to click the URL in the phishing email? S2Q5. What was the filename that was created after the .doc was downloaded and executed? Documented artifact: Email | where subject contains "surrender" | distinct sender

### 5. SECTION 2 (command 2)

S2Q1: Who was the sender of the phishing email that set this plan into motion? S2Q2: How many elves from Team Wombley received the phishing email? S2Q3: What was the filename of the document that Team Alabaster distributed in their phishing email? S2Q4: Who was the first person from Team Wombley to click the URL in the phishing email? S2Q5. What was the filename that was created after the .doc was downloaded and executed? Documented artifact: Email | where subject contains "surrender" | distinct recipient | count

### 6. SECTION 2 (command 3)

S2Q1: Who was the sender of the phishing email that set this plan into motion? S2Q2: How many elves from Team Wombley received the phishing email? S2Q3: What was the filename of the document that Team Alabaster distributed in their phishing email? S2Q4: Who was the first person from Team Wombley to click the URL in the phishing email? S2Q5. What was the filename that was created after the .doc was downloaded and executed? Documented artifact: Email | where subject contains "surrender" | distinct link

### 7. SECTION 3

S3Q1. What was the IP address associated with the password spray? S3Q2: How many unique accounts were impacted where there was a successful login from {target_ip}? S3Q3: What service was used to access these accounts/devices? S3Q4: What file was exfiltrated from Alabaster’s laptop? S3Q5: What is the name of the malicious file that was run on Alabaster's laptop? ✅ EncryptEverything.exe Documented artifact: AuthenticationEvents | where result == "Failed Login" | summarize FailedAttempts = count() by username, src_ip, result | where FailedAttempts >= 10 | sort by FailedAttempts desc

### 8. SECTION 3 (command 2)

S3Q1. What was the IP address associated with the password spray? S3Q2: How many unique accounts were impacted where there was a successful login from {target_ip}? S3Q3: What service was used to access these accounts/devices? S3Q4: What file was exfiltrated from Alabaster’s laptop? S3Q5: What is the name of the malicious file that was run on Alabaster's laptop? ✅ EncryptEverything.exe Documented artifact: AuthenticationEvents | where result == "Successful Login" | where src_ip == "{target_ip}" | distinct username | count

### 9. SECTION 3 (command 3)

S3Q1. What was the IP address associated with the password spray? S3Q2: How many unique accounts were impacted where there was a successful login from {target_ip}? S3Q3: What service was used to access these accounts/devices? S3Q4: What file was exfiltrated from Alabaster’s laptop? S3Q5: What is the name of the malicious file that was run on Alabaster's laptop? ✅ EncryptEverything.exe Documented artifact: AuthenticationEvents | where result == "Successful Login" | where src_ip == "{target_ip}" | distinct description

### 10. SECTION 4

S4Q1: What was the timestamp of first phishing email about the breached credentials received by Noel Boetie? S4Q2: When did Noel Boetie click the link to the first file? S4Q3: What was the IP for the domain where the file was hosted? S4Q4: Let’s take a closer look at the authentication events. I wonder if any connection events from {target_ip}. If so, what hostname was accessed? S4Q5: What was the script that was run to obtain credentials? S4Q6: What is the timestamp where Noel executed the fi Documented artifact: Email | where subject contains "breach" | sort by timestamp asc

### 11. SECTION 4 (command 2)

S4Q1: What was the timestamp of first phishing email about the breached credentials received by Noel Boetie? S4Q2: When did Noel Boetie click the link to the first file? S4Q3: What was the IP for the domain where the file was hosted? S4Q4: Let’s take a closer look at the authentication events. I wonder if any connection events from {target_ip}. If so, what hostname was accessed? S4Q5: What was the script that was run to obtain credentials? S4Q6: What is the timestamp where Noel executed the fi Documented artifact: let noel_ip = Employees | where name has "Boetie" | distinct ip_addr; OutboundNetworkEvents | where src_ip in (noel_ip) | sort by timestamp asc | take 1

### 12. SECTION 4 (command 3)

S4Q1: What was the timestamp of first phishing email about the breached credentials received by Noel Boetie? S4Q2: When did Noel Boetie click the link to the first file? S4Q3: What was the IP for the domain where the file was hosted? S4Q4: Let’s take a closer look at the authentication events. I wonder if any connection events from {target_ip}. If so, what hostname was accessed? S4Q5: What was the script that was run to obtain credentials? S4Q6: What is the timestamp where Noel executed the fi Documented artifact: let noel_ip = Employees | where name has "Boetie" | distinct ip_addr; let bad_url = OutboundNetworkEvents | where src_ip in (noel_ip) | order by timestamp asc | take 1 | distinct url | extend bad_domain = parse_url(url).Host | project bad_domain; PassiveDns | where domain in (bad_url) | distinct ip

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
