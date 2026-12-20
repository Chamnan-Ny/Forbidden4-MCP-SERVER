# recover

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F14833A5E12E42C3`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/Testla/31-超 OI 的 Writeup 模拟器/recover.py
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/Testla/31-超%20OI%20的%20Writeup%20模拟器/recover.py
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

# Divisor must be odd number # In branch , y must become 0. # x * - ==  # x |   ==  # y *   ==  # y |   ==

## Concept

# Divisor must be odd number # In branch , y must become 0. # x * - ==  # x |   ==  # y *   ==  # y |   ==

## Objective

Use the documented recover script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- recover
- miscellaneous

## Phases

### analysis: Review the documented script

# Divisor must be odd number # In branch , y must become 0. # x * - ==  # x |   ==  # y *   ==  # y |   ==

**Expected:** The script's inputs and assumptions match the target.

### exploitation: recover

Run the documented recover script with challenge-specific values.

```python
def divide_64_bit(dividend: int, divisor: int) -> int:
    # Divisor must be odd number
    assert(divisor & 1)
    quotient = 0
    for position in range(64):
        power = 1  str:
    result = []
    for _ in range(8):
        result.append(chr(x % 2 ** 8))
        x >>= 8
    return ''.join(result)

def main() -> None:
    # In branch , y must become 0.
    # x * - == 
    # x |   == 
    # y *   == 
    # y |   == 
    xa = - + 2 ** 64
    xb = 
    x = divide_64_bit(xb, xa)
    assert(x * xa % 2 ** 64 == xb)
    assert((x |  ) == )
    ya =  + 2 ** 64
    yb = 
    y = divide_64_bit(yb, ya)
    assert(y * ya % 2 ** 64 == yb)
    assert((y |  ) == )

    for _ in range(13):
        # y = old_x
        # x = (old_x ^  | ) * old_y
        x, y = y, divide_64_bit(x, (y ^  | ))
    
    print(long_to_string_le(y) + long_to_string_le(x))

if __name__ == '__main__':
    main()

# <REDACTED_FLAG>
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/Testla/31-超 OI 的 Writeup 模拟器/recover.py`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/Testla/31-超%20OI%20的%20Writeup%20模拟器/recover.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
