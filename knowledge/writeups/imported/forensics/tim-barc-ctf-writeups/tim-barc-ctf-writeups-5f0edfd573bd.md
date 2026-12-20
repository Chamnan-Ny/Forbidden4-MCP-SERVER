# cyber defenders nuke the browser lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6FDEB1A4DFDF566`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_nuke_the_browser_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_nuke_the_browser_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

NukeTheBrowser Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Hard Tools Used: Wireshark, Zui, VirusTotal, scdbg Summary: This lab involves investigating a typical drive-by download attack whereby a user visits a malicious or compromised site that redirects them to another site hosting malware. In this instance the users were redirected to a site hosting malware that attempts to exploit CVE- 2005-2127. You are tasked with analysing a provided PCAP using the tools of your choosing, I primarily used Wireshark and Zui, although you can use things like apackets, NetworkMiner, and more to achieve the same goal. Scenario: A network trace with attack data is provided. Please note that the IP address of the victim has been changed to hide the true location. As a soc analyst, analyze the artifacts and answer the questions. Multiple systems were targeted. Provide the IP addre

## Concept

NukeTheBrowser Lab Platform: CyberDefenders Category: Network Forensics Difficulty: Hard Tools Used: Wireshark, Zui, VirusTotal, scdbg Summary: This lab involves investigating a typical drive-by download attack whereby a user visits a malicious or compromised site that redirects them to another site hosting malware. In this instance the users were redirected to a site hosting malware that attempts to exploit CVE- 2005-2127. You are tasked with analysing a provided PCAP using the tools of your choosing, I primarily used Wireshark and Zui, although you can use things like apackets, NetworkMiner, and more to achieve the same goal. Scenario: A network trace with attack data is provided. Please note that the IP address of the victim has been changed to hide the true location. As a soc analyst, analyze the artifacts and answer the questions. Multiple systems were targeted. Provide the IP addre

## Objective

Reproduce the documented solution for cyber defenders nuke the browser lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:
- CVE-2005-2127:
- CVE-2005-2127: (command 2)

## Tools

python, file, wireshark

## Phases

### analysis: TLDR:

Filter for HTTP requests directed to show.php, focus on the host that has requested this file multiple times. If we filter for requests that point to show.php: • We can see that five total requests were made from 4 unique hosts: Given the question, we should focus on {target_ip} as it requests the show.php file multiple times. What stands out is how the “s” parameter in the request is the same, this likely serves as some sort of user identification: Using the following display filter: • we can see

**Expected:** http.request.uri contains "show.php"
...
ip.addr=={target_ip} && http && ip.addr=={target_ip}

### analysis: CVE-2005-2127:

Answer: CVE-2005-2127 What is the name of the executable being served via 'http://sploitme.com.cn/fg/load.php?e=8' ? Using the following display filter: • We can see a request with the parameter s=84c090bd86: If you follow the HTTP stream, we can see a very interesting response: This appears to be a decryption routine. I then used ChatGPT to generate me a script that decrypts this string: If you open the output, we can see a script that is used to exploit the CVE discovered earlier. We can also

```python
import base64
```

**Expected:** ip.addr=={target_ip} && http
...
"""
...
Decode data obfuscated by the CRYPT.obfuscate() JavaScript function.
...
Steps:
...
1. Split the input into 3-digit groups.
...
2. Subtract the ASCII code of the corresponding character in the signature (cycled).
...
3. Convert those bytes into a Base64 string.
...
4. Base64-decode and UTF-8-decode the result.
...
"""
...
# Clean input: keep only digits
...
encoded = ''.join(ch for ch in encoded if ch.isdigit())
...
out_chars = []
...
sig_len = len(signature)
...
# Step 1–2: reconstruct Base64 characters
...
for z, i in enumerate(range(0, len(encoded), 3)):
...
chunk = encoded[i:i+3]
...
if len(chunk) """
...
print(decrypt_crypt_obfuscation(data))
...
_path=="files" "78873f7

### analysis: CVE-2005-2127: (command 2)

Answer: CVE-2005-2127 What is the name of the executable being served via 'http://sploitme.com.cn/fg/load.php?e=8' ? Using the following display filter: • We can see a request with the parameter s=84c090bd86: If you follow the HTTP stream, we can see a very interesting response: This appears to be a decryption routine. I then used ChatGPT to generate me a script that decrypts this string: If you open the output, we can see a script that is used to exploit the CVE discovered earlier. We can also

```python
def decrypt_crypt_obfuscation(encoded: str, signature="CGerjg56R") -> str:
```

**Expected:** ip.addr=={target_ip} && http
...
"""
...
Decode data obfuscated by the CRYPT.obfuscate() JavaScript function.
...
Steps:
...
1. Split the input into 3-digit groups.
...
2. Subtract the ASCII code of the corresponding character in the signature (cycled).
...
3. Convert those bytes into a Base64 string.
...
4. Base64-decode and UTF-8-decode the result.
...
"""
...
# Clean input: keep only digits
...
encoded = ''.join(ch for ch in encoded if ch.isdigit())
...
out_chars = []
...
sig_len = len(signature)
...
# Step 1–2: reconstruct Base64 characters
...
for z, i in enumerate(range(0, len(encoded), 3)):
...
chunk = encoded[i:i+3]
...
if len(chunk) """
...
print(decrypt_crypt_obfuscation(data))
...
_path=="files" "78873f7

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_nuke_the_browser_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_nuke_the_browser_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
