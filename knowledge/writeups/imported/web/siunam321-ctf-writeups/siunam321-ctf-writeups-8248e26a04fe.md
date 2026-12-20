# Juggling Facts

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F39220687A7B9F14`
> Repository: siunam321/CTF-Writeups
> Original path: HackTheBoo/Web/Juggling-Facts/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Web/Juggling-Facts/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `prototype_pollution`
**Platform:** Unknown
**Difficulty:** 

## Description

An organization seems to possess knowledge of the true nature of pumpkins. Can you find out what they honestly know and uncover this centuries-long secret once and for all? Difficulty: Easy Overall difficulty for me: Hard In this challenge, we can spawn a docker instance and download a file:

## Concept

An organization seems to possess knowledge of the true nature of pumpkins. Can you find out what they honestly know and uncover this centuries-long secret once and for all? Difficulty: Easy Overall difficulty for me: Hard In this challenge, we can spawn a docker instance and download a file:

## Objective

Reproduce the documented solution for Juggling Facts and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Find the flag
- Find the flag (command 2)

## Tools

burpsuite, file, docker, dig

## Phases

### analysis: Background

An organization seems to possess knowledge of the true nature of pumpkins. Can you find out what they honestly know and uncover this centuries-long secret once and for all? Difficulty: Easy Overall difficulty for me: Hard In this challenge, we can spawn a docker instance and download a file:

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Web/Juggling-Facts]
└─# unzip web_juggling_facts.zip 
Archive:  web_juggling_facts.zip
   creating: web_juggling_facts/
  inflating: web_juggling_facts/entrypoint.sh  
   creating: web_juggling_facts/challenge/
  inflating: web_juggling_facts/challenge/Database.php  
   creating: web_juggling_facts/challenge/views/
  inflating: web_juggling_facts/challenge/views/index.php  
   creating: web_juggling_facts/challenge/static/
   creating: web_juggling_facts/challenge/static/css/
  inflating: web_juggling_facts/challenge/static/css/index.css  
   creating: web_juggling_facts/challenge/static/js/
  inflating: web_juggling_facts/challenge/static/js/index.js  
  inflating: web_juggling_facts/challenge/Router.php  
   creating: web_juggling_facts/challenge/models/
  inflating: web_juggling_facts/challenge/models/FactModel.php  
  inflating: web_juggling_facts/challenge/models/Model.php  
   creating: web_juggling_facts/challenge/controllers/
  inflating: web_juggling_facts/challenge/controllers/Controller.php  
  inflating: web_juggling_facts/challenge/controllers/IndexController.php  
  inflating: web_juggling_facts/challenge/index.php

### flag_recovery: Find the flag

Home page: When I press the Secret Facts, it shows: Secrets can only be accessed by admin. IndexController.php: But I don't see anything that is vulnerable... I thought it's doing some REMOTE_ADDR bypass, but no dice. Let's take a step back. Since this challenge's name is Juggling Facts, I'll google php juggling: PHP juggling exploit? I never seen this before. Now, we can dig deeper in this exploit: PayloadAllTheThings. Sweat! It seems like the IndexController.php is vulnerable? Let's look at th

```php
view('index');
    }

    public function getfacts($router)
    {
        $jsondata = json_decode(file_get_contents('php://input'), true);

        if ( empty($jsondata) || !array_key_exists('type', $jsondata))
        {
            return $router->jsonify(['message' => 'Insufficient parameters!']);
        }

        if ($jsondata['type'] === 'secrets' && $_SERVER['REMOTE_ADDR'] !== '127.0.0.1')
        {
            return $router->jsonify(['message' => 'Currently this type can be only accessed through localhost!']);
        }

        switch ($jsondata['type'])
        {
            case 'secrets':
                return $router->jsonify([
                    'facts' => $this->facts->get_facts('secrets')
                ]);

            case 'spooky':
                return $router->jsonify([
                    'facts' => $this->facts->get_facts('spooky')
                ]);
            
            case 'not_spooky':
                return $router->jsonify([
                    'facts' => $this->facts->get_facts('not_spooky')
                ]);
            
            default:
                return $router->jsonify([
                    'message' => 'Invalid type!'
                ]);
        }
    }
}
```

**Expected:** shows: Secrets can only be accessed by admin.

### flag_recovery: Find the flag (command 2)

Home page: When I press the Secret Facts, it shows: Secrets can only be accessed by admin. IndexController.php: But I don't see anything that is vulnerable... I thought it's doing some REMOTE_ADDR bypass, but no dice. Let's take a step back. Since this challenge's name is Juggling Facts, I'll google php juggling: PHP juggling exploit? I never seen this before. Now, we can dig deeper in this exploit: PayloadAllTheThings. Sweat! It seems like the IndexController.php is vulnerable? Let's look at th

```php
if ($jsondata['type'] === 'secrets' && $_SERVER['REMOTE_ADDR'] !== '127.0.0.1')
        {
            return $router->jsonify(['message' => 'Currently this type can be only accessed through localhost!']);
        }

        switch ($jsondata['type'])
        {
            case 'secrets':
                return $router->jsonify([
                    'facts' => $this->facts->get_facts('secrets')
                ]);
```

**Expected:** shows: Secrets can only be accessed by admin.

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HackTheBoo/Web/Juggling-Facts/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Web/Juggling-Facts/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
