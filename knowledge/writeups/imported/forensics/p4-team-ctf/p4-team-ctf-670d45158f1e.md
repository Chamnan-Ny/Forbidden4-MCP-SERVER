# Combo 100 (forensics/osint/re, 100p, ? solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5BB7C4B93EB346C8`
> Repository: p4-team/ctf
> Original path: 2019-09-07-trendmicro-quals/combo_100/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-09-07-trendmicro-quals/combo_100/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** 2019 09 07 Trendmicro Quals
**Difficulty:** 

## Description

Public 2019 09 07 trendmicro quals write-up for Combo 100 (forensics/osint/re, 100p, ? solved).

## Concept

Public 2019 09 07 trendmicro quals write-up for Combo 100 (forensics/osint/re, 100p, ? solved).

## Objective

Reproduce the documented solution for Combo 100 (forensics/osint/re, 100p, ? solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Hi James,

Hey! It's been a while! By the way, remember the fishing trip we went to 
last month, I took some pictures.
Here take a look, I attached one.

Regards,
Bond

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```text
Hi Bond,

Nice picture! Better remember the EXACT place where that picture was taken. 
You may want to check the lodging we took when we went there. I left a very
important note for that thing we've discussed from our fishing trip... which
I also attached.

Regards,
James
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Hi James,

Got the note. Was it supposed to be a gift? Now, I need to know how to make 
this thing work.
For that, I have to know where to find you, could you give me some 
directions?

Regards,
Bond

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
Hi Bond,

Sure thing. Let's meet then, but I am traveling across Europe man... a
Europe Tour!! 
First, I visited NORWAY, you need to stop by there too, the place is so
great! 
After seeing the sights there, I remembered that I needed to drop some
things in LATVIA, but in order to go there, I need to cut across SWEDEN to
get there quicker.
That is very important because you will only see the direction to LATVIA if
you go right in the MIDDLE of SWEDEN.
After that, I have to travel all the way to BELARUS, I left my keys there.
Or maybe I can just ask FRANCE to fetch it for me so we can go meet in
LITHUANIA much earlier.

Regards,
James

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def main():
    data = open("Norway.html").read()
    print("".join(data.split("Sweden")[1::2]).decode("rot13").replace(":","\n"))

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-09-07-trendmicro-quals/combo_100/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-09-07-trendmicro-quals/combo_100/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
