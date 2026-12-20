# 0x01

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E6E3ADE9A7638BEC`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-blockchain/Move/0x01.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-blockchain/Move/0x01.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hello CTF
**Difficulty:** 

## Description

在Sui上，每项资产都有它的归属，这个概念与现实世界一致 —— 你拥有一部手机、一台电脑、一辆豪车、一栋别墅...同样的，你也可以拥有一项数字资产，你对该资产全权掌控。但是，一旦资产被转移，之前的所有者就完全失去了对该资产的控制权。 对这个账户独享的所有权的概念进行适当延伸，就可以构造出一种权限控制的方法：在合约中定义一个名为AdminCap的对象，它可以有一个也可以有多个，但是只有被认可的用户才会拥有这个对象，然后在敏感操作的函数中传入该对象进行权限验证... 以下是一个简单的例子： 没错，你只需要把AdminCap传入，不需要做任何显式操作，它会自动对你传入的对象进行类型判断：。

## Concept

在Sui上，每项资产都有它的归属，这个概念与现实世界一致 —— 你拥有一部手机、一台电脑、一辆豪车、一栋别墅...同样的，你也可以拥有一项数字资产，你对该资产全权掌控。但是，一旦资产被转移，之前的所有者就完全失去了对该资产的控制权。 对这个账户独享的所有权的概念进行适当延伸，就可以构造出一种权限控制的方法：在合约中定义一个名为AdminCap的对象，它可以有一个也可以有多个，但是只有被认可的用户才会拥有这个对象，然后在敏感操作的函数中传入该对象进行权限验证... 以下是一个简单的例子： 没错，你只需要把AdminCap传入，不需要做任何显式操作，它会自动对你传入的对象进行类型判断：。

## Objective

Reproduce the documented solution for 0x01 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 介绍
- 例题

## Phases

### analysis: 介绍

在Sui上，每项资产都有它的归属，这个概念与现实世界一致 —— 你拥有一部手机、一台电脑、一辆豪车、一栋别墅...同样的，你也可以拥有一项数字资产，你对该资产全权掌控。但是，一旦资产被转移，之前的所有者就完全失去了对该资产的控制权。 对这个账户独享的所有权的概念进行适当延伸，就可以构造出一种权限控制的方法：在合约中定义一个名为AdminCap的对象，它可以有一个也可以有多个，但是只有被认可的用户才会拥有这个对象，然后在敏感操作的函数中传入该对象进行权限验证... 以下是一个简单的例子： 没错，你只需要把AdminCap传入，不需要做任何显式操作，它会自动对你传入的对象进行类型判断：。

Documented artifact:
module admin::admin;

public struct AdminCap has key {
    id: UID
}

fun init(ctx: &mut TxContext) {
    transfer::transfer(AdminCap {
        id: object::new(ctx)
    }, ctx.sender());
}

public fun sensitive_operation(_: &AdminCap) {
    // do something...
}

### analysis: 例题

接下来，考虑这么一个问题： 按照前文所述，在调用函数时会自动对传入的对象进行类型判断，而唯一的Publisher已经转移给了该合约的发布者，那么该如何破局夺旗？ 前文也提到，是简单类型判断的依据，那么Publisher从何而来 —— sui::package::Publisher！！！换句话说，每一个Publisher（不同模块甚至是不同合约），都可以通过该例题的校验！！！ 所以，对于这道例题而言，想要夺旗，只需要自己发布并得到一个Publisher，用它来get_flag。 那么，Publisher真的无法用来做权限控制吗？ 在sui::package模块中，提供了两个函数：from_package和from_module，需要根据实际情况手动调用进行断言。但对权限控制而言，直接使用Publisher局限性非常大，不如自己构造一个AdminCap灵活且更具扩展性。

Documented artifact:
module admin::admin;

use sui::event;
use sui::package::{Self, Publisher};

// 一次性见证者结构，结构名是模块名的全大写，只有在`init`中使用
public struct ADMIN has drop {}

public struct Flag has copy, drop {
    user: address,
    success: bool
}

// 仅在发布上链时自动调用一次
fun init(otw: ADMIN, ctx: &mut TxContext) {
    // 使用一次性见证者`ADMIN`，创建`Publisher`并转移其所有权给发布者
    // 每个模块都可以生成模块对应的`Publisher`
    package::claim_and_keep(otw, ctx);
}

// 尝试使用`Publisher`进行权限控制，阻止夺旗
public fun get_flag(_: &Publisher, ctx: &TxContext) {
    event::emit(Flag {
        user: ctx.sender(),
        success: true
    });
}

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-blockchain/Move/0x01.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-blockchain/Move/0x01.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
