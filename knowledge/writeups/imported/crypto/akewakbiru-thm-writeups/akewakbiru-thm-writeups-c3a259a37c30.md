# valleype

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5607F0E40D83156`
> Repository: AkewakBiru/THM-writeups
> Original path: valleype/writeup.md
> Source: https://github.com/AkewakBiru/THM-writeups/blob/365a705f400cc1ad42f549767e927aa8839f2eee/valleype/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `hash_cracking`
**Platform:** Unknown
**Difficulty:** 

## Description

nmap scan shows 3 open ports 22 (ssh), 80 (http), and 37370(ftp) Enumerating port 80 with gobuster gives some directories Interesting one is /static folder containing images and a note file showing a hidden auth page at "/dev1243224123123" path Inside the directory is a login form and when viewing the source code, a javascript code is used to validate the login which was unprotected and contained plaintext login credentials. Entering the correct login credentials redirects to a .txt file which contains hints of the ftp login credentials. The same credential was used for ftp login Follow the TCP stream to view plaintext information that can be used as a hint. The 3rd (siemHTTP2.pcapng) file contained passwords that are used for SSHing to the machine. The user.txt file is found in the HOME DIR of valleyDev. going 1 directory back, there is an executable file which contains some logic which

## Concept

nmap scan shows 3 open ports 22 (ssh), 80 (http), and 37370(ftp) Enumerating port 80 with gobuster gives some directories Interesting one is /static folder containing images and a note file showing a hidden auth page at "/dev1243224123123" path Inside the directory is a login form and when viewing the source code, a javascript code is used to validate the login which was unprotected and contained plaintext login credentials. Entering the correct login credentials redirects to a .txt file which contains hints of the ftp login credentials. The same credential was used for ftp login Follow the TCP stream to view plaintext information that can be used as a hint. The 3rd (siemHTTP2.pcapng) file contained passwords that are used for SSHing to the machine. The user.txt file is found in the HOME DIR of valleyDev. going 1 directory back, there is an executable file which contains some logic which

## Objective

Reproduce the documented solution for valleype and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

nmap, gobuster, netcat, python, strings, file, wireshark, john

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
loginButton.addEventListener("click", (e) => {
    e.preventDefault();
    const username = loginForm.username.value;
    const password = <REDACTED_SECRET>;

    if (username === "siemDev" && password === "california") {
        window.location.href = "/dev1243224123123/devNotes37370.txt";
    } else {
        loginErrorMsg.style.opacity = 1;
    }
})
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
ftp $ip 37370
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
get siemFTP.pcapng # gets the pcap file
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
wireshark siemFTP.pcapng &
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
ssh valleyDev@$ip # SSHs to the machine
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
strings executable # shows the printable information of the executable
```

## Source

- Repository: `AkewakBiru/THM-writeups`
- Path: `valleype/writeup.md`
- Commit: `365a705f400cc1ad42f549767e927aa8839f2eee`
- URL: https://github.com/AkewakBiru/THM-writeups/blob/365a705f400cc1ad42f549767e927aa8839f2eee/valleype/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
