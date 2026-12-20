# 0x04

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0485BF58059B1636`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-blockchain/Move/0x04.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-blockchain/Move/0x04.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hello CTF
**Difficulty:** 

## Description

泛型可用于定义基于不同输入数据类型的函数和结构，例如标准库中的vector，允许你在多种类型多种情况下复用同一份实现。 对于一个泛型，模块std::type_name中提供了获取该类型相关信息的方法：get_address， get_module，基于此，还可以推得该泛型的名称。

## Concept

泛型可用于定义基于不同输入数据类型的函数和结构，例如标准库中的vector，允许你在多种类型多种情况下复用同一份实现。 对于一个泛型，模块std::type_name中提供了获取该类型相关信息的方法：get_address， get_module，基于此，还可以推得该泛型的名称。

## Objective

Reproduce the documented solution for 0x04 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 例题
- 例题 (command 2)
- 例题 (command 3)

## Phases

### analysis: 例题

接下来，考虑这么一个问题： coina.move: coinb.move: generics.move: withdraw需要传入两种与各自存款相同数量的币，但铸币函数mint看起来只可以被调用一次？ 观察函数get_coin_key可以发现，作为key的只是泛型T的结构名，所以可以构造同名的COINA和COINB来绕过检测，取空Supply中的所有余额，达成get_flag的条件。

Documented artifact:
module generics::coina;

use sui::coin;

public struct COINA has drop {}

fun init(otw: COINA, ctx: &mut TxContext) {
    let (treasury, metadata) = coin::create_currency(
        otw,
        6,
        b"COINA",
        b"COINA",
        b"COINA Coin",
        option::none(),
        ctx
    );
    transfer::public_share_object(treasury);
    transfer::public_freeze_object(metadata);
}

### analysis: 例题 (command 2)

接下来，考虑这么一个问题： coina.move: coinb.move: generics.move: withdraw需要传入两种与各自存款相同数量的币，但铸币函数mint看起来只可以被调用一次？ 观察函数get_coin_key可以发现，作为key的只是泛型T的结构名，所以可以构造同名的COINA和COINB来绕过检测，取空Supply中的所有余额，达成get_flag的条件。

Documented artifact:
module generics::coinb;

use sui::coin;

public struct COINB has drop {}

fun init(otw: COINB, ctx: &mut TxContext) {
    let (treasury, metadata) = coin::create_currency(
        otw,
        6,
        b"COINB",
        b"COINB",
        b"COINB Coin",
        option::none(),
        ctx
    );
    transfer::public_share_object(treasury);
    transfer::public_freeze_object(metadata);
}

### analysis: 例题 (command 3)

接下来，考虑这么一个问题： coina.move: coinb.move: generics.move: withdraw需要传入两种与各自存款相同数量的币，但铸币函数mint看起来只可以被调用一次？ 观察函数get_coin_key可以发现，作为key的只是泛型T的结构名，所以可以构造同名的COINA和COINB来绕过检测，取空Supply中的所有余额，达成get_flag的条件。

Documented artifact:
module generics::generics;

use std::string::String;
use std::type_name;
use sui::bag::{Self, Bag};
use sui::balance::{Self, Balance};
use sui::coin::{Coin, TreasuryCap};
use sui::event;
use sui::table::{Self, Table};

use generics::coina::COINA;
use generics::coinb::COINB;

const EAlreadyMinted: u64 = 0;
const ENotEnoughBalance: u64 = 1;
const ENotAllZero: u64 = 2;

public struct Treasury has store {
    records: Table,
    balance: Balance
}

public struct Supply has key {
    id: UID,
    treasury: Bag
}

public struct Flag has copy, drop {
    owner: address,
    success: bool
}

fun init(ctx: &mut TxContext) {
    transfer::share_object(Supply {
        id: object::new(ctx),
        treasury: bag::new(ctx)
    });
}

fun get_coin_key(): String {
    let type_name = type_name::get();
    let address_len = type_name.get_address().length();
    let module_len = type_name.get_module().length();
    let full_len = type_name.borrow_string().length();
    type_name.borrow_string().substring(address_len + module_len + 4, full_len).to_string()
}

fun deposit(supply: &mut Supply, coin: Coin, ctx: &mut TxContext) {
    let key = get_coin_key();

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-blockchain/Move/0x04.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-blockchain/Move/0x04.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
