# CSS

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC1B33A3BDBC59C6`
> Repository: justcatthefish/ctf-writeups
> Original path: 2023-04-14-PlaidCTF2023/rev_css/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/rev_css/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2023 04 14 PlaidCTF 2023
**Difficulty:** 

## Description

In this challenge the HTML file was provided that required entering a password. When correct password (flag) is entered then correct! message appeared. Each chosen letter resulted in a expansion of hidden div that increased overall height which was used to calculate position of several SVGs via CSS. The password were split into groups of 3 letters that controlled independent 4 SVGs - when the letters were set as expected then these images aligned in a such way that correct! message was displayed. It was possible to brute each group of 3 letters asynchronously, at first we've came with an idea to make this with a macro however it would take us in worst case scenario approx. 6 hours (in a sing

## Concept

In this challenge the HTML file was provided that required entering a password. When correct password (flag) is entered then correct! message appeared. Each chosen letter resulted in a expansion of hidden div that increased overall height which was used to calculate position of several SVGs via CSS. The password were split into groups of 3 letters that controlled independent 4 SVGs - when the letters were set as expected then these images aligned in a such way that correct! message was displayed. It was possible to brute each group of 3 letters asynchronously, at first we've came with an idea to make this with a macro however it would take us in worst case scenario approx. 6 hours (in a sing

## Objective

Reproduce the documented solution for CSS and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

In this challenge the HTML file was provided that required entering a password. When correct password (flag) is entered then correct! message appeared. Each chosen letter resulted in a expansion of hidden div that increased overall height which was used to calculate position of several SVGs via CSS. The password were split into groups of 3 letters that controlled independent 4 SVGs - when the letters were set as expected then these images aligned in a such way that correct! message was displayed

```javascript
function format_selector(selector, idx) {
    return selector.replace('%', ""+idx);
}

const alphabet = 'abcdefghijklmnopqrstuvwxyz_';

function set_character(position, c) {
    let block = Math.floor(position / 3);
    let selector = `body > div > div:nth-child(${9+block}) > div:nth-child(7) > details:nth-child(%)`;
    const cidx = 26-alphabet.indexOf(c);
    for (let i = 0; i = cidx;
        let elem = document.querySelector(format_selector(selector, 1 + i + 26*(position % 3)));
        if (!elem) {
            console.log(`not found: position=${position} c=${c}, i=${i}, selector=${format_selector(selector, 1 + i + 26*(position % 3))}`);
        }
        elem.open = b;
    }
}

async function iterate_opens2(timeout) {
    timeout = timeout || 1;
    let current_prefix = "";
    let next_block = Math.floor(current_prefix.length / 3);
    let start_div_block_idx = 9;
    for (let i = start_div_block_idx + next_block + 1; i  div > div:nth-child(${start_div_block_idx + next_block + 1})`).remove();
    }

    for (let i = 0; i  {
        if (idx  setTimeout(r, timeout));
        }
    }
    await f(current_prefix.length);
}

async function brute() {
    for (let x = 0; x  x;
                    let elem = document.querySelector(format_selector(selector, 1 + i));
                    if (!elem) {
                        console.log(`x: Not found: ${i}, ${format_selector(selector, 1+i)}`);
                    }
                    elem.open = b;
                }
                for (let i = 0; i  y;
                    let elem = document.querySelector(format_selector(selector, 1 + i + 26));
                    if (!elem) {
                        console.log(`y: Not found: ${i}, ${format_selector(selector, 1+i+26)}`);
                    }
                    elem.open = b;
                }
                for (let i = 0; i  z;
                    let elem = document.querySelector(format_selector(selector, 1 + i + 26*2));
                    if (!elem) {
                        console.log(`z: Not found: ${i}, ${format_selector(selector, 1+i+26*2)}`);
                    }
                    elem.open = b;
                }
                await new Promise(r => setTimeout(r, 5));
            }
        }
    }
}
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2023-04-14-PlaidCTF2023/rev_css/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/rev_css/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
