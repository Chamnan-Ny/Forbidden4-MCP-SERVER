# BreakIn CTF 2015: Serial Killer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9097361DA1013E77`
> Repository: ctfs/write-ups-2015
> Original path: break-in-ctf-2015/forensic/serial_killer/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/break-in-ctf-2015/forensic/serial_killer/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Break In CTF 2015
**Difficulty:** 

## Description

by polym First, we extract the gzip-compressed archive using tar xzvf SerialKillerInvestigation.tar.gz and see that it contains a home directory of the user berch: We have a look inside the .bash_history as well as the .sqlite_history: So this hints that we have to look at the mozilla places.sqlite SQLite3 Databse, with moz\_places being a table in this db. Let's cd to it and have a look at the different tables: Now, let's repeat the sqlite command from the .sqlite\_history file and see what we get: Well, these google search entries look promising, let's select all titles that indicate what the user searched for: So his last searches were where to hide in hyderabad, india and some security c

## Concept

by polym First, we extract the gzip-compressed archive using tar xzvf SerialKillerInvestigation.tar.gz and see that it contains a home directory of the user berch: We have a look inside the .bash_history as well as the .sqlite_history: So this hints that we have to look at the mozilla places.sqlite SQLite3 Databse, with moz\_places being a table in this db. Let's cd to it and have a look at the different tables: Now, let's repeat the sqlite command from the .sqlite\_history file and see what we get: Well, these google search entries look promising, let's select all titles that indicate what the user searched for: So his last searches were where to hide in hyderabad, india and some security c

## Objective

Reproduce the documented solution for BreakIn CTF 2015: Serial Killer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

file

## Phases

### analysis: Write-up

by polym First, we extract the gzip-compressed archive using tar xzvf SerialKillerInvestigation.tar.gz and see that it contains a home directory of the user berch: We have a look inside the .bash_history as well as the .sqlite_history: So this hints that we have to look at the mozilla places.sqlite SQLite3 Databse, with moz\_places being a table in this db. Let's cd to it and have a look at the different tables: Now, let's repeat the sqlite command from the .sqlite\_history file and see what we

```bash
ls -al berch
drwx------@ 19 XXX  wheel  646 Feb 14 16:44 ./
drwxr-xr-x   4 XXX  wheel  136 Feb 16 01:55 ../
-rw-------@  1 XXX  wheel  632 Feb 14 14:05 .ICEauthority
drwx------@  3 XXX  wheel  102 Feb 14 14:14 .adobe/
-rw-------@  1 XXX  wheel   61 Feb 14 14:07 .bash_history
-rw-r--r--@  1 XXX  wheel   21 Aug 25  2013 .bash_logout
-rw-r--r--@  1 XXX  wheel   57 Aug 25  2013 .bash_profile
-rw-r--r--@  1 XXX  wheel  141 Aug 25  2013 .bashrc
drwxr-xr-x@  9 XXX  wheel  306 Feb 14 14:08 .config/
drwx------@  3 XXX  wheel  102 Feb 14 13:55 .dbus/
-rw-------@  1 XXX  wheel   16 Feb 14 13:55 .esd_auth
drwx------@  3 XXX  wheel  102 Feb 14 13:55 .local/
drwx------@  3 XXX  wheel  102 Feb 14 14:14 .macromedia/
drwx------@  4 XXX  wheel  136 Feb 14 14:06 .mozilla/
-rw-------@  1 XXX  wheel   34 Feb 14 16:38 .sqlite_history
-rw-r--r--@  1 XXX  wheel  312 Dec  9  2013 .xinitrc
-rw-r--r--@  1 XXX  wheel  100 Dec  9  2013 .xsession
drwxr-xr-x@  2 XXX  wheel   68 Feb 14 14:06 Desktop/
drwx------@  8 XXX  wheel  272 Feb 14 16:17 Downloads/
```

**Expected:** $ sqlite3 -cmd '.headers ON' places.sqlite <<< 'select * from moz_places;'
id|url|title|rev_host|visit_count|hidden|typed|favicon_id|frecency|last_visit_date|guid
1|https://www.mozilla.org/en-US/firefox/central/||gro.allizom.www.|0|0|0||137||QO-VikH8PZr4
2|https://www.mozilla.org/en-US/firefox/help/||gro.allizom.www.|0|0|0|1|137||23iTj4UgMd3y
3|https://www.mozilla.org/en-US/firefox/customize/||gro.allizom.www.|0|0|0|2|137||EVOErRlfgYg4
[...]
612|https://www.google.co.in/search?q=goa&ie=utf-8&oe=utf-8&aq=t&rls=org.mozilla:en-US:official&client=firefox-a&channel=sb&gfe_rd=cr&ei=mmvfVJTjNcqW8Qf8sYD4BA|goa - Google Search|ni.oc.elgoog.www.|1|0|0|5|100|1423928169572529|9WDI9q2mHAdt
613|https://www.google.com/search?q=police+nehind+where+to+hide+hyderabad&ie=utf-8&oe=utf-8&aq=t&rls=org.mozilla:en-US:official&client=firefox-a&channel=sb||moc.elgoog.www.|1|1|0||100|1423928194103894|gWWrougtKwcc
614|https://www.google.co.in/search?q=police+nehind+where+to+hide+hyderabad&ie=utf-8&oe=utf-8&aq=t&r
...
$ sqlite3 -cmd '.headers ON' places.sqlite <<< 'select id,title from moz_places;'
id|title
1|
2|
[...]
604|security conferences india - Google Search
605|
606|Asian Security Conference 2015
607|A

### analysis: Write-up (command 2)

by polym First, we extract the gzip-compressed archive using tar xzvf SerialKillerInvestigation.tar.gz and see that it contains a home directory of the user berch: We have a look inside the .bash_history as well as the .sqlite_history: So this hints that we have to look at the mozilla places.sqlite SQLite3 Databse, with moz\_places being a table in this db. Let's cd to it and have a look at the different tables: Now, let's repeat the sqlite command from the .sqlite\_history file and see what we

```bash
cat .bash_history
ls -a
cd .mozilla/
ls
cd firefox/
ls
cd ot9rmdnk.default/
ls
cat .sqlite_history
.tables
select * from moz_places;
```

**Expected:** $ sqlite3 -cmd '.headers ON' places.sqlite <<< 'select * from moz_places;'
id|url|title|rev_host|visit_count|hidden|typed|favicon_id|frecency|last_visit_date|guid
1|https://www.mozilla.org/en-US/firefox/central/||gro.allizom.www.|0|0|0||137||QO-VikH8PZr4
2|https://www.mozilla.org/en-US/firefox/help/||gro.allizom.www.|0|0|0|1|137||23iTj4UgMd3y
3|https://www.mozilla.org/en-US/firefox/customize/||gro.allizom.www.|0|0|0|2|137||EVOErRlfgYg4
[...]
612|https://www.google.co.in/search?q=goa&ie=utf-8&oe=utf-8&aq=t&rls=org.mozilla:en-US:official&client=firefox-a&channel=sb&gfe_rd=cr&ei=mmvfVJTjNcqW8Qf8sYD4BA|goa - Google Search|ni.oc.elgoog.www.|1|0|0|5|100|1423928169572529|9WDI9q2mHAdt
613|https://www.google.com/search?q=police+nehind+where+to+hide+hyderabad&ie=utf-8&oe=utf-8&aq=t&rls=org.mozilla:en-US:official&client=firefox-a&channel=sb||moc.elgoog.www.|1|1|0||100|1423928194103894|gWWrougtKwcc
614|https://www.google.co.in/search?q=police+nehind+where+to+hide+hyderabad&ie=utf-8&oe=utf-8&aq=t&r
...
$ sqlite3 -cmd '.headers ON' places.sqlite <<< 'select id,title from moz_places;'
id|title
1|
2|
[...]
604|security conferences india - Google Search
605|
606|Asian Security Conference 2015
607|A

### analysis: Write-up (command 3)

by polym First, we extract the gzip-compressed archive using tar xzvf SerialKillerInvestigation.tar.gz and see that it contains a home directory of the user berch: We have a look inside the .bash_history as well as the .sqlite_history: So this hints that we have to look at the mozilla places.sqlite SQLite3 Databse, with moz\_places being a table in this db. Let's cd to it and have a look at the different tables: Now, let's repeat the sqlite command from the .sqlite\_history file and see what we

```bash
cd .mozilla/firefox/ot9rmdnk.default/
sqlite3 places.sqlite <<< '.tables'
moz_anno_attributes  moz_favicons         moz_items_annos
moz_annos            moz_historyvisits    moz_keywords
moz_bookmarks        moz_hosts            moz_places
moz_bookmarks_roots  moz_inputhistory
```

**Expected:** $ sqlite3 -cmd '.headers ON' places.sqlite <<< 'select * from moz_places;'
id|url|title|rev_host|visit_count|hidden|typed|favicon_id|frecency|last_visit_date|guid
1|https://www.mozilla.org/en-US/firefox/central/||gro.allizom.www.|0|0|0||137||QO-VikH8PZr4
2|https://www.mozilla.org/en-US/firefox/help/||gro.allizom.www.|0|0|0|1|137||23iTj4UgMd3y
3|https://www.mozilla.org/en-US/firefox/customize/||gro.allizom.www.|0|0|0|2|137||EVOErRlfgYg4
[...]
612|https://www.google.co.in/search?q=goa&ie=utf-8&oe=utf-8&aq=t&rls=org.mozilla:en-US:official&client=firefox-a&channel=sb&gfe_rd=cr&ei=mmvfVJTjNcqW8Qf8sYD4BA|goa - Google Search|ni.oc.elgoog.www.|1|0|0|5|100|1423928169572529|9WDI9q2mHAdt
613|https://www.google.com/search?q=police+nehind+where+to+hide+hyderabad&ie=utf-8&oe=utf-8&aq=t&rls=org.mozilla:en-US:official&client=firefox-a&channel=sb||moc.elgoog.www.|1|1|0||100|1423928194103894|gWWrougtKwcc
614|https://www.google.co.in/search?q=police+nehind+where+to+hide+hyderabad&ie=utf-8&oe=utf-8&aq=t&r
...
$ sqlite3 -cmd '.headers ON' places.sqlite <<< 'select id,title from moz_places;'
id|title
1|
2|
[...]
604|security conferences india - Google Search
605|
606|Asian Security Conference 2015
607|A

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `break-in-ctf-2015/forensic/serial_killer/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/break-in-ctf-2015/forensic/serial_killer/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
