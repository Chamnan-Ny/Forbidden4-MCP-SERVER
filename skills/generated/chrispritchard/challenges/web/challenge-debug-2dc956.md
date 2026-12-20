---
id: challenge-debug-2dc956
name: Debug
description: Public tryhackme write-up for Debug.
category: web
triggers: [debug, deserialization, tryhackme]
tools: [nikto, file, hashcat]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: chrispritchard-ctf-writeups-537eae600dac
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Debug

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `chrispritchard-ctf-writeups-537eae600dac.json` (`TECH-D521DD62FC4A069F`)
**Source validation:** `imported`

## When to use

- Debug
- deserialization
- TryHackMe

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
message = "Message From : " . $NameArea . " || From Email : " . $EmailArea . " || Comment : " . $TextArea . "\n";

}

public function __destruct() {

file_put_contents(__DIR__ . '/' . $this->form_file,$this->message,FILE_APPEND);
echo 'Your submission has been successfully saved!';

}

}

// Leaving this for now... only for debug purposes... do not touch!

$debug = $_GET['debug'] ?? '';
$messageDebug = unserialize($debug);

$application = new FormSubmit;
$application -> SaveMessage();

?>
```

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: Dear James, As you may already know, we are soon planning to submit this machine to THM's CyberSecurity Platform! Crazy... Isn't it? But there's still one thing I'd like you to do, before the submission. Could you please make our ssh welcome message a bit more pretty... you know... something beautiful :D I gave you access to modify all these files :) Oh and one last thing... You gotta hurry up! We don't have much time left until the submission! Best Regards, root

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** total 44 drwxr-xr-x 2 root root 4096 Mar 10 18:38 . drwxr-xr-x 134 root root 12288 Mar 10 20:08 .. -rwxrwxr-x 1 root james 1220 Mar 10 18:32 00-header -rwxrwxr-x 1 root james 0 Mar 10 18:38 00-header.save -rwxrwxr-x 1 root james 1157 Jun 14 2016 10-help-text -rwxrwxr-x 1 root james 97 Dec 7 2018 90-updates-available -rwxrwxr-x 1 root james 299 Jul 22 2016 91-release-upgrade -rwxrwxr-x 1 root james 142 Dec 7 2018 98-fsck-at-reboot -rwxrwxr-x 1 root james 144 Dec 7 2018 98-reboot-required -rwxrwxr

## Placeholders to review

`FILE_APPEND`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
