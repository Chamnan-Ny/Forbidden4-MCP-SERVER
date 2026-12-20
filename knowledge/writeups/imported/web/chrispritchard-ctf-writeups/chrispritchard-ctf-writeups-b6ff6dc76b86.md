# Stapler: 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0703940E1D75898`
> Repository: ChrisPritchard/ctf-writeups
> Original path: vulnhub/07-stapler-1.md
> Source: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/vulnhub/07-stapler-1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** Unknown
**Difficulty:** 

## Description

An all port scan returned: So: ftp, ssh, 'domain' (dns), http, a samba share, mysql and two custom ports(?) 666 and 12380

## Concept

An all port scan returned: So: ftp, ssh, 'domain' (dns), http, a samba share, mysql and two custom ports(?) 666 and 12380

## Objective

Reproduce the documented solution for Stapler: 1 and recover the flag.

## Prerequisites

- Install: apt-get install sshpass

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon
- DOOM nc
- FTP Anonymous
- SMB

## Tools

dirb, nikto, burpsuite, wget, netcat, python, file, binwalk, john, radare2, smbclient

## Phases

### recon: Recon

An all port scan returned: So: ftp, ssh, 'domain' (dns), http, a samba share, mysql and two custom ports(?) 666 and 12380

**Expected:** PORT      STATE  SERVICE
20/tcp    closed ftp-data
21/tcp    open   ftp
22/tcp    open   ssh
53/tcp    open   domain
80/tcp    open   http
123/tcp   closed ntp
137/tcp   closed netbios-ns
138/tcp   closed netbios-dgm
139/tcp   open   netbios-ssn
666/tcp   open   doom
3306/tcp  open   mysql
12380/tcp open   unknown

### analysis: DOOM nc

I used nc to read port 666, which returned a byte stream. Using nc {target_ip} 666 > out.bin I got the content, then used binwalk out.bin to find it was a zip file. Unzipping returned message2.jpg. The image was of a series of shell commands, copied here as: Perhaps an indication of a binary somewhere which an overflow error?

Documented artifact:
~$ echo Hello World.
Hello World.
~$ 
~$ echo Scott, please change this message
segmentation fault

**Expected:** returned a byte stream.

### analysis: FTP Anonymous

Connecting shows this banner: I can log in as anonymous, and find a single file: note The contents of note are:

Documented artifact:
220-
220-|-----------------------------------------------------------------------------------------|                                                                                                   
220-| Harry, make sure to update the banner when you get a chance to show who has access here |                                                                                                   
220-|-----------------------------------------------------------------------------------------|                                                                                                   
220-                                                                                                                                                                                              
220

**Expected:** Elly, make sure you update the payload information. Leave it in your FTP account once your are done, John.

### analysis: SMB

This blog was useful for SMB shenanigans: smb-enumeration-for-penetration-testin I ran the following to get a list of files on the share: Connecting with smbclient \\\\{target_ip}\\kathy I was able to download the three files under kathy_stuff and backup. The content of todo-list.txt was I'm making sure to backup anything important for Initech, Kathy. The vsftp file seemed pretty standard. The wordpress archive suggests to me their might be a wordpress site somewhere. The ls file under tmp look

**Expected:** kali@kali:~$ smbmap -H {target_ip} -P 139 -R
[+] Finding open SMB ports....
[+] Guest RPC session established on {target_ip}...
[+] IP: {target_ip}:139        Name: {target_ip}                                      
        Disk                                                    Permissions     Comment
        ----                                                    -----------     -------
        print$                                                  NO ACCESS       Printer Drivers
        .                                                  
        dr--r--r--                0 Fri Jun  3 12:52:52 2016    .
        dr--r--r--                0 Mon Jun  6 17:39:56 2016    ..
        dr--r--r--                0 Sun Jun  5 11:02:27 2016    kathy_stuff
        dr--r--r--                0 Sun Jun  5 11:04:14 2016    backup
        kathy                                                   READ ONLY       Fred, What are we doing here?
        .\
        dr--r--r--                0 Fri Jun  3 1
...
.:
total 12.0K
drwxrwxrwt  2 root root 4.0K Jun  5 16:32 .
drwxr-xr-x 16 root root 4.0K Jun  3 22:06 ..
-rw-r--r--  1 root root    0 Jun  5 16:32 ls
drwx------  3 root root 4.0K Jun  5 15:32 syst

### analysis: WordPress and plugins

Browsing through the site I found a post indicating that said The only thing really which Vicki managed to sort out was to a few WordPress plugins for us. Please be sure to check out their new features! I did a wordpress scan against the site, with aggresive searching for plugins, and found several (these were also listed under the listable wp-content/plugins directory). The first that I checked, advanced-video-embed-embed-videos-or-playlists, had a public exploit-db entry for local file inclusi

```text
kali@kali:~$ cat 152396061.jpeg 
t)++<REDACTED_FLAG>]>9RX07W4#K7eFP5-av`n)2');
define('LOGGED_IN_KEY',    'ql-Vfg[?<REDACTED_FLAG>!||Xrf@1E6jJNV={p1?yMKYec*OI$');
define('SECURE_AUTH_SALT', '.HJmx^zb];5P}hM-uJ%^+9=0SBQEh[[*>#z+p>nVi10`XOUq (Zml~op3SG4OG_D');
define('LOGGED_IN_SALT',   '[Zz!)%R7/w37+:9L#.=hL:cyeMM2kTx&_nP4{D}n=y=FQt%zJw>c[a+;ppCzIkt;');
define('NONCE_SALT',       'tb(}BfgB7l!rhDVm{eK6^MSN-|o]S]]axl4TE_y+Fi5I-RxN/9xeTsK]#ga_9:hJ');

/**#@-*/

/**
 * WordPress Database Table prefix.
 *
 * You can have multiple installations in one database if you give each a unique
 * prefix. Only numbers, letters, and underscores please!
 */
$table_prefix  = 'wp_';

/**
 * For developers: WordPress debugging mode.
 *
 * Change this to true to enable the display of notices during development.
 * It is strongly recommended that plugin and theme developers use WP_DEBUG
 * in their development environments.
 */
define('WP_DEBUG', false);

/* That's all, stop editing! Happy blogging. */

/** Absolute path to the WordPress directory. */
if ( !defined('ABSPATH') )
        define('ABSPATH', dirname(__FILE__) . '/');

/** Sets up WordPress vars and included files. */
require_once(ABSPATH . 'wp-settings.php');

define('WP_HTTP_BLOCK_EXTERNAL', true);
```

### analysis: Victory

Ultimately, I did a successful recon by going to the root of /home and running cat /.bash_history. There were over a dozen home folders, and most I had individually tried had .bash_histories with nothing in them. Doing a recursive cat from the root however revealed: I used the credentials for peter, above, to ssh on to the box. A sudo -l for Peter revealed he had complete access, so sudo -i followed by cd /root got me the flag :)

Documented artifact:
exit
free
exit
exit
exit
exit
exit
exit
exit
exit
id
whoami
ls -lah
pwd
ps aux
sshpass -p thisimypassword ssh JKanode@localhost
apt-get install sshpass
sshpass -p JZQuyIN5 peter@localhost
ps -ef
top
kill -9 3747
exit
exit
exit
exit
exit
whoami
exit
exit
exit
exit
exit
exit
exit
exit
exit
id
exit
top
ps aux
exit
exit

**Expected:** ~~~~~~~~~~~~~~~~~~~~
                          .-'''''-.
                          |'-----'|
                          |-.....-|
                          |       |
                          |       |
         _,._             |       |
    __.o`   o`"-.         |       |
 .-O o `"-.o   O )_,._    |       |
( o   O  o )--.-"`O   o"-.`'-----'`
 '--------'  (   o  O    o)  
              `----------`
b6b545dc11b7a270f4bad23432190c75162c4a2b

## Source

- Repository: `ChrisPritchard/ctf-writeups`
- Path: `vulnhub/07-stapler-1.md`
- Commit: `44f7d6b618d32e84c253de469c92d5eaefad8602`
- URL: https://github.com/ChrisPritchard/ctf-writeups/blob/44f7d6b618d32e84c253de469c92d5eaefad8602/vulnhub/07-stapler-1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
