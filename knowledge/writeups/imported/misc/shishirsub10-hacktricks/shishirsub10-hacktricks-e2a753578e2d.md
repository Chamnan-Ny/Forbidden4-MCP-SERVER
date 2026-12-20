# macOS Ruby Applications Injection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FCCACD563516581F`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ruby-applications-injection.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ruby-applications-injection.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Using this env variable it's possible to add new params to ruby whenever it gets executed. Although the param -e cannot be used to specify ruby code to execute, it's possible to use the params -I and -r to add a new folder to the libraries to load path and then specify a library to load. Create the library inject.rb in /tmp: {% code title="inject.rb" %} Create anywahere a ruby script like: {% code title="hello.rb" %} Then make an arbitrary ruby script load it with: Fun fact, it works even with param --disable-rubyopt: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or

## Concept

Using this env variable it's possible to add new params to ruby whenever it gets executed. Although the param -e cannot be used to specify ruby code to execute, it's possible to use the params -I and -r to add a new folder to the libraries to load path and then specify a library to load. Create the library inject.rb in /tmp: {% code title="inject.rb" %} Create anywahere a ruby script like: {% code title="hello.rb" %} Then make an arbitrary ruby script load it with: Fun fact, it works even with param --disable-rubyopt: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or

## Objective

Reproduce the documented solution for macOS Ruby Applications Injection and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- RUBYOPT
- RUBYOPT (command 2)
- RUBYOPT (command 3)

## Phases

### analysis: RUBYOPT

Using this env variable it's possible to add new params to ruby whenever it gets executed. Although the param -e cannot be used to specify ruby code to execute, it's possible to use the params -I and -r to add a new folder to the libraries to load path and then specify a library to load. Create the library inject.rb in /tmp: {% code title="inject.rb" %} Create anywahere a ruby script like: {% code title="hello.rb" %} Then make an arbitrary ruby script load it with: Fun fact, it works even with p

```ruby
puts `whoami`
```

### analysis: RUBYOPT (command 2)

Using this env variable it's possible to add new params to ruby whenever it gets executed. Although the param -e cannot be used to specify ruby code to execute, it's possible to use the params -I and -r to add a new folder to the libraries to load path and then specify a library to load. Create the library inject.rb in /tmp: {% code title="inject.rb" %} Create anywahere a ruby script like: {% code title="hello.rb" %} Then make an arbitrary ruby script load it with: Fun fact, it works even with p

```ruby
puts 'Hello, World!'
```

### analysis: RUBYOPT (command 3)

Using this env variable it's possible to add new params to ruby whenever it gets executed. Although the param -e cannot be used to specify ruby code to execute, it's possible to use the params -I and -r to add a new folder to the libraries to load path and then specify a library to load. Create the library inject.rb in /tmp: {% code title="inject.rb" %} Create anywahere a ruby script like: {% code title="hello.rb" %} Then make an arbitrary ruby script load it with: Fun fact, it works even with p

```bash
RUBYOPT="-I/tmp -rinject" ruby hello.rb
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ruby-applications-injection.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-proces-abuse/macos-ruby-applications-injection.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
