# 0x03

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFDF7E55C93EAB31`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-blockchain/Move/0x03.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-blockchain/Move/0x03.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Hello CTF
**Difficulty:** 

## Description

在单笔交易中，可以创建的对象数量上限为2048，如果一笔交易尝试创建超过2048个对象，则该笔交易将被拒绝。 在单笔交易中，可以发出的事件数量上限为1024，如果一笔交易尝试发出超过1024个事件，则该笔交易将被拒绝。 每一笔交易都可以通过--gas-budget来设置交易费预算，如果当前交易超过了该预算，则该笔交易将被拒绝。 gas-budget并非一个必须的参数，如果不手动设置，则会有一个默认的上限。

## Concept

在单笔交易中，可以创建的对象数量上限为2048，如果一笔交易尝试创建超过2048个对象，则该笔交易将被拒绝。 在单笔交易中，可以发出的事件数量上限为1024，如果一笔交易尝试发出超过1024个事件，则该笔交易将被拒绝。 每一笔交易都可以通过--gas-budget来设置交易费预算，如果当前交易超过了该预算，则该笔交易将被拒绝。 gas-budget并非一个必须的参数，如果不手动设置，则会有一个默认的上限。

## Objective

Reproduce the documented solution for 0x03 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 例题
- Random

## Phases

### analysis: 例题

接下来，考虑这么一个问题： 重复调用，总有一次成功！！！但是，如果成功概率没这么高呢？或者合约限制了尝试次数呢？ 可以发现，失败的逻辑明显比成功的逻辑复杂，消耗的计算资源更大，将导致交易的gas费也相应提高，那么，就可以通过--gas-budget将预算设置为成功与失败之间，使得每一笔上链的交易都是能够得到success标记的。 另一个解决办法就是利用2048这个限制，因为失败的逻辑中会额外创建一个对象，虽然该对象最终被销毁，但是只需要在创建时超过了阈值，这笔交易就会失败。也就是说，我们需要另写一个合约，创建很多很多个对象，再组合get_flag为一个PTB，以此来达到目的。

Documented artifact:
module obj_gas::obj_gas;

use std::string::String;
use sui::event;
use sui::random::Random;

public struct FailureMark has key {
    id: UID
}

public struct Flag has copy, drop {
    owner: address,
    mark: String
}

entry fun get_flag(random: &Random, ctx: &mut TxContext) {
    let mut generator = random.new_generator(ctx);
    if (generator.generate_u8_in_range(1, 3) == generator.generate_u8_in_range(1, 3)) {
        event::emit(Flag {
            owner: ctx.sender(),
            mark: b"success".to_string()
        });
    } else {
        let failure_mark = FailureMark {
            id: object::new(ctx)
        };
        let mark = 'mark: {
            10u64.do!(|i| {
                object::id(&failure_mark).to_bytes()
                .map!(|byte| (generator.generate_u64() % ((byte as u64) + 1)) as u8)
                .try_to_string().do!(|str| if (i > 5) return 'mark str);
            });
            b"fail".to_string()
        };
        event::emit(Flag {
            owner: ctx.sender(),
            mark
        });
        let FailureMark { id } = failure_mark;
        id.delete();
    }
}

### analysis: Random

sui::random模块提供的生成安全随机性的功能，与Clock一样，都是由官方提供的系统对象，地址为0x8。 以下为Random在源码中的定义：

Documented artifact:
/// Singleton shared object which stores the global randomness state.
/// The actual state is stored in a versioned inner field.
public struct Random has key {
    id: UID,
    // The inner object must never be accessed outside this module as it could be used for accessing global
    // randomness via deserialization of RandomInner.
    inner: Versioned,
}

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-blockchain/Move/0x03.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-blockchain/Move/0x03.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
