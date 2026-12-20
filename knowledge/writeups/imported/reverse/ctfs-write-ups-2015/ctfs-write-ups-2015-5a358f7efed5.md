# Boston Key Party CTF 2015: Haymarket

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0C7EA28C49904FA0`
> Repository: ctfs/write-ups-2015
> Original path: boston-key-party-2015/reversing/haymarket/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/reversing/haymarket/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Boston Key Party 2015
**Difficulty:** 

## Description

by MrVaughan To solve this problem you first need to perform some reconaissance on identifying the type and strcuture of the punch cards. Some googling revealed this handy tool that was probably used to generate this challenge http://www.kloth.net/services/cardpunch.php First, the above tool was used to generate a legend of characters and determine the ecoding method. ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789 was input into the tool to generate a bit of a legend. http://www.kloth.net/services/pcard.php?punch2=ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789&code=DEC-029&unk=ignore&ccolor=yellow&t=png A manual decode of the first punch card did reveal some english text so it was concluded that the card was infa

## Concept

by MrVaughan To solve this problem you first need to perform some reconaissance on identifying the type and strcuture of the punch cards. Some googling revealed this handy tool that was probably used to generate this challenge http://www.kloth.net/services/cardpunch.php First, the above tool was used to generate a legend of characters and determine the ecoding method. ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789 was input into the tool to generate a bit of a legend. http://www.kloth.net/services/pcard.php?punch2=ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789&code=DEC-029&unk=ignore&ccolor=yellow&t=png A manual decode of the first punch card did reveal some english text so it was concluded that the card was infa

## Objective

Reproduce the documented solution for Boston Key Party CTF 2015: Haymarket and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python

## Phases

### analysis: Write-up

by MrVaughan To solve this problem you first need to perform some reconaissance on identifying the type and strcuture of the punch cards. Some googling revealed this handy tool that was probably used to generate this challenge http://www.kloth.net/services/cardpunch.php First, the above tool was used to generate a legend of characters and determine the ecoding method. ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789 was input into the tool to generate a bit of a legend. http://www.kloth.net/services/pcard.ph

```python
from PIL import Image

def decode(code):
    if code == ['0']: return '0'
    elif code == ['1']: return '1'
    elif code == ['2']: return '2'
    elif code == ['3']: return '3'
    elif code == ['4']: return '4'
    elif code == ['5']: return '5'
    elif code == ['6']: return '6'
    elif code == ['7']: return '7'
    elif code == ['8']: return '8'
    elif code == ['9']: return '9'
    elif code == ['12', '1']: return 'A'
    elif code == ['12', '2']: return 'B'
    elif code == ['12', '3']: return 'C'
    elif code == ['12', '4']: return 'D'
    elif code == ['12', '5']: return 'E'
    elif code == ['12', '6']: return 'F'
    elif code == ['12', '7']: return 'G'
    elif code == ['12', '8']: return 'H'
    elif code == ['12', '9']: return 'I'
    elif code == ['11', '1']: return 'J'
    elif code == ['11', '2']: return 'K'
    elif code == ['11', '3']: return 'L'
    elif code == ['11', '4']: return 'M'
    elif code == ['11', '5']: return 'N'
    elif code == ['11', '6']: return 'O'
    elif code == ['11', '7']: return 'P'
    elif code == ['11', '8']: return 'Q'
    elif code == ['11', '9']: return 'R'
    elif code == ['0', '1']: return '/'
    elif code == ['0', '2']: return 'S'
    elif code == ['0', '3']: return 'T'
    elif code == ['0', '4']: return 'U'
    elif code == ['0', '5']: return 'V'
    elif code == ['0', '6']: return 'W'
    elif code == ['0', '7']: return 'X'
    elif code == ['0', '8']: return 'Y'
    elif code == ['0', '9']: return 'Z'
    elif code == ['11', '2', '8']: return '!'
    elif code == ['4', '8']: return '@'
    elif code == ['3', '8']: return '#'
    elif code == ['11', '3', '8']: return '$'
    elif code == ['0', '4', '8']: return '%'
    elif code == ['12', '7', '8']: return '^'
    elif code == ['12']: return '&amp;'
    elif code == ['11', '4', '8']: return '*'
    elif code == ['12', '5', '8']: return '('
    elif code == ['11', '5', '8']: return ')'
    elif code == ['11']: return '-'
    elif code == ['6', '8']: return '='
    elif code == ['0', '5', '8']: return '_'
    elif code == ['0', '3', '8']: return ','
    elif code == ['12', '6', '8']: return '+'
    elif code == ['12', '2', '8']: return '['
    elif code == ['0', '2', '8']: return '['
    elif code == ['11', '6', '8']: return ';'
    elif code == ['0', '6', '8']: return '&gt;'
    elif code == ['5', '8']: return "'"
    elif code == ['2', '8']: return ':'
    elif code == ['7', '8']: return '"'
    elif code == ['11', '7', '8']: return ' '
    elif code == ['12', '3', '8']: return '.'
    elif code == ['12', '4', '8']: return '&lt;'
    else: return '?'

rows = ['12', '11', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
r_h = 20
r_w = 7
r_begin = [16, 21]
nCols = 80
nRows = 12

folder = "/path/to/folder"
for num in range(31):
    path = folder  +"/L"+ str(num+1) + ".png"
    im = Image.open(path)
    pix = im.load()
    code = []
    text = ""
    for c in range (80):
        for r in range (12):
            pos_h = r_begin[1] + r * r_h #+ 3
            pos_w = r_begin[0] + c * r_w # + 3
            if pix[pos_w, pos_h] == (20, 20, 20, 255):
                code.append(rows[r])
        if len(code) > 0:
            text += decode(code)
            code = []
    print text
```

**Expected:** revealed this handy tool that was probably used to generate this challenge http://www.

### analysis: Write-up (command 2)

by MrVaughan To solve this problem you first need to perform some reconaissance on identifying the type and strcuture of the punch cards. Some googling revealed this handy tool that was probably used to generate this challenge http://www.kloth.net/services/cardpunch.php First, the above tool was used to generate a legend of characters and determine the ecoding method. ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789 was input into the tool to generate a bit of a legend. http://www.kloth.net/services/pcard.ph

Documented artifact:
IDENTIFICATIONDIVISION.PROGRAM-ID.LETS-MAKE-A-DEAL.AUTHORMONTEHALPARIN.
DATADIVISION.WORKING-STORAGESECTION.01DOORCHOICES.02GOODDOOR
PIC9.02FIRSTCHOICEPIC9.02OPENDOORPIC9.02CH
ANGEDOORPIC9.01CURRENTDATE.02CURRENTYEARPIC9(4).02
CURRENTMONTHPIC99.02CURRENTDAYPIC99.01DAYOFYEAR.02
CURRENTMONTHFILLERPIC9(4).02YEARDAYPIC9(3).01
CURRENTTIME.02CURRENTHOURPIC99.02CURRENTMINUTEPIC99.
02CURRENTTENSPIC9.02CURRENTONESPIC9.02FILLER
PIC99.PROCEDUREDIVISION.DISPLAY'MH:WELCOMETOLETSMAKEADEAL'.DI
SPLAY'MH:THEREARETHREEDOORS.ONLYONEWITHTHEKEY'.ACCEPTCURRENTTIMEF
ROMTIME.IFCURRENTONES&lt;4SETGOODDOORTO1ELSEIFCURRENTONES&lt;7
SETGOODDOORTO2ELSESETGOODDOORTO3END-IFEND-IFDISPLA
Y'MH:YOUMAYONLYOPENONEDOOR.WHICHDOOR?'.IFCURRENTTENS=0ORCURRE
NTTENS=3SETFIRSTCHOICETO1.IFCURRENTTENS=1ORCURRENTTENS=4S
ETFIRSTCHOICETO2.IFCURRENTTENS=2ORCURRENTTENS=5SETFIRSTCHOICE
TO3.DISPLAY'PLAYER:IPICKDOOR'FIRSTCHOICE'.'IFFIRSTCHOICE=GOODDO
ORDISPLAY'MH:THATISANINTERESTINGCHOICEOFDOOR.'IFCURRENTTENS=
OR0ORC

**Expected:** revealed this handy tool that was probably used to generate this challenge http://www.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `boston-key-party-2015/reversing/haymarket/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/reversing/haymarket/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
