# Shenzhen - Office

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-76113219B09DD3BB`
> Repository: Dvd848/CTFs
> Original path: 2021_GoogleCTF_BQ/6_Shenzhen_-_Office.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_GoogleCTF_BQ/6_Shenzhen_-_Office.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2021 GoogleCTF BQ
**Difficulty:** 

## Description

You’re exiting a crowded subway nearby the office that you are about to visit. You are showing the guards your ID and answering a couple of routine questions. They are not impressed, but the gate opens up and you can enter the area despite their doubt. You are not allowed to stroll freely on the company grounds, but are shown around by a woman that stares at you with a crooked smile. At last you're able to talk to the manager, a short man with a white robe and shades: "Greetings, AGENT, You must be thirsty after your long journey? No? You don’t mind if I’ll have something for myself, do you? Good! We have heard about the device that you possess, can I have a look at it. Hmm, it seems that it is encrypted. Help me break this quickly so that we can continue with the analysis." Challenge: To the moon (misc) This one is a doozie. We found this weird file on a memory stick with a post-it note

## Concept

You’re exiting a crowded subway nearby the office that you are about to visit. You are showing the guards your ID and answering a couple of routine questions. They are not impressed, but the gate opens up and you can enter the area despite their doubt. You are not allowed to stroll freely on the company grounds, but are shown around by a woman that stares at you with a crooked smile. At last you're able to talk to the manager, a short man with a white robe and shades: "Greetings, AGENT, You must be thirsty after your long journey? No? You don’t mind if I’ll have something for myself, do you? Good! We have heard about the device that you possess, can I have a look at it. Hmm, it seems that it is encrypted. Help me break this quickly so that we can continue with the analysis." Challenge: To the moon (misc) This one is a doozie. We found this weird file on a memory stick with a post-it note

## Objective

Reproduce the documented solution for Shenzhen - Office and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file, exiftool, dcode, git

## Phases

### exploitation: Solution

This challenge wasn't trivial and I got a few hints for it. Let's check the attached files: encodings: chall.txt (showing only beginning): Remember the first clue: *a weird base, much higher than base64*. There are only so many encodings larger than 64. Base65536 is one of them, and it turns out it can decode the file: We get: So this is a HEX encoding, let's decode it: We got a JPEG image: Using Google Images, this seems to be a famous painting by the geometric abstract art pioneer Piet Mondria

Documented artifact:
I made a super secret encoder. I remember using:
- a weird base, much higher than base64
- a language named after a painter
- a language that is the opposite of good
- a language that looks like a rainbow cat
- a language that is too vulgar to write here
- a language that ended in 'ary' but I don't remember the full name

I also use gzip and zlib (to compress the stuff) and I like hiding things in files...

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ file out1.bin
out1.bin: ASCII text, with very long lines, with no line terminators

┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ head -c 100 out1.bin
ffd8ffe000104a46494600010100000100010000ffe1816a4578696600004d4d002a000000080005011a0005000000010000

┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ cat out1.bin | sed 's/./&\n/g' | LC_COLLATE=C sort -u | tr -d '\n'
0123456789abcdef
...
┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ exiftool out2.jpg | grep Artist | head -c 100
Artist                          : zaeeaeeuewawaweeeuuwaawuwueeuwaawuwaaawuuuuwuwuuuwaawaawaaaawueuee
...
┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ nya/build/nya out7.bin
44069791842236318339754835611517411197996763224175638146152327576261155556504434524368692036497235878730956045631819369028779962487250855949078989053236728247283256437921529848838559386083284962739886542286471099903978797973321724071719864161957863462023134423337632536956911721037967986860229924446838704412877368133410513954459690914857118476365488649512402381882598803687633314972237707557780908735835695170446932

### exploitation: Solution (command 2)

This challenge wasn't trivial and I got a few hints for it. Let's check the attached files: encodings: chall.txt (showing only beginning): Remember the first clue: *a weird base, much higher than base64*. There are only so many encodings larger than 64. Base65536 is one of them, and it turns out it can decode the file: We get: So this is a HEX encoding, let's decode it: We got a JPEG image: Using Google Images, this seems to be a famous painting by the geometric abstract art pioneer Piet Mondria

```bash
┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office/download]
└─$ cat chall.txt| head -c 258
魦浤魦敥攰攱阴欴渴欴攰昰昰攰攰昰攰昰攰攰魦晥昸阶樴洷渶欶攰攰餴餴攰防攰攰攰洰攰樰昰阱攰樰攰攰攰昰攰攰攰阴昰霱攰樰攰攰攰昰攰攰攰朵昰洲攰栰攰攰攰昰攰昰攰攰昰霳攰朰攰攰昸洰攰攰
┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office/download]
└─$ xxd -g 1 chall.txt | head
00000000: e9 ad a6 e6 b5 a4 e9 ad a6 e6 95 a5 e6 94 b0 e6  ................
00000010: 94 b1 e9 98 b4 e6 ac b4 e6 b8 b4 e6 ac b4 e6 94  ................
00000020: b0 e6 98 b0 e6 98 b0 e6 94 b0 e6 94 b0 e6 98 b0  ................
00000030: e6 94 b0 e6 98 b0 e6 94 b0 e6 94 b0 e9 ad a6 e6  ................
00000040: 99 a5 e6 98 b8 e9 98 b6 e6 a8 b4 e6 b4 b7 e6 b8  ................
00000050: b6 e6 ac b6 e6 94 b0 e6 94 b0 e9 a4 b4 e9 a4 b4  ................
00000060: e6 94 b0 e9 98 b2 e6 94 b0 e6 94 b0 e6 94 b0 e6  ................
00000070: b4 b0 e6 94 b0 e6 a8 b0 e6 98 b0 e9 98 b1 e6 94  ................
00000080: b0 e6 a8 b0 e6 94 b0 e6 94 b0 e6 94 b0 e6 98 b0  ................
00000090: e6 94 b0 e6 94 b0 e6 94 b0 e9 98 b4 e6 98 b0 e9  ................
┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office/download]
└─$ wc -c chall.txt
261846 chall.txt
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ file out1.bin
out1.bin: ASCII text, with very long lines, with no line terminators

┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ head -c 100 out1.bin
ffd8ffe000104a46494600010100000100010000ffe1816a4578696600004d4d002a000000080005011a0005000000010000

┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ cat out1.bin | sed 's/./&\n/g' | LC_COLLATE=C sort -u | tr -d '\n'
0123456789abcdef
...
┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ exiftool out2.jpg | grep Artist | head -c 100
Artist                          : zaeeaeeuewawaweeeuuwaawuwueeuwaawuwaaawuuuuwuwuuuwaawaawaaaawueuee
...
┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ nya/build/nya out7.bin
44069791842236318339754835611517411197996763224175638146152327576261155556504434524368692036497235878730956045631819369028779962487250855949078989053236728247283256437921529848838559386083284962739886542286471099903978797973321724071719864161957863462023134423337632536956911721037967986860229924446838704412877368133410513954459690914857118476365488649512402381882598803687633314972237707557780908735835695170446932

### exploitation: Solution (command 3)

This challenge wasn't trivial and I got a few hints for it. Let's check the attached files: encodings: chall.txt (showing only beginning): Remember the first clue: *a weird base, much higher than base64*. There are only so many encodings larger than 64. Base65536 is one of them, and it turns out it can decode the file: We get: So this is a HEX encoding, let's decode it: We got a JPEG image: Using Google Images, this seems to be a famous painting by the geometric abstract art pioneer Piet Mondria

```python
>>> import base65536
>>> with open("download/chall.txt", encoding="utf8") as f, open("out1.bin", "wb") as o:
...     o.write(base65536.decode(f.read()))
...
174564
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ file out1.bin
out1.bin: ASCII text, with very long lines, with no line terminators

┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ head -c 100 out1.bin
ffd8ffe000104a46494600010100000100010000ffe1816a4578696600004d4d002a000000080005011a0005000000010000

┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ cat out1.bin | sed 's/./&\n/g' | LC_COLLATE=C sort -u | tr -d '\n'
0123456789abcdef
...
┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ exiftool out2.jpg | grep Artist | head -c 100
Artist                          : zaeeaeeuewawaweeeuuwaawuwueeuwaawuwaaawuuuuwuwuuuwaawaawaaaawueuee
...
┌──(user@kali)-[/media/sf_CTFs/google/6_Shenzhen_-_Office]
└─$ nya/build/nya out7.bin
44069791842236318339754835611517411197996763224175638146152327576261155556504434524368692036497235878730956045631819369028779962487250855949078989053236728247283256437921529848838559386083284962739886542286471099903978797973321724071719864161957863462023134423337632536956911721037967986860229924446838704412877368133410513954459690914857118476365488649512402381882598803687633314972237707557780908735835695170446932

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_GoogleCTF_BQ/6_Shenzhen_-_Office.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_GoogleCTF_BQ/6_Shenzhen_-_Office.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
