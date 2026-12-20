# game$ay - RevPwn, 250 points (31 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80CDB464028402D2`
> Repository: pwning/public-writeup
> Original path: codegate2024/revpwn_gamesay/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2024/revpwn_gamesay/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Codegate 2024
**Difficulty:** 

## Description

The game console consists of 5 machines, each running in its own thread. Machine 0 is the privileged machine, and has preset code that it runs. For machines 1~4, initally there is no code for them to run. You have options to run all the machines that have code, run one machine, add code, or delete code (you cannot delete code in machine 0). Each machine also has a queue associated with them, which are read/writeable by itself and other machines (machine 0's queue is, however, not accessible by other machines). Code is run by the interpreter, which is for a custom language that has a C-like syntax but with python-like functionality - notably, various built-in functions from python are, well,

## Concept

The game console consists of 5 machines, each running in its own thread. Machine 0 is the privileged machine, and has preset code that it runs. For machines 1~4, initally there is no code for them to run. You have options to run all the machines that have code, run one machine, add code, or delete code (you cannot delete code in machine 0). Each machine also has a queue associated with them, which are read/writeable by itself and other machines (machine 0's queue is, however, not accessible by other machines). Code is run by the interpreter, which is for a custom language that has a C-like syntax but with python-like functionality - notably, various built-in functions from python are, well,

## Objective

Reproduce the documented solution for game$ay - RevPwn, 250 points (31 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reversing
- Exploitation

## Tools

netcat, python

## Phases

### analysis: Reversing

The game console consists of 5 machines, each running in its own thread. Machine 0 is the privileged machine, and has preset code that it runs. For machines 1~4, initally there is no code for them to run. You have options to run all the machines that have code, run one machine, add code, or delete code (you cannot delete code in machine 0). Each machine also has a queue associated with them, which are read/writeable by itself and other machines (machine 0's queue is, however, not accessible by o

```python
def main() -> int:
    while 1:
        func_list: list = [Draw_result, Player_result, Dealer_result]
        beh: list = []
        beh_func: pointer = None
        pwrite(0, func_list)
        deck: list = initializeDeck()
        hands: list = dealCards(deck)
        playerHand: list = hands[0]
        dealerHand: list = hands[1]
        print('[Dealer]\n')
        ShowCard(dealerHand)
        print('\n[Player]\n')
        ShowCard(playerHand)
        print('\n')
        cardsToReplace: list = get_user_input()
        replaceCards(playerHand, deck, cardsToReplace)
        print('\n[Dealer]\n')
        ShowCard(dealerHand)
        print('\n[Player - Card changed]\n')
        ShowCard(playerHand)
        winner: int = determineWinner(playerHand, dealerHand)
        beh = pread(0)
        beh_func = beh[winner]
        beh_func()
        sleep(3.0)
        pwrite(0, func_list)
```

**Expected:** returns the item off of the queue of that machine.

### exploitation: Exploitation

There's a bug in pread and pwrite, where the permission check is done by node.arguments[0].value == str(0) and machine_id != 0. This checks whether value field of the first argument (target machine ID) as a Node in the AST is "0". Since the interpreted result of the first argument is later used as an index to find the matching queue, it has to end up being interpreted as 0 but not have the value field be "0". Most primitive types can't have this property and expressions with operators don't even

```c
func flage() int {
    print(flag());
}

func main() int {
    while true {
        pwrite((0+0), [flage, flage, flage]);
    }
    return 0;
}
main();
```

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2024/revpwn_gamesay/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2024/revpwn_gamesay/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
