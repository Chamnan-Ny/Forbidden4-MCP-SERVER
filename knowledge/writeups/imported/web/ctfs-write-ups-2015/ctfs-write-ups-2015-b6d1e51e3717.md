# Insomni'hack CTF 2015: Serial Hackers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C6CB3CF566E81B9C`
> Repository: ctfs/write-ups-2015
> Original path: insomni-hack-ctf-2015/web/serial-hackers/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/insomni-hack-ctf-2015/web/serial-hackers/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Insomni Hack CTF 2015
**Difficulty:** 

## Description

by bcyrill The web application in this challenge allows us to rate and follow our favorite hacker. When we follow a hacker we note that a cookie containing a serialized PHP object is set. As the source code of the appliction is also available we have a quick look at the correspondig part in the update.php script. The deserialization part can be found in the index.php file. Deserializing an object in PHP will automatically execute the wakeup() function of that object. Luckily the hackers class is given as well clearly showing the SQL injection vulnerability. To automate the exploitation we can create a simple sqlmap tamper script. Running sqlmap with our tamper script and dumping the secret t

## Concept

by bcyrill The web application in this challenge allows us to rate and follow our favorite hacker. When we follow a hacker we note that a cookie containing a serialized PHP object is set. As the source code of the appliction is also available we have a quick look at the correspondig part in the update.php script. The deserialization part can be found in the index.php file. Deserializing an object in PHP will automatically execute the wakeup() function of that object. Luckily the hackers class is given as well clearly showing the SQL injection vulnerability. To automate the exploitation we can create a simple sqlmap tamper script. Running sqlmap with our tamper script and dumping the secret t

## Objective

Reproduce the documented solution for Insomni'hack CTF 2015: Serial Hackers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

sqlmap, python, file

## Phases

### analysis: Write-up

by bcyrill The web application in this challenge allows us to rate and follow our favorite hacker. When we follow a hacker we note that a cookie containing a serialized PHP object is set. As the source code of the appliction is also available we have a quick look at the correspondig part in the update.php script. The deserialization part can be found in the index.php file. Deserializing an object in PHP will automatically execute the wakeup() function of that object. Luckily the hackers class is

```php
...
  if ($rel==='follow'){
    $r=mysql_query("SELECT * from hackers where handle='$hacker'");
    $row=mysql_fetch_assoc($r);
    $value=new hackers($row);
    setcookie("H4ck3rs",base64_encode(serialize($value)));
    setcookie("Following",$hacker);
  }
...
```

**Expected:** showing the SQL injection vulnerability.

### analysis: Write-up (command 2)

by bcyrill The web application in this challenge allows us to rate and follow our favorite hacker. When we follow a hacker we note that a cookie containing a serialized PHP object is set. As the source code of the appliction is also available we have a quick look at the correspondig part in the update.php script. The deserialization part can be found in the index.php file. Deserializing an object in PHP will automatically execute the wakeup() function of that object. Luckily the hackers class is

```php
...
  
  
      get_handle() . '" class="thumbnail">';
...
```

**Expected:** showing the SQL injection vulnerability.

### analysis: Write-up (command 3)

by bcyrill The web application in this challenge allows us to rate and follow our favorite hacker. When we follow a hacker we note that a cookie containing a serialized PHP object is set. As the source code of the appliction is also available we have a quick look at the correspondig part in the update.php script. The deserialization part can be found in the index.php file. Deserializing an object in PHP will automatically execute the wakeup() function of that object. Luckily the hackers class is

```php
...
  function __wakeup(){
    $row=mysql_query("SELECT * from hackers where handle='$this->handle'");
    $r=mysql_fetch_assoc($row);
    $this->__construct($r);
  }
...
```

**Expected:** showing the SQL injection vulnerability.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `insomni-hack-ctf-2015/web/serial-hackers/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/insomni-hack-ctf-2015/web/serial-hackers/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
