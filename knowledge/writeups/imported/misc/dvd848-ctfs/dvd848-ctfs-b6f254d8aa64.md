# MissingKipod

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D455FDEEBB7C3A84`
> Repository: Dvd848/CTFs
> Original path: 2019_KipodAfterFree/MissingKipod.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_KipodAfterFree/MissingKipod.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2019 KipodAfterFree
**Difficulty:** 

## Description

This is the follow-up challenge for Dinary. In Dinary, we received an image composed of black and white pixels. When interpreted as binary, we were able to extract the following text: Hello World!, Yesterday my kipod went free and i can't find him! <REDACTED_FLAG> Maybe YOU can help me find my kipod? (his name is "Fibon") Hope you'll find him, he should go on a tour really soon. The hedgehog's name is "Fibon", short for "Fibonacci", so that must be related to the solution. First, we'll start by abstracting the access to the image bitmap to make traversal easier. We'll create a class that receives a logical index, extracts from the image the 8 pixels which correspond to that index, an

## Concept

This is the follow-up challenge for Dinary. In Dinary, we received an image composed of black and white pixels. When interpreted as binary, we were able to extract the following text: Hello World!, Yesterday my kipod went free and i can't find him! <REDACTED_FLAG> Maybe YOU can help me find my kipod? (his name is "Fibon") Hope you'll find him, he should go on a tour really soon. The hedgehog's name is "Fibon", short for "Fibonacci", so that must be related to the solution. First, we'll start by abstracting the access to the image bitmap to make traversal easier. We'll create a class that receives a logical index, extracts from the image the 8 pixels which correspond to that index, an

## Objective

Reproduce the documented solution for MissingKipod and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### exploitation: Solution

This is the follow-up challenge for Dinary. In Dinary, we received an image composed of black and white pixels. When interpreted as binary, we were able to extract the following text: Hello World!, Yesterday my kipod went free and i can't find him! <REDACTED_FLAG> Maybe YOU can help me find my kipod? (his name is "Fibon") Hope you'll find him, he should go on a tour really soon. The hedgehog's name is "Fibon", short for "Fibonacci", so that must be related to the solution. First, we'll s

```python
from PIL import Image

class BitImage(object):
    BITS_PER_BYTE = 8
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)

    def __init__(self, path_to_img):
        image = Image.open(path_to_img)
        self.width, self.height = image.size
        self.pixels = image.load()
        self.length = int(self.width * self.height / self.BITS_PER_BYTE)

    def __get_pixel(self, x, y):
        p = self.pixels[y,x]
        if p == self.WHITE:
            return 1
        elif p == self.BLACK:
            return 0
        else:
            raise Exception(f"Unexpected value {p}")

    def __getitem__(self, index):
        if index > self.length:
            raise IndexError(f"Index {index} out of bounds")
        x, y = divmod(index * self.BITS_PER_BYTE, self.width)

        byte = 0
        for i in range(self.BITS_PER_BYTE):
            byte |= (self.__get_pixel(x, y) << (self.BITS_PER_BYTE - 1 - i))
            y += 1
            if y == self.width:
                y = 0
                x += 1
        return byte

    def __len__(self):
         return self.length
```

### exploitation: Solution (command 2)

This is the follow-up challenge for Dinary. In Dinary, we received an image composed of black and white pixels. When interpreted as binary, we were able to extract the following text: Hello World!, Yesterday my kipod went free and i can't find him! <REDACTED_FLAG> Maybe YOU can help me find my kipod? (his name is "Fibon") Hope you'll find him, he should go on a tour really soon. The hedgehog's name is "Fibon", short for "Fibonacci", so that must be related to the solution. First, we'll s

```python
FLAG_PREFIX = "KAF{"

def get_next_fib():
    a = 0
    b = 1
    while True:
        yield a
        s = a + b
        a = b
        b = s

def check_flag(potential_flag):
    for a, b in zip(potential_flag, FLAG_PREFIX):
        if a != b:
            raise Exception(f"'{potential_flag}' is not a valid flag")
    return potential_flag[-1] == '}'

def main():
    bitimg = BitImage("dinary.png")
    for i in range(len(bitimg)):
        try:
            current_char = chr(bitimg[i])
            if current_char == FLAG_PREFIX[0]:
                index = i
                potential_flag = ""
                for offset in get_next_fib():
                    index += offset
                    c = chr(bitimg[index])
                    potential_flag += c
                    try:
                        if check_flag(potential_flag):
                            print(potential_flag)
                            return
                    except:
                        break
        except:
            pass

if __name__ == "__main__":
    main()
```

### exploitation: Solution (command 3)

This is the follow-up challenge for Dinary. In Dinary, we received an image composed of black and white pixels. When interpreted as binary, we were able to extract the following text: Hello World!, Yesterday my kipod went free and i can't find him! <REDACTED_FLAG> Maybe YOU can help me find my kipod? (his name is "Fibon") Hope you'll find him, he should go on a tour really soon. The hedgehog's name is "Fibon", short for "Fibonacci", so that must be related to the solution. First, we'll s

```bash
root@kali:/media/sf_CTFs/kaf/MissingKipod# python3 solve.py
<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_KipodAfterFree/MissingKipod.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_KipodAfterFree/MissingKipod.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
