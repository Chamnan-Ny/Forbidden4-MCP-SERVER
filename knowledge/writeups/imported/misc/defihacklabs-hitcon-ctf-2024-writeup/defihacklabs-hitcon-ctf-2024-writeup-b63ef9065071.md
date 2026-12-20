# No-exit Room

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D5B75AABDDD04841`
> Repository: DeFiHackLabs/hitcon-ctf-2024-writeup
> Original path: writeup/noexitroom.md
> Source: https://github.com/DeFiHackLabs/hitcon-ctf-2024-writeup/blob/539fd42fe6adfaeabeacce8fa4a906785793a4f9/writeup/noexitroom.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The problem behind the challenge is a MPC protocol based on polynomial and lagrange interpolation. The challenge is an easy one so it was limited by only performing addition with given setup.

## Concept

The problem behind the challenge is a MPC protocol based on polynomial and lagrange interpolation. The challenge is an easy one so it was limited by only performing addition with given setup.

## Objective

Reproduce the documented solution for No-exit Room and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. prepare
- 1. prepare (command 2)
- 2. requesting for P(a), P(b) and P(c)
- 2. requesting for P(a), P(b) and P(c) (command 2)

## Phases

### analysis: 1. prepare

Alice, Bob and David had their own private input. They designed a polynomial which encoded their private input in x = 0. After that, the problem of calculating the sum will be transformed into P(0):

Documented artifact:
// Alice
private_input: 2

polynomial: A(x) = 2 - 3x + 1x^2

// Bob
private_input: 24

polynomial: B(x) = 24 - 14x + 2x^2

// David
private_input: 90

polynomial: C(x) = 90 - 11x + 3x^2

### analysis: 1. prepare (command 2)

Alice, Bob and David had their own private input. They designed a polynomial which encoded their private input in x = 0. After that, the problem of calculating the sum will be transformed into P(0):

Documented artifact:
polynomial: P(x) = A(x) + B(x) + C(x)
sum = P(0)

### analysis: 2. requesting for P(a), P(b) and P(c)

To get the quadratic polynomial P(x), we will need 3 point coordinates for interpolation. As a result, Alice picked a value $\alpha$ and requested for B($\alpha$) and C($\alpha$) and get the result of P($\alpha$), so did Bob and Daivd. Alice's part: Bob's part: David's part:

Documented artifact:
// Alice picked 1 for the value
alice.selfRequest(1)
alice.request(address(bob), 1);
alice.request(address(david), 1);

// P(1) = A(1) + B(1) + C(1)
// A(1)
int256 a_of_1 = alice.historyRequests(1);
// B(1)
int256 b_of_1 = bob.historyRequests(1);
// C(1)
int256 c_of_1 = david.historyRequests(1);

### analysis: 2. requesting for P(a), P(b) and P(c) (command 2)

To get the quadratic polynomial P(x), we will need 3 point coordinates for interpolation. As a result, Alice picked a value $\alpha$ and requested for B($\alpha$) and C($\alpha$) and get the result of P($\alpha$), so did Bob and Daivd. Alice's part: Bob's part: David's part:

Documented artifact:
// Bob picked 2 for the value
bob.selfRequest(2)
bob.request(address(alice), 2);
bob.request(address(david), 2);

// P(2) = A(2) + B(2) + C(2)
// A(2)
int256 a_of_2 = alice.historyRequests(2);
// B(2)
int256 b_of_2 = bob.historyRequests(2);
// C(2)
int256 c_of_2 = david.historyRequests(2);

### analysis: 2. requesting for P(a), P(b) and P(c) (command 3)

To get the quadratic polynomial P(x), we will need 3 point coordinates for interpolation. As a result, Alice picked a value $\alpha$ and requested for B($\alpha$) and C($\alpha$) and get the result of P($\alpha$), so did Bob and Daivd. Alice's part: Bob's part: David's part:

Documented artifact:
// David picked 3 for the value
david.selfRequest(3)
david.request(address(alice), 3);
david.request(address(bob), 3);

// P(3) = A(3) + B(3) + C(3)
// A(3)
int256 a_of_2 = alice.historyRequests(3);
// B(3)
int256 b_of_2 = bob.historyRequests(3);
// C(3)
int256 c_of_2 = david.historyRequests(3);

### analysis: 3. perform interpolation for P(x)

Now, there are P(1), P(2) and P(3) for perform interpolation for P(x).

Documented artifact:
int256 puzzle;
{
    int256[] memory xvs = new int256[](3);
    xvs[0] = 1;
    xvs[1] = 2;
    xvs[2] = 3;
    int256[] memory yvs = new int256[](3);
    yvs[0] = a_of_1 + b_of_1 + c_of_1; // P(1)
    yvs[1] = a_of_2 + b_of_2 + c_of_2; // P(2)
    yvs[2] = a_of_3 + b_of_3 + c_of_3; // P(3)

    // perform interpolation and evaluate with x=0
    puzzle = protocol.evaluateLagrange(xvs, yvs, 0);
    // puzzle is 116
}

## Source

- Repository: `DeFiHackLabs/hitcon-ctf-2024-writeup`
- Path: `writeup/noexitroom.md`
- Commit: `539fd42fe6adfaeabeacce8fa4a906785793a4f9`
- URL: https://github.com/DeFiHackLabs/hitcon-ctf-2024-writeup/blob/539fd42fe6adfaeabeacce8fa4a906785793a4f9/writeup/noexitroom.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
