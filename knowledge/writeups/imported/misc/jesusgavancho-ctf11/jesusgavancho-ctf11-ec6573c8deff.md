# Nmap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-320774FEAD8402DC`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Medium/Environment/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/Environment/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** 

## Description

This machine, as its name suggests, is related to the environment. For user shell, exploit App::environment() == "preprod" to passby the authentication. Then upload the web shell to get the reverse shell as www-data Enumerating the file system, decrypte the message to get the valid credit of user hish For root shell, by changing the /usr/bin/systeminfo environment variable, use sudo to elevate privileges.

## Concept

This machine, as its name suggests, is related to the environment. For user shell, exploit App::environment() == "preprod" to passby the authentication. Then upload the web shell to get the reverse shell as www-data Enumerating the file system, decrypte the message to get the valid credit of user hish For root shell, by changing the /usr/bin/systeminfo environment variable, use sudo to elevate privileges.

## Objective

Reproduce the documented solution for Nmap and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

nmap, burpsuite, netcat, python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ┌──(wither㉿localhost)-[~/Templates/htb-labs/Environment]
└─$ nmap -sC -sV -Pn {target_ip} -oN ./nmap.txt
Starting Nmap 7.95 ( https://nmap.org ) at 2025-07-13 01:37 AEST
Nmap scan report for {target_ip}
Host is up (0.31s latency).
Not shown: 998 closed tcp ports (reset)
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 9.2p1 Debian 2+deb12u5 (protocol 2.0)
| ssh-hostkey: 
|   256 5c:02:33:95:ef:44:e2:80:cd:3a:96:02:23:f1:92:64 (ECDSA)
|_  256 1f:3d:c2:19:55:28:a1:77:59:51:48:10:c4:4b:74:ab (ED25519)
80/tcp open  http    nginx 1.22.1
|_http-server-header: nginx/1.22.1
|_http-title: Did not follow redirect to http://environment.htb
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 19.57 seconds

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ┌──(wither㉿localhost)-[~/Templates/htb-labs/Environment]
└─$ dirsearch -u http://environment.htb                                                    
/usr/lib/python3/dist-packages/dirsearch/dirsearch.py:23: DeprecationWarning: pkg_resources is deprecated as an API. See https://setuptools.pypa.io/en/latest/pkg_resources.html
  from pkg_resources import DistributionNotFound, VersionConflict

  _|. _ _  _  _  _ _|_    v0.4.3
 (_||| _) (/_(_|| (_| )

Extensions: php, aspx, jsp, html, js | HTTP method: GET | Threads: 25 | Wordlist size: 11460

Output File: /home/wither/Templates/htb-labs/Environment/reports/http_environment.htb/_25-07-13_01-50-44.txt

Target: http://environment.htb/

[01:50:44] Starting: 
[01:50:49] 403 -  555B  - /%2e%2e;/test                                     
[01:51:16] 403 -  555B  - /admin/.config                                    
[01:51:32] 403 -  555B  - /admpar/.ftppass                                  
[01:51:32] 403 -  555B  - /admrev/.ftppass                                  
[01:51:40] 403 -  555B  - /bitrix/.settings.bak                             
[01:51:40] 403 -  555B  - /bitrix/.settings
[01:51:40] 403 -  555B  - /bitrix/.settings.php.bak

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
})->name('unisharp.lfm.upload')->middleware([AuthMiddleware::class]);
 
Route::post('/login', function (Request $request) {
    $email = $_POST['email'];
    $password = <REDACTED_SECRET>'password'];
    $remember = $_POST['remember'];
 
    if($remember == 'False') {
        $keep_loggedin = False;
    } elseif ($remember == 'True') {
        $keep_loggedin = True;
    }
 
    if($keep_loggedin !== False) {
    // TODO: Keep user logged in if he selects "Remember Me?"
    }

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
_token=bRVlAPHADaGGgnPxBk9bMNw54m05XdN30714AdxG&email=test%40test.com&password=<REDACTED_SECRET>

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
$keep_loggedin = False;
    } elseif ($remember == 'True') {
        $keep_loggedin = True;
    }
 
    if($keep_loggedin !== False) {
    // TODO: Keep user logged in if he selects "Remember Me?"
    }
 
    if(App::environment() == "preprod") { //QOL: login directly as me in dev/local/preprod envs
        $request->session()->regenerate();
        $request->session()->put('user_id', 1);
        return redirect('/management/dashboard');
    }
 
    $user = User::where('email', $email)->first();

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** CVE-2024-52301
https://www.cybersecurity-help.cz/vdb/SB20241112127
https://github.com/Nyamort/CVE-2024-52301

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Medium/Environment/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Medium/Environment/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
