---
id: challenge-stapler-1-9abb6e
name: Stapler: 1
description: An all port scan returned: So: ftp, ssh, 'domain' (dns), http, a samba share, mysql and two custom ports(?) 666 and 12380
category: web
triggers: [stapler 1, xss, unknown, stapler]
tools: [dirb, nikto, burpsuite, wget, netcat, python, file, binwalk, john, radare2, smbclient]
artifacts: [.jpg, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-b6ff6dc76b86
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Stapler: 1

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-b6ff6dc76b86.json` (`TECH-F0703940E1D75898`)
**Source validation:** `imported`

## When to use

- Stapler: 1
- xss
- Unknown

## Steps

### 1. Recon

An all port scan returned: So: ftp, ssh, 'domain' (dns), http, a samba share, mysql and two custom ports(?) 666 and 12380

**Expected:** PORT STATE SERVICE 20/tcp closed ftp-data 21/tcp open ftp 22/tcp open ssh 53/tcp open domain 80/tcp open http 123/tcp closed ntp 137/tcp closed netbios-ns 138/tcp closed netbios-dgm 139/tcp open netbios-ssn 666/tcp open doom 3306/tcp open mysql 12380/tcp open unknown

### 2. DOOM nc

I used nc to read port 666, which returned a byte stream. Using nc {target_ip} 666 > out.bin I got the content, then used binwalk out.bin to find it was a zip file. Unzipping returned message2.jpg. The image was of a series of shell commands, copied here as: Perhaps an indication of a binary somewhere which an overflow error? Documented artifact: ~$ echo Hello World. Hello World. ~$ ~$ echo Scott, please change this message segmentation fault

**Expected:** returned a byte stream.

### 3. FTP Anonymous

Connecting shows this banner: I can log in as anonymous, and find a single file: note The contents of note are: Documented artifact: 220- 220-|-----------------------------------------------------------------------------------------| 220-| Harry, make sure to update the banner when you get a chance to show who has access here | 220-|-----------------------------------------------------------------------------------------| 220- 220

**Expected:** Elly, make sure you update the payload information. Leave it in your FTP account once your are done, John.

### 4. SMB

This blog was useful for SMB shenanigans: smb-enumeration-for-penetration-testin I ran the following to get a list of files on the share: Connecting with smbclient \\\\{target_ip}\\kathy I was able to download the three files under kathy_stuff and backup. The content of todo-list.txt was I'm making sure to backup anything important for Initech, Kathy. The vsftp file seemed pretty standard. The wordpress archive suggests to me their might be a wordpress site somewhere. The ls file under tmp look

**Expected:** kali@kali:~$ smbmap -H {target_ip} -P 139 -R [+] Finding open SMB ports.... [+] Guest RPC session established on {target_ip}... [+] IP: {target_ip}:139 Name: {target_ip} Disk Permissions Comment ---- ----------- ------- print$ NO ACCESS Printer Drivers . dr--r--r-- 0 Fri Jun 3 12:52:52 2016 . dr--r--r-- 0 Mon Jun 6 17:39:56 2016 .. dr--r--r-- 0 Sun Jun 5 11:02:27 2016 kathy_stuff dr--r--r-- 0 Sun Jun 5 11:04:14 2016 backup kathy READ ONLY Fred, What are we doing here? .\ dr--r--r-- 0 Fri Jun 3 1

### 5. WordPress and plugins

Browsing through the site I found a post indicating that said The only thing really which Vicki managed to sort out was to a few WordPress plugins for us. Please be sure to check out their new features! I did a wordpress scan against the site, with aggresive searching for plugins, and found several (these were also listed under the listable wp-content/plugins directory). The first that I checked, advanced-video-embed-embed-videos-or-playlists, had a public exploit-db entry for local file inclusi

```bash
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

### 6. Victory

Ultimately, I did a successful recon by going to the root of /home and running cat /.bash_history. There were over a dozen home folders, and most I had individually tried had .bash_histories with nothing in them. Doing a recursive cat from the root however revealed: I used the credentials for peter, above, to ssh on to the box. A sudo -l for Peter revealed he had complete access, so sudo -i followed by cd /root got me the flag :) Documented artifact: exit free exit exit exit exit exit exit exit exit id whoami ls -lah pwd ps aux sshpass -p thisimypassword ssh JKanode@localhost apt-get install sshpass sshpass -p JZQuyIN5 peter@localhost ps -ef top kill -9 3747 exit exit exit exit exit whoami exit exit exit exit exit exit exit exit exit id exit top ps aux exit exit

**Expected:** ~~~~~~~~~~~~~~~~~~~~ .-'''''-. |'-----'| |-.....-| | | | | _,._ | | __.o` o`"-. | | .-O o `"-.o O )_,._ | | ( o O o )--.-"`O o"-.`'-----'` '--------' ( o O o) `----------` b6b545dc11b7a270f4bad23432190c75162c4a2b

## Placeholders to review

`REDACTED_FLAG`, `LOGGED_IN_KEY`, `SECURE_AUTH_SALT`, `LOGGED_IN_SALT`, `NONCE_SALT`, `MSN`, `WP_DEBUG`, `ABSPATH`, `WP_HTTP_BLOCK_EXTERNAL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
