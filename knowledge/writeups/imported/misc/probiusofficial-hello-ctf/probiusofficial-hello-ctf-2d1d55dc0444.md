# 0x02

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B13BC6E4D57D49A`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-blockchain/Move/0x02.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-blockchain/Move/0x02.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hello CTF
**Difficulty:** 

## Description

Sui提供一个共享的Clock对象，地址为0x6。它是一个系统对象，会在一定时间更新数据，用来存储自Unix纪元以来的当前时间（以毫秒为单位）。 以下为Clock在源码中的定义：

## Concept

Sui提供一个共享的Clock对象，地址为0x6。它是一个系统对象，会在一定时间更新数据，用来存储自Unix纪元以来的当前时间（以毫秒为单位）。 以下为Clock在源码中的定义：

## Objective

Reproduce the documented solution for 0x02 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 介绍
- 例题
- 例题 (command 2)

## Phases

### analysis: 介绍

Sui提供一个共享的Clock对象，地址为0x6。它是一个系统对象，会在一定时间更新数据，用来存储自Unix纪元以来的当前时间（以毫秒为单位）。 以下为Clock在源码中的定义：

Documented artifact:
/// Singleton shared object that exposes time to Move calls. This
/// object is found at address 0x6, and can only be read (accessed
/// via an immutable reference) by entry functions.
///
/// Entry Functions that attempt to accept `Clock` by mutable
/// reference or value will fail to verify, and honest validators
/// will not sign or execute transactions that use `Clock` as an
/// input parameter, unless it is passed by immutable reference.
public struct Clock has key {
    id: UID,
    /// The clock's timestamp, which is set automatically by a
    /// system transaction every time consensus commits a
    /// schedule, or by `sui::clock::increment_for_testing` during
    /// testing.
    timestamp_ms: u64,
}

### analysis: 例题

接下来，考虑这么一个问题： 只有一次机会，唯有Clock对象中存储的时间戳对998244353取模后恰好为challenge.target才可夺旗有效。那么，我们该如何控制Clock？这是一个系统对象，想要人为干预控制并不现实，但是，我们可以从另一个角度来考虑解题。 从区块链浏览器上不难发现，Clock对象也是通过一次次调用来更新其中存储的值的。在Sui上，也并非所有交易都可以并行，尤其是当遇到同一个对象的时候。所以，我们可以额外编写一个判断的合约： 将solve和get_flag放在同一个PTB中组合成一笔交易，在这笔交易中，Clock对象的值将不发生变化。如果无法通过solve中的断言，那么整笔交易失败，并不会浪费challenge中的尝试次数；而一旦断言成功，即可一举夺旗。

Documented artifact:
module clock::clock;

use sui::clock::Clock;
use sui::event;

const ENoAttempts: u64 = 0;

public struct Challenge has key {
    id: UID,
    count: u8,
    target: u64
}

public struct Flag has copy, drop {
    owner: address,
    success: bool
}

fun init(ctx: &mut TxContext) {
    transfer::share_object(Challenge {
        id: object::new(ctx),
        count: 1,
        target: ctx.epoch()
    });
}

public fun check_timestamp(challenge: &Challenge, timestamp: u64): bool {
    timestamp % 998244353 == challenge.target
}

entry fun get_flag(challenge: &mut Challenge, clock: &Clock, ctx: &TxContext) {
    assert!(challenge.count > 0, ENoAttempts);
    challenge.count = 0;
    event::emit(Flag {
        owner: ctx.sender(),
        success: check_timestamp(challenge, clock.timestamp_ms())
    });
}

### analysis: 例题 (command 2)

接下来，考虑这么一个问题： 只有一次机会，唯有Clock对象中存储的时间戳对998244353取模后恰好为challenge.target才可夺旗有效。那么，我们该如何控制Clock？这是一个系统对象，想要人为干预控制并不现实，但是，我们可以从另一个角度来考虑解题。 从区块链浏览器上不难发现，Clock对象也是通过一次次调用来更新其中存储的值的。在Sui上，也并非所有交易都可以并行，尤其是当遇到同一个对象的时候。所以，我们可以额外编写一个判断的合约： 将solve和get_flag放在同一个PTB中组合成一笔交易，在这笔交易中，Clock对象的值将不发生变化。如果无法通过solve中的断言，那么整笔交易失败，并不会浪费challenge中的尝试次数；而一旦断言成功，即可一举夺旗。

Documented artifact:
module solve::solve;

use sui::clock::Clock;

use clock::clock::{Challenge, check_timestamp};

const ENotCorrectTimestamp: u64 = 0;

entry fun solve(challenge: &Challenge, clock: &Clock) {
    assert!(check_timestamp(challenge, clock.timestamp_ms()), ENotCorrectTimestamp);
}

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-blockchain/Move/0x02.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-blockchain/Move/0x02.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
