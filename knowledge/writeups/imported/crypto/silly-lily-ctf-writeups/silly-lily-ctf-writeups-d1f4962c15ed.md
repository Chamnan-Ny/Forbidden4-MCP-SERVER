# WhereTheDreamStarts2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CBCD7817F2E01AF6`
> Repository: silly-lily/CTF-Writeups
> Original path: 2026_gaslightCTF/Crypto/WhereTheDreamStarts2/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_gaslightCTF/Crypto/WhereTheDreamStarts2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2026 GaslightCTF
**Difficulty:** 

## Description

Musicians transpose keys regularly. Cryptanalysts transpose columns regularly. Keylength: key of cipher in Where the dream starts 1 Keyword: ascii_lowercase[:keylength] Challenge Files: output.txt

## Concept

Musicians transpose keys regularly. Cryptanalysts transpose columns regularly. Keylength: key of cipher in Where the dream starts 1 Keyword: ascii_lowercase[:keylength] Challenge Files: output.txt

## Objective

Reproduce the documented solution for WhereTheDreamStarts2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reconstructing the Grid
- Reconstructing the Plaintext
- Flag
- Flag (command 2)

## Tools

python

## Phases

### recon: Reconstructing the Grid

In Where the Dream Starts 1, the key is 3. So we set our keylength to 3 and our keyword to abc. Now since a < b < c the order that the columns were read in to create the ciphertext was $\{1,2,3\}$. Now we have the order that every letter in the grid was read: Using this order, we can place the corresponding index of ct into the grid, allowing us to reconstruct the grid:

**Expected:** ['a', 'b', 'c']
['1', '2', '3']

[0, 19, 38]
[1, 20, 39]
[2, 21, 40]
[3, 22, 41]
[4, 23, 42]
[5, 24, 43]
[6, 25, 44]
[7, 26, 45]
[8, 27, 46]
[9, 28, 47]
[10, 29, 48]
[11, 30, 49]
[12, 31, 50]
[13, 32, 51]
[14, 33, 52]
[15, 34, 53]
[16, 35, 54]
[17, 36, 55]
[18, 37, 56]

### recon: Reconstructing the Plaintext

To create the grid from the plaintext message, each letter of the message was read in the order: We need to read the letters of the grid in this order to get the plaintext message:

**Expected:** ['0', '1', '2']
['3', '4', '5']
['6', '7', '8']
['9', '10', '11']
['12', '13', '14']
['15', '16', '17']
['18', '19', '20']
['21', '22', '23']
['24', '25', '26']
['27', '28', '29']
['30', '31', '32']
['33', '34', '35']
['36', '37', '38']
['39', '40', '41']
['42', '43', '44']
['45', '46', '47']
['48', '49', '50']
['51', '52', '53']
['54', '55', '56']

### flag_recovery: Flag

<REDACTED_FLAG> We can use python to create functions that construct a grid and read it to get the flag. First we make a double array for the grid. Then we make a list column_order which stores the order that we fill the the columns. Next we fill the grid column by column: Once the grid is filled, we read row by row it to get the flag:

```python
# soln.py make_grid()
keylength = len(keyword)

grid = [[''] * keylength for _ in range(len(ct)//keylength)]

column_order = list(map(lambda x: sorted(keyword).index(x), list(keyword)))
ct_index = 0

for j in range(0,keylength): # Column

    j = column_order[j]

    for i in range(0, (len(ct)//keylength)): # Row

        grid[i][j] = ct[ct_index]
        ct_index+=1

return grid
```

### flag_recovery: Flag (command 2)

<REDACTED_FLAG> We can use python to create functions that construct a grid and read it to get the flag. First we make a double array for the grid. Then we make a list column_order which stores the order that we fill the the columns. Next we fill the grid column by column: Once the grid is filled, we read row by row it to get the flag:

```python
# soln.py read_grid(grid)
 pt = ""
c = 0
for i in range(0, (len(ct)//keylength)): # Row
    for j in range(0,keylength): # Column

        pt+=grid[i][j]
        c+=1

return pt
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2026_gaslightCTF/Crypto/WhereTheDreamStarts2/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_gaslightCTF/Crypto/WhereTheDreamStarts2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
