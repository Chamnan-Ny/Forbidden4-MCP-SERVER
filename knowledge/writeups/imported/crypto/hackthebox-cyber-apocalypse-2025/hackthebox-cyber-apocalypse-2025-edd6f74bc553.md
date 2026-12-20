# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0B7AA1F8AAC222B5`
> Repository: hackthebox/cyber-apocalypse-2025
> Original path: crypto/Traces/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Traces/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Cyber Apocalypse 2025
**Difficulty:** 

## Description

Traces ​ 4th March 2025 ​ Prepared By: rasti ​ Challenge Author: rasti ​ Difficulty: Very Easy ​ Classification: Official

## Concept

Let us start by printing the application help menu. and the main loop of the application that runs until we choose to quit. This application is a minimal implementation of the famous IRC protocol which supports only a few basic commands. The interesting commands are LIST, NAMES and JOIN. The list command, as the name implies, lists all the channels in this server. The names command accepts a channel name as argument and lists the members of this channel, unless it is a private channel that requires key to join. Finally, the join command accepts two arguments; one mandatory, which is the channel to join and an optional one which is the channel's authentication key, in case it is a private cha

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basic knowledge of Python source code analysis
- Good knowledge of how the XOR operation works
- Basic knowledge of how AES works in CTR mode

## Tools

netcat, python, file

## Phases

### exploitation: Source code analysis

Let us start by printing the application help menu. and the main loop of the application that runs until we choose to quit. This application is a minimal implementation of the famous IRC protocol which supports only a few basic commands. The interesting commands are LIST, NAMES and JOIN. The list command, as the name implies, lists all the channels in this server. The names command accepts a channel name as argument and lists the members of this channel, unless it is a private channel that requi

```python
def display_help(self):
    print()
    print('AVAILABLE COMMANDS:\n')
    bold('- HELP')
    print('\tDisplay this help menu.')
    bold('- JOIN # ')
    print('\tConnect to channel # with the optional key .')
    bold('- LIST')
    print('\tDisplay a list of all the channels in this server.')
    bold('- NAMES #')
    print('\tDisplay a list of all the members of the channel #.')
    bold('- QUIT')
    print('\tDisconnect from the current server.')
```

### exploitation: Source code analysis (command 2)

Let us start by printing the application help menu. and the main loop of the application that runs until we choose to quit. This application is a minimal implementation of the famous IRC protocol which supports only a few basic commands. The interesting commands are LIST, NAMES and JOIN. The list command, as the name implies, lists all the channels in this server. The names command accepts a channel name as argument and lists the members of this channel, unless it is a private channel that requi

```python
def process_input(self, inp):
    args = inp.split()
    cmd = args[0].upper() if args else None

    if cmd == 'JOIN':
        self.join_channel(args)
    elif cmd == 'LIST':
        self.list_channels()
    elif cmd == 'NAMES':
        self.list_channel_members(args)
    elif cmd == 'HELP':
        self.display_help()
    elif cmd == 'QUIT':
        ok('[!] Thanks for using MiniIRC.')
        return True
    else:
        err('[-] Unknown command.')

server = MiniIRCServer('irc.hackthebox.eu', 31337)

exit_ = False
while not exit_:
    menu()
    inp = input('> ')
    exit_ = server.process_input(inp)
    if exit_:
        break
```

### exploitation: Source code analysis (command 3)

Let us start by printing the application help menu. and the main loop of the application that runs until we choose to quit. This application is a minimal implementation of the famous IRC protocol which supports only a few basic commands. The interesting commands are LIST, NAMES and JOIN. The list command, as the name implies, lists all the channels in this server. The names command accepts a channel name as argument and lists the members of this channel, unless it is a private channel that requi

```python
def list_channels(self):
    bold(f'\n{"*"*10} LIST OF AVAILABLE CHANNELS {"*"*10}\n')
    for i, channel in enumerate(CHANNELS.keys()):
        ok(f'{i+1}. #{channel}')
    bold('\n'+'*'*48)
```

## Source

- Repository: `hackthebox/cyber-apocalypse-2025`
- Path: `crypto/Traces/README.md`
- Commit: `843bdcc55112c5b68b05b5fe706fbbb1dad9b551`
- URL: https://github.com/hackthebox/cyber-apocalypse-2025/blob/843bdcc55112c5b68b05b5fe706fbbb1dad9b551/crypto/Traces/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
