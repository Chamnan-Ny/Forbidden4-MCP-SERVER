# CTF Web - Server-Side Code Execution & Access Attacks (Part 2) - vsftpd 2.3.4 Smiley-Face Backdoor (P.W.N. CTF 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E0EDDF8CA39C6F5`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/server-side-exec-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#sqli-keyword-fragmentation-bypass-secuinside-2013
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** CTF Skills
**Difficulty:** 

## Description

include endpoint expects a base64-encoded filename. base64_decode fails silently on invalid input, but the filename still gets written out as $name.php. Inject name=z.php%00 to NULL-truncate the written filename, then send data=_.~\x9c\x9e\x8b via POST → php://input. PHP's bitwise-NOT operator (~) turns non-base64 bytes into ASCII opcodes like cat, evading the base64 validator while still landing executable PHP on disk.

## Concept

include endpoint expects a base64-encoded filename. base64_decode fails silently on invalid input, but the filename still gets written out as $name.php. Inject name=z.php%00 to NULL-truncate the written filename, then send data=_.~\x9c\x9e\x8b via POST → php://input. PHP's bitwise-NOT operator (~) turns non-base64 bytes into ASCII opcodes like cat, evading the base64 validator while still landing executable PHP on disk.

## Objective

Apply the documented PNG/PHP Polyglot Upload + Double Extension + disable functions Bypass (MetaCTF Flash 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Single-pass preg_replace() keyword filters can be bypassed by nesting the stripped keyword inside the payload word.
- SQLi Keyword Fragmentation Bypass (SecuInside 2013)
- When WHERE clause restrictions prevent direct filtering, use ORDER BY CASE to control result ordering and extract data:
- SQL WHERE Bypass via ORDER BY CASE (Sharif CTF 2016)
- Application calls gethostbyaddr() or dns_get_record() on user-controlled IP addresses and uses the result in SQL queries without escaping. Inject SQL through DNS PTR or TXT records
- SQL Injection via DNS Records (PlaidCTF 2014)
- When spaces and common shell metacharacters ($, &, \, ;, |, *) are filtered, use bash brace expansion and process substitution:
- Bash Brace Expansion for Space-Free Command Injection (Insomnihack 2016)
- Lisp's read function evaluates #.(expression) reader macros at parse time. When an application uses read for user input (instead of read-line), arbitrary code execution is possible
- Common Lisp Injection via Reader Macro (Insomnihack 2016)
- (Homework): Multi-stage chain: SQLi file write + PHP7 OPcache poisoning + LD_PRELOAD bypass of disable_functions.
- PHP7 OPcache Binary Webshell + LD PRELOAD disable functions Bypass (ALICTF 2016)
- (trendyweb): Server uses wget to download user-provided URLs and parse_url() to validate the path. Wget saves files with GET parameters in the filename, creating a .php extension b
- Wget GET Parameter Filename Trick for PHP Shell Upload (SECUINSIDE 2016)
- (Jobs): Server extracts tar archives and displays filenames via a .cgi script. Filenames containing shell metacharacters are passed to shell without sanitization.
- Tar Filename Command Injection (CyberSecurityRumble 2016)
- (Brand Kit): Upload filter rejects .php extension but accepts image uploads. nginx/PHP-FPM executes files ending in .php regardless of preceding extensions. disable_functions block
- PNG/PHP Polyglot Upload + Double Extension + disable functions Bypass (MetaCTF Flash 2026)
- Text editors leave backup files alongside the original when saving. These are often left on web servers and served as plain text, leaking PHP source before execution.
- Editor Backup File Source Disclosure (h4ckc0n 2017)
- The GNU date command's -f/--file flag reads each line from a file and processes it as a date format string. When user-controlled input reaches a date invocation as an argument, thi
- date -f Arbitrary File Read (Can-CWIC 2017)
- Apache mod_rewrite rules match on the request path using regex. Accessing /index.php/getflag matches a permissive rule for /index.php (allowing the PHP file to handle the request)
- Apache mod rewrite PATH INFO Bypass (EKOPARTY 2017)
- PHP's preg_match() is synchronous. When a regex with catastrophic backtracking complexity matches user-controlled input, the PCRE engine times out and preg_match() returns false. C
- PHP ReDoS to Skip Code Execution (CODE BLUE 2017)
- A custom PHP file-based database stores records with a format of per field. The length is stored in a single byte (chr(len)). When a field value is exactly 256 bytes, chr(256) wrap
- Custom Serializer Integer Overflow 256 to 0 Length (Codegate 2018)
- Input validation uses preg_match('/^/i', $ip) — missing a trailing $ end-of-string anchor. The match succeeds as long as the string *starts* with a valid IP, so the attacker append
- Unanchored Regex Command Injection (picoCTF 2018)
- Template filter blocks class, os, import, eval, subprocess, and a few other literals. Walk from any already-bound Jinja variable to globals.self (the Python builtins module) and ca
- Jinja2 SSTI via globals.self.exec() String Concat Bypass (InCTF 2018)
- web.py's reparam() calls eval(expr, {"builtins": object()}, context) to interpolate ${...} placeholders into SQL. builtins is replaced with a bare object() to block import, but [].
- web.py reparam() eval + subclasses with Blanked Builtins (HITCON 2018)
- Application runs a Redis Lua script with a user-controlled argument that is concatenated into the script source instead of passed as ARGV. The attacker breaks out of the string lit
- Redis Lua Injection via redis.call() (HumanCTF 2018)
- Classic PHP gadget: server calls create_function('$a, $b', 'return strcmp($a->'.$order.', $b->'.$order.');') with a user-controlled $order. Supply ; system($_GET[c]); return 0; //
- PHP create function String Interpolation RCE (FireShell 2019)
- include endpoint expects a base64-encoded filename. base64_decode fails silently on invalid input, but the filename still gets written out as $name.php. Inject name=z.php%00 to NUL
- php://input + NULL Byte + ~Bitwise base64 Filter Bypass (DefCamp 2018)
- Server runs exiftool on uploaded images and pastes the -ImageDescription field into a shell command unquoted. Inject ; command (or $(cmd)) directly into the metadata with an attack
- EXIF ImageDescription Shell Injection via exiftool (OTW Advent 2018)
- Apache's PHP handler also matches .phar by default, but upload filters frequently only blacklist .php, .phtml, .phps. Rename your shell to .phar, append a PHP payload to a valid im
- phar Extension Bypass for PHP Upload Blacklists (35C3 2018)
- vsftpd 2.3.4 shipped with a compromised source release (CVE-2011-2523): any username ending in :) triggers a bind shell on TCP port 6200. Detect the vulnerable version via FTP bann
- vsftpd 2.3.4 Smiley-Face Backdoor (P.W.N. CTF 2018)

## Tools

python, file, wget, curl, strings, exiftool, netcat

## Phases

### analysis: Recognize vsftpd 2.3.4 Smiley-Face Backdoor (P.W.N. CTF 2018)

vsftpd 2.3.4 shipped with a compromised source release (CVE-2011-2523): any username ending in :) triggers a bind shell on TCP port 6200. Detect the vulnerable version via FTP banner or service fingerprint; trigger the backdoor; connect to port 6200 for root shell.

### exploitation: vsftpd 2.3.4 Smiley-Face Backdoor (P.W.N. CTF 2018)

Apply the documented vsftpd 2.3.4 smiley-face backdoor (p.w.n. ctf 2018) technique with challenge-specific parameters and inspect the result.

```bash
ftp target 21
USER anonymous:)
nc target 6200
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/server-side-exec-2.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#sqli-keyword-fragmentation-bypass-secuinside-2013
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#sql-where-bypass-via-order-by-case-sharif-ctf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#sql-injection-via-dns-records-plaidctf-2014
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#bash-brace-expansion-for-space-free-command-injection-insomnihack-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#common-lisp-injection-via-reader-macro-insomnihack-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#php7-opcache-binary-webshell-ld-preload-disable-functions-bypass-alictf-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#wget-get-parameter-filename-trick-for-php-shell-upload-secuinside-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#tar-filename-command-injection-cybersecurityrumble-2016
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#pngphp-polyglot-upload-double-extension-disable-functions-bypass-metactf-flash-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#editor-backup-file-source-disclosure-h4ckc0n-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#date--f-arbitrary-file-read-can-cwic-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#apache-mod-rewrite-path-info-bypass-ekoparty-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#php-redos-to-skip-code-execution-code-blue-2017
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#custom-serializer-integer-overflow-256-to-0-length-codegate-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#unanchored-regex-command-injection-picoctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#jinja2-ssti-via-globalsselfexec-string-concat-bypass-inctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#webpy-reparam-eval-subclasses-with-blanked-builtins-hitcon-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#redis-lua-injection-via-rediscall-humanctf-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#php-create-function-string-interpolation-rce-fireshell-2019
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#phpinput-null-byte-bitwise-base64-filter-bypass-defcamp-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#exif-imagedescription-shell-injection-via-exiftool-otw-advent-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#phar-extension-bypass-for-php-upload-blacklists-35c3-2018
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-web/server-side-exec-2.md#vsftpd-234-smiley-face-backdoor-pwn-ctf-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
