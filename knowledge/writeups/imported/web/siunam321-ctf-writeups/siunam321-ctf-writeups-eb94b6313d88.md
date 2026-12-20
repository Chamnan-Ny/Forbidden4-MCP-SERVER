# Java Code Analysis!?!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-51C9770D90A6EC99`
> Repository: siunam321/CTF-Writeups
> Original path: picoCTF-2023/Web-Exploitation/Java-Code-Analysis/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/Java-Code-Analysis/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** picoCTF
**Difficulty:** 

## Description

Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Concept

Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Java Code Analysis!?! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration

## Tools

burpsuite, file

## Phases

### enumeration: Enumeration

Home page: Let's login with the provided credentials! In here, we can see there are 3 books! In this challenge, we're provided with the source code: Burp Suite HTTP history: When we're logged in, it'll response us a *JWT* (JSON Web Token)!! Note: It's highlighted in green because of the "JSON Web Tokens" extension in Burp Suite. JSON Web Tokens (JWTs) are a standardized format for sending cryptographically signed JSON data between systems. They can theoretically contain any kind of data, but are

Documented artifact:
{
  "role": "Free",
  "iss": "bookshelf",
  "exp": 1679579451,
  "iat": 1678974651,
  "userId": 1,
  "email": "user"
}

**Expected:** ┌[siunam♥earth]-(~/ctf/picoCTF-2023/Web-Exploitation/Java-Code-Analysis!?!)-[2023.03.16|14:08:34(HKT)]
└> file bookshelf-pico.zip
bookshelf-pico.zip: Zip archive data, at least v2.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Web-Exploitation/Java-Code-Analysis!?!)-[2023.03.16|14:08:35(HKT)]
└> unzip bookshelf-pico.zip  
Archive:  bookshelf-pico.zip
   creating: gradle/
   creating: gradle/wrapper/
  inflating: gradle/wrapper/gradle-wrapper.jar  
  inflating: gradle/wrapper/gradle-wrapper.properties  
[...]
┌[siunam♥earth]-(~/ctf/picoCTF-2023/Web-Exploitation/Java-Code-Analysis!?!)-[2023.03.16|14:12:17(HKT)]
└> ls -lah                 
total 5.5M
drwxr-xr-x 5 siunam nam 4.0K Mar 16 14:08 .
drwxr-xr-x 3 siunam nam 4.0K Mar 16 14:05 ..
-rw-r--r-- 1 siunam nam 5.5M Mar 16 14:06 bookshelf-pico.zip
-rw-rw-r-- 1 siunam nam 1.5K Jun  7  2022 build.gradle
drwxrwxr-x 3 siunam nam 4.0K Jun  7  2022 gradle
-rwxrwxr-x 1 siunam nam 5.7K Jun  7  2022 gradlew
-rw-rw-r-- 1
...
[...]
@Service
class SecretGenerator {
    private Logger logger = LoggerFactory.getLogger(SecretGenerator.class);
    private static final String SERVER_SECRET_FILENAME = "server_secret.txt";

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `picoCTF-2023/Web-Exploitation/Java-Code-Analysis/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/picoCTF-2023/Web-Exploitation/Java-Code-Analysis/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
