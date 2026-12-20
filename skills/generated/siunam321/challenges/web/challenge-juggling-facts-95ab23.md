---
id: challenge-juggling-facts-95ab23
name: Juggling Facts
description: An organization seems to possess knowledge of the true nature of pumpkins. Can you find out what they honestly know and uncover this centuries-long secret once and for all? Difficulty: Easy Overall difficulty for me: Hard In this challenge, we can spawn a docker instance and download a file:
category: web
triggers: [juggling facts, prototype_pollution, unknown, juggling, facts]
tools: [burpsuite, file, docker, dig]
artifacts: [.zip]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8248e26a04fe
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Juggling Facts

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8248e26a04fe.json` (`TECH-F39220687A7B9F14`)
**Source validation:** `imported`

## When to use

- Juggling Facts
- prototype_pollution
- Unknown

## Steps

### 1. Background

An organization seems to possess knowledge of the true nature of pumpkins. Can you find out what they honestly know and uncover this centuries-long secret once and for all? Difficulty: Easy Overall difficulty for me: Hard In this challenge, we can spawn a docker instance and download a file: Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Web/Juggling-Facts] └─# unzip web_juggling_facts.zip Archive: web_juggling_facts.zip creating: web_juggling_facts/ inflating: web_juggling_facts/entrypoint.sh creating: web_juggling_facts/challenge/ inflating: web_juggling_facts/challenge/Database.php creating: web_juggling_facts/challenge/views/ inflating: web_juggling_facts/challenge/views/index.php creating: web_juggling_facts/challenge/static/ creating: web_juggling_facts/challenge/static/css/ inflating: web_juggling_facts/challenge/static/css/index.css creating: web_juggling_facts/challenge/static/js/ inflating: web_juggling_facts/challenge/static/js/index.js inflating: web_juggling_facts

### 2. Find the flag

Home page: When I press the Secret Facts, it shows: Secrets can only be accessed by admin. IndexController.php: But I don't see anything that is vulnerable... I thought it's doing some REMOTE_ADDR bypass, but no dice. Let's take a step back. Since this challenge's name is Juggling Facts, I'll google php juggling: PHP juggling exploit? I never seen this before. Now, we can dig deeper in this exploit: PayloadAllTheThings. Sweat! It seems like the IndexController.php is vulnerable? Let's look at th

```bash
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

### 3. Find the flag (command 2)

Home page: When I press the Secret Facts, it shows: Secrets can only be accessed by admin. IndexController.php: But I don't see anything that is vulnerable... I thought it's doing some REMOTE_ADDR bypass, but no dice. Let's take a step back. Since this challenge's name is Juggling Facts, I'll google php juggling: PHP juggling exploit? I never seen this before. Now, we can dig deeper in this exploit: PayloadAllTheThings. Sweat! It seems like the IndexController.php is vulnerable? Let's look at th

```bash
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

## Placeholders to review

`REMOTE_ADDR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
