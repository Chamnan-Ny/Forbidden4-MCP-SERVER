# Fun With Flags!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9E275C73BBBDA3D6`
> Repository: ChrisPritchard/ctf-writeups
> Original path: vulnhub/01-tbbt-fun-with-flags.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/vulnhub/01-tbbt-fun-with-flags.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

This is from a straight nmap -p- {target_ip} I immediately netcatted the 1337 port to get the first flag, sheldons:

## Concept

This is from a straight nmap -p- {target_ip} I immediately netcatted the 1337 port to get the first flag, sheldons:

## Objective

Reproduce the documented solution for Fun With Flags! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: nmap scan for open ports:
- Nikto output
- Nikto output (command 2)
- Using above sql injection to get password hashes

## Tools

nmap, dirb, nikto, netcat, python, strings, file, steghide, john

## Phases

### recon: Step 1: nmap scan for open ports:

This is from a straight nmap -p- {target_ip} I immediately netcatted the 1337 port to get the first flag, sheldons:

```bash
nc {target_ip} 1337
FLAG-<REDACTED_FLAG>
>
```

**Expected:** PORT     STATE SERVICE
21/tcp   open  ftp
22/tcp   open  ssh
80/tcp   open  http
1337/tcp open  waste

### analysis: Nikto output

Next I ran nikto on the website. For nikto -host {target_ip} Once I saw it had a private sub dir, its own subsection talking about bigpharma (which was mentioned in the note where penny's username was found): For nikto -host http://{target_ip}/private:

Documented artifact:
- Nikto v2.1.6
---------------------------------------------------------------------------
+ Target IP:          {target_ip}
+ Target Hostname:    {target_ip}
+ Target Port:        80
+ Start Time:         2020-03-11 03:51:57 (GMT-4)
---------------------------------------------------------------------------
+ Server: Apache/2.4.18 (Ubuntu)
+ The anti-clickjacking X-Frame-Options header is not present.
+ The X-XSS-Protection header is not defined. This header can hint to the user agent to protect against some forms of XSS
+ The X-Content-Type-Options header is not set. This could allow the user agent to render the content of the site in a different fashion to the MIME type
+ No CGI Directories found (use '-C all' to force check all possible dirs)
+ OSVDB-3268: /howard/: Directory indexing found.
+ Entry '/howard/' in robots.txt returned a non-forbidden or redirect HTTP code (200)
+ "robots.txt" contains 4 entries which should be manually viewed.
+ Server may leak inodes via ETags, header found with file /, inode: ef, size: 59ffb591c48f0, mtime: gzip
+ Apache/2.4.18 appears to be outdated (current is at least Apache/2.4.37). Apache 2.2.34 is the EOL for the 2.x branch.
+ Allowed

### analysis: Nikto output (command 2)

Next I ran nikto on the website. For nikto -host {target_ip} Once I saw it had a private sub dir, its own subsection talking about bigpharma (which was mentioned in the note where penny's username was found): For nikto -host http://{target_ip}/private:

Documented artifact:
- Nikto v2.1.6
---------------------------------------------------------------------------
+ Target IP:          {target_ip}
+ Target Hostname:    {target_ip}
+ Target Port:        80
+ Start Time:         2020-03-11 03:56:26 (GMT-4)
---------------------------------------------------------------------------
+ Server: Apache/2.4.18 (Ubuntu)
+ The anti-clickjacking X-Frame-Options header is not present.
+ The X-XSS-Protection header is not defined. This header can hint to the user agent to protect against some forms of XSS
+ The X-Content-Type-Options header is not set. This could allow the user agent to render the content of the site in a different fashion to the MIME type
+ No CGI Directories found (use '-C all' to force check all possible dirs)
+ Apache/2.4.18 appears to be outdated (current is at least Apache/2.4.37). Apache 2.2.34 is the EOL for the 2.x branch.
+ Cookie PHPSESSID created without the httponly flag
+ Allowed HTTP Methods: GET, HEAD, POST, OPTIONS 
+ Web Server returns a valid response with junk HTTP methods, this may cause false positives.
+ OSVDB-3268: /private/css/: Directory indexing found.
+ OSVDB-3092: /private/css/: This might be interesting...
+ /priva

### exploitation: Using above sql injection to get password hashes

I eventually managed to get a dump of the users table, where I got my second flag, bernadette's: I used an online md5 hash rainbow table to reverse several of the above passwords. admin reverses to qwerty123 mitsos1981 reverses to souvlaki bernadette reverses to howard The others were not reversable. None of these worked with ssh, and they also didn't work with the phpMyAdmin interface nikto found.

Documented artifact:
admin	3fc0a7acf087f549ac2b266baf94b8b1	    josh	    Dont mess with me
bobby	8cb1fb4a98b9c43b7ef208d624718778	    bob	        I like playing football.
penny69	cafa13076bb64e7f8bd480060f6b2332	    penny	    Hi I am Penny I am new here!! <3
mitsos1981	05d51709b81b7e0f1a9b6b4b8273b217	dimitris	Opa re malaka!
alicelove	e146ec4ce165061919f887b70f49bf4b	alice	    Eat Pray Love
bernadette	<REDACTED_HASH>	bernadette  FLAG-<REDACTED_FLAG>

### enumeration: dirb enumeration

I started reading the author's writeup's of his own vulnhub efforts, reading his techniques and hopeing they might reveal a way of thinking to get me forward. In such a fashion I learned about dirb, which is not the same thing as dirbuster. When I ran it against the site, it found all the same things as the other tools but also, crucially: The empty dir was in fact hosting a wordpress site. Progress!

Documented artifact:
==> DIRECTORY: http://{target_ip}/music/wordpress/

**Expected:** reveal a way of thinking to get me forward.

### recon: wpscan and reflex gallery

After browsing around the wp site, I ran wpscan. It picked up some users etc, but also a plugin called reflex-gallery 3.1.3, which has a file upload vulnerability. I created the following form to exploit it, based on the listed exploit on exploitdb: and uploaded the php shell from here: flozz/p0wny-shell This gave me a shell on the machine when I browsed to it (it was under wp-content/uploads/2020/03), running under www-data but which seemed to have a lot of access. Going through the user dirs,

Documented artifact:

### analysis: Win, but wait...

With the root shell, I was in the /root dir where leonards flag file sat. This supposedly marks the win condition: However I am still missing three flags...

Documented artifact:
____                                                                                                                      
                        /    \                                                                                                                     
                       /______\                                                                                                                    
                          ||                                                                                                                       
           /~~~~~~~~\     ||    /~~~~~~~~~~~~~~~~\                                                                                                 
          /~ () ()  ~\    ||   /~ ()  ()  () ()  ~\                                                                                                
         (_)========(_)   ||  (_)==== ===========(_)                                                                                               
          I|_________|I  _||_  |___________________|                                                                                               
.////////////////////////////\\\\\\\\\\\\

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `vulnhub/01-tbbt-fun-with-flags.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/vulnhub/01-tbbt-fun-with-flags.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
