# D-CTF 2014: Network 200 – The Manager is back

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FA374CF7616E066`
> Repository: ctfs/write-ups-2014
> Original path: d-ctf-2014/network-200/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/network-200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** D CTF 2014
**Difficulty:** 

## Description

After looking at the provided packet capture file in Wireshark for a while, we spot a single POST request (easily visible using the http.request.method == "POST" filter). Right-click on the packet and select _Copy_ → _Bytes_ → _Printable Text Only_ to get its details: There is indeed a login form hosted at http://{target_ip}/ (“house number 22”). Let’s try submitting the same username, nonce, and password as found in the packet capture file: Ah, that would’ve been too easy. Looking more closely at the login page, we find out the password is hashed and XORed with a nonce on the client-side before submitting it as POST data: This means that the password value that was recorded in the packet ca

## Concept

After looking at the provided packet capture file in Wireshark for a while, we spot a single POST request (easily visible using the http.request.method == "POST" filter). Right-click on the packet and select _Copy_ → _Bytes_ → _Printable Text Only_ to get its details: There is indeed a login form hosted at http://{target_ip}/ (“house number 22”). Let’s try submitting the same username, nonce, and password as found in the packet capture file: Ah, that would’ve been too easy. Looking more closely at the login page, we find out the password is hashed and XORed with a nonce on the client-side before submitting it as POST data: This means that the password value that was recorded in the packet ca

## Objective

Reproduce the documented solution for D-CTF 2014: Network 200 – The Manager is back and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl, file, wireshark

## Phases

### analysis: Write-up

After looking at the provided packet capture file in Wireshark for a while, we spot a single POST request (easily visible using the http.request.method == "POST" filter). Right-click on the packet and select _Copy_ → _Bytes_ → _Printable Text Only_ to get its details: There is indeed a login form hosted at http://{target_ip}/ (“house number 22”). Let’s try submitting the same username, nonce, and password as found in the packet capture file: Ah, that would’ve been too easy. Looking more closely

Documented artifact:
E8@@

%RP5gO*M
odLPOST / HTTP/1.1
Host: {target_ip}
Connection: keep-alive
Content-Length: 89
Cache-Control: max-age=0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8
Origin: http://{target_ip}
User-Agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/38.0.2125.101 Safari/537.36
Content-Type: application/x-www-form-urlencoded
Referer: http://{target_ip}/
Accept-Encoding: gzip,deflate
Accept-Language: en-US,en;q=0.8,ro;q=0.6,ru;q=0.4
Cookie: PHPSESSID=7hnoc09he3vtohslep97fdm8o0

user=manager&nonce=7413734ab666ce02cf27c9862c96a8e7&pass=3ecd6317a873b18e7dde351ac094ee3b

**Expected:** reveals that the myxor function is not actually a XOR implementation: A true XOR function would return 0 in both cases (since A ⊕ A = 0 for XOR ciphers).

### analysis: Write-up (command 2)

After looking at the provided packet capture file in Wireshark for a while, we spot a single POST request (easily visible using the http.request.method == "POST" filter). Right-click on the packet and select _Copy_ → _Bytes_ → _Printable Text Only_ to get its details: There is indeed a login form hosted at http://{target_ip}/ (“house number 22”). Let’s try submitting the same username, nonce, and password as found in the packet capture file: Ah, that would’ve been too easy. Looking more closely

```bash
curl --data 'user=manager&nonce=7413734ab666ce02cf27c9862c96a8e7&pass=3ecd6317a873b18e7dde351ac094ee3b' http://{target_ip}/
Invalid nonce.
```

**Expected:** reveals that the myxor function is not actually a XOR implementation: A true XOR function would return 0 in both cases (since A ⊕ A = 0 for XOR ciphers).

### analysis: Write-up (command 3)

After looking at the provided packet capture file in Wireshark for a while, we spot a single POST request (easily visible using the http.request.method == "POST" filter). Right-click on the packet and select _Copy_ → _Bytes_ → _Printable Text Only_ to get its details: There is indeed a login form hosted at http://{target_ip}/ (“house number 22”). Let’s try submitting the same username, nonce, and password as found in the packet capture file: Ah, that would’ve been too easy. Looking more closely

```js
$('.hook-submit').click(function(){
  var h1 = md5($('#pass').val());
  var h2 = $('#nonce').val();
  var xor = myxor(h1, h2);
  $('#hiddenpass').val(xor);
  setTimeout(function() { $('#form').submit(); }, 100);
});
```

**Expected:** reveals that the myxor function is not actually a XOR implementation: A true XOR function would return 0 in both cases (since A ⊕ A = 0 for XOR ciphers).

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `d-ctf-2014/network-200/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/d-ctf-2014/network-200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
