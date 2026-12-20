# number place (misc 150)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-95BC70E58F13A60F`
> Repository: p4-team/ctf
> Original path: 2016-10-23-ectf/misc_150/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-10-23-ectf/misc_150/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2016 10 23 Ectf
**Difficulty:** 

## Description

Public 2016 10 23 ectf write-up for number place (misc 150).

## Concept

Public 2016 10 23 ectf write-up for number place (misc 150).

## Objective

Reproduce the documented solution for number place (misc 150) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** .418.5..9..9.7..58.3............26..3...6..25...5...97.....69.2.1..4......7......

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import base64
import socket
import re
from time import sleep

def findNextCellToFill(grid, i, j):
    for x in range(i, 9):
        for y in range(j, 9):
            if grid[x][y] == 0:
                return x, y
    for x in range(0, 9):
        for y in range(0, 9):
            if grid[x][y] == 0:
                return x, y
    return -1, -1

def isValid(grid, i, j, e):
    rowOk = all([e != grid[i][x] for x in range(9)])
    if rowOk:
        columnOk = all([e != grid[x][j] for x in range(9)])
        if columnOk:
            # finding the top left x,y co-ordinates of the section containing the i,j cell
            secTopX, secTopY = 3 * (i / 3), 3 * (j / 3)
            for x in range(secTopX, secTopX + 3):
                for y in range(secTopY, secTopY + 3):
                    if grid[x][y] == e:
                        return False
            return True
    return False

def solveSudoku(grid, i=0, j=0):
    i, j = findNextCellToFill(grid, i, j)
    if i == -1:
        return True
    for e in range(1, 10):
        if isValid(grid, i, j, e):
            grid[i][j] = e
            if solveSudoku(grid, i, j):
                return True
            # Undo the current cell for backtracking
            grid[i][j] = 0
    return False

def stringify(arrays):
    return "".join("".join([str(c) for c in x]) for x in arrays)

def solve(s):
    arrays = [[int(c) for c in s[i * 9:(i + 1) * 9]] for i in range(9)]
    solveSudoku(arrays)
    result = stringify(arrays)
    return result

def parse_bin(s):
    bins = re.findall("\(.+?\)", s)
    for found in bins:
        s = s.replace(found, str(int(found[1:-1], 2)))
    return s

def parse_base64(s):
    bins = re.findall("\[.+?\]", s)
    for found in bins:
        s = s.replace(found, str(base64.b64decode(found[1:-1])))
    return s

def parse_roman(s):
    s = s.replace('', '1')
    s = s.replace('', '2')
    s = s.replace('', '3')
    s = s.replace('', '4')
    s = s.replace('', '5')
    s = s.replace('', '6')
    s = s.replace('', '7')
    s = s.replace('', '8')
    s = s.replace('', '9')
    return s

def parse(s):
    s = s.replace('.', '0')
    s = parse_roman(s)
    s = parse_bin(s)
    s = parse_base64(s)
    return s

def main():
    url = '{target_ip}'
    port = 10101
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((url, port))
    while True:
        sleep(1)
        received = s.recv(9999)[:-1]
        print(received)
        received = parse(received)
        result = solve(received)
        print(result)
        s.sendall(result + "\n")

main()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** .418.5..9..9.7..58.3............26..3...6..25...5...97.....69.2.1..4......7......

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
import base64
import socket
import re
from time import sleep

def findNextCellToFill(grid, i, j):
    for x in range(i, 9):
        for y in range(j, 9):
            if grid[x][y] == 0:
                return x, y
    for x in range(0, 9):
        for y in range(0, 9):
            if grid[x][y] == 0:
                return x, y
    return -1, -1

def isValid(grid, i, j, e):
    rowOk = all([e != grid[i][x] for x in range(9)])
    if rowOk:
        columnOk = all([e != grid[x][j] for x in range(9)])
        if columnOk:
            # finding the top left x,y co-ordinates of the section containing the i,j cell
            secTopX, secTopY = 3 * (i / 3), 3 * (j / 3)
            for x in range(secTopX, secTopX + 3):
                for y in range(secTopY, secTopY + 3):
                    if grid[x][y] == e:
                        return False
            return True
    return False

def solveSudoku(grid, i=0, j=0):
    i, j = findNextCellToFill(grid, i, j)
    if i == -1:
        return True
    for e in range(1, 10):
        if isValid(grid, i, j, e):
            grid[i][j] = e
            if solveSudoku(grid, i, j):
                return True
            # Undo the current cell for backtracking
            grid[i][j] = 0
    return False

def stringify(arrays):
    return "".join("".join([str(c) for c in x]) for x in arrays)

def solve(s):
    arrays = [[int(c) for c in s[i * 9:(i + 1) * 9]] for i in range(9)]
    solveSudoku(arrays)
    result = stringify(arrays)
    return result

def parse_bin(s):
    bins = re.findall("\(.+?\)", s)
    for found in bins:
        s = s.replace(found, str(int(found[1:-1], 2)))
    return s

def parse_base64(s):
    bins = re.findall("\[.+?\]", s)
    for found in bins:
        s = s.replace(found, str(base64.b64decode(found[1:-1])))
    return s

def parse_roman(s):
    s = s.replace('', '1')
    s = s.replace('', '2')
    s = s.replace('', '3')
    s = s.replace('', '4')
    s = s.replace('', '5')
    s = s.replace('', '6')
    s = s.replace('', '7')
    s = s.replace('', '8')
    s = s.replace('', '9')
    return s

def parse(s):
    s = s.replace('.', '0')
    s = parse_roman(s)
    s = parse_bin(s)
    s = parse_base64(s)
    return s

def main():
    url = '{target_ip}'
    port = 10101
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((url, port))
    while True:
        sleep(1)
        received = s.recv(9999)[:-1]
        print(received)
        received = parse(received)
        result = solve(received)
        print(result)
        s.sendall(result + "\n")

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-10-23-ectf/misc_150/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-10-23-ectf/misc_150/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
