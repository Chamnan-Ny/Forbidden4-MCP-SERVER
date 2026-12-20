---
id: challenge-macos-ruby-applications-injection-29bf86
name: macOS Ruby Applications Injection
description: Using this env variable it's possible to add new params to ruby whenever it gets executed. Although the param -e cannot be used to specify ruby code to execute, it's possible to use the params -I and -r to add a new folder to the libraries to load path and then specify a library to load. Create the library inject.rb in /tmp: {% code title="inject.rb" %} Create anywahere a ruby script like: {% code title="hello.rb" %} Then make an arbitrary ruby script load it with: Fun fact, it works even with param --disable-rubyopt: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Exp
category: misc
triggers: [macos ruby applications injection, general, unknown, macos, ruby, applications, injection]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-e2a753578e2d
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# macOS Ruby Applications Injection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-e2a753578e2d.json` (`TECH-FCCACD563516581F`)
**Source validation:** `imported`

## When to use

- macOS Ruby Applications Injection
- general
- Unknown

## Steps

### 1. RUBYOPT

Using this env variable it's possible to add new params to ruby whenever it gets executed. Although the param -e cannot be used to specify ruby code to execute, it's possible to use the params -I and -r to add a new folder to the libraries to load path and then specify a library to load. Create the library inject.rb in /tmp: {% code title="inject.rb" %} Create anywahere a ruby script like: {% code title="hello.rb" %} Then make an arbitrary ruby script load it with: Fun fact, it works even with p

```bash
puts `whoami`
```

### 2. RUBYOPT (command 2)

Using this env variable it's possible to add new params to ruby whenever it gets executed. Although the param -e cannot be used to specify ruby code to execute, it's possible to use the params -I and -r to add a new folder to the libraries to load path and then specify a library to load. Create the library inject.rb in /tmp: {% code title="inject.rb" %} Create anywahere a ruby script like: {% code title="hello.rb" %} Then make an arbitrary ruby script load it with: Fun fact, it works even with p

```bash
puts 'Hello, World!'
```

### 3. RUBYOPT (command 3)

Using this env variable it's possible to add new params to ruby whenever it gets executed. Although the param -e cannot be used to specify ruby code to execute, it's possible to use the params -I and -r to add a new folder to the libraries to load path and then specify a library to load. Create the library inject.rb in /tmp: {% code title="inject.rb" %} Create anywahere a ruby script like: {% code title="hello.rb" %} Then make an arbitrary ruby script load it with: Fun fact, it works even with p

```bash
RUBYOPT="-I/tmp -rinject" ruby hello.rb
```

## Placeholders to review

`RUBYOPT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
