# Uninitialized Storage Pointer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35605DB6D59250D5`
> Repository: ctf-wiki/ctf-wiki
> Original path: docs/zh/docs/blockchain/ethereum/attacks/uninitialized-storage-pointer.md
> Source: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/blockchain/ethereum/attacks/uninitialized-storage-pointer.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Wiki
**Difficulty:** 

## Description

未初始化的存储指针是指在 EVM 中未进行初始化的 storage 变量，这个变量会指向其他变量的区域，从而更改其他变量的值。

## Concept

未初始化的存储指针是指在 EVM 中未进行初始化的 storage 变量，这个变量会指向其他变量的区域，从而更改其他变量的值。

## Objective

Reproduce the documented solution for Uninitialized Storage Pointer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 典型例子
- 典型例子 (command 2)
- 典型例子 (command 3)
- 2019 BalsnCTF Bank

## Phases

### analysis: 典型例子

我们来看下面这个例子： 将这份代码放入 Remix 中，它会提示 Uninitialized Storage Pointer： 在我们部署后，首先使用 setValue 函数将 a 和 b 的值分别设为 1 和 0x10aA1C20aD710B823f8c1508cfC12D5d1199117E，可以从交易中发现设置成功： 然后我们调用 attack 函数，传入的 _value 和 _addr 值分别为 2 和 0xa3b0D4BBF17F38e00F68Ce73f81D122FB1374ff6，可以从交易中发现 a 和 b 被传入的 _value 和 _addr 值覆盖了： 这个例子的修复方案是使用 mapping 进行结构体的初始化，并使用 storage 进行拷贝： 不仅仅是 struct 会遇到这个问题，数组也有同样的问题。我们来看下面的另一个例子： 将这份代码放入 Remix 中，它也会提示 Uninitialized Storage Pointer： 在我们部署后，首先使用 setValue 函数将 a 的值设为 1，可以从交易中发现设置成功： 然后我们调用 attack

Documented artifact:
pragma solidity ^0.4.24;

contract example1{
    uint public a;
    address public b;

    struct Wallet{
        uint value;
        address addr;
    }

    function setValue(uint _a,address _b) public {
        a = _a;
        b = _b;
    }

    function attack(uint _value, address _addr) public {
        Wallet wallet;
        wallet.value = _value;
        wallet.addr = _addr;
    }
}

### analysis: 典型例子 (command 2)

我们来看下面这个例子： 将这份代码放入 Remix 中，它会提示 Uninitialized Storage Pointer： 在我们部署后，首先使用 setValue 函数将 a 和 b 的值分别设为 1 和 0x10aA1C20aD710B823f8c1508cfC12D5d1199117E，可以从交易中发现设置成功： 然后我们调用 attack 函数，传入的 _value 和 _addr 值分别为 2 和 0xa3b0D4BBF17F38e00F68Ce73f81D122FB1374ff6，可以从交易中发现 a 和 b 被传入的 _value 和 _addr 值覆盖了： 这个例子的修复方案是使用 mapping 进行结构体的初始化，并使用 storage 进行拷贝： 不仅仅是 struct 会遇到这个问题，数组也有同样的问题。我们来看下面的另一个例子： 将这份代码放入 Remix 中，它也会提示 Uninitialized Storage Pointer： 在我们部署后，首先使用 setValue 函数将 a 的值设为 1，可以从交易中发现设置成功： 然后我们调用 attack

Documented artifact:
pragma solidity ^0.4.24;

contract example1{
    uint public a;
    address public b;

    struct Wallet{
        uint value;
        address addr;
    }

    mapping (uint => Wallet) wallets;

    function setValue(uint _a,address _b) public {
        a = _a;
        b = _b;
    }

    function fix(uint _id, uint _value, address _addr) public {
        Wallet storage wallet = wallets[_id];
        wallet.value = _value;
        wallet.addr = _addr;
    }
}

### analysis: 典型例子 (command 3)

我们来看下面这个例子： 将这份代码放入 Remix 中，它会提示 Uninitialized Storage Pointer： 在我们部署后，首先使用 setValue 函数将 a 和 b 的值分别设为 1 和 0x10aA1C20aD710B823f8c1508cfC12D5d1199117E，可以从交易中发现设置成功： 然后我们调用 attack 函数，传入的 _value 和 _addr 值分别为 2 和 0xa3b0D4BBF17F38e00F68Ce73f81D122FB1374ff6，可以从交易中发现 a 和 b 被传入的 _value 和 _addr 值覆盖了： 这个例子的修复方案是使用 mapping 进行结构体的初始化，并使用 storage 进行拷贝： 不仅仅是 struct 会遇到这个问题，数组也有同样的问题。我们来看下面的另一个例子： 将这份代码放入 Remix 中，它也会提示 Uninitialized Storage Pointer： 在我们部署后，首先使用 setValue 函数将 a 的值设为 1，可以从交易中发现设置成功： 然后我们调用 attack

Documented artifact:
pragma solidity ^0.4.24;

contract example2{
    uint public a;
    uint[] b;

    function setValue(uint _a) public {
        a = _a;
    }

    function attack(uint _value) public {
        uint[] tmp;
        tmp.push(_value);
        b = tmp;
    }
}

### analysis: 2019 BalsnCTF Bank

以 2019 Balsn CTF 的 Bank 的 WP 作为参考，讲解一下未初始化的存储指针的攻击方式。题目合约的源码如下： 我们的目标是要执行 emit SendFlag(msg.sender)，很明显不能通过 sendFlag 函数来触发，因为我们肯定不能满足 msg.value >= 100000000 ether。 如果我们仔细观察代码，会发现有两处未初始化的存储指针： 那么我们需要思考如何利用它们。我们首先来看看合约刚创建的时候的 slot 的布局： onlyPass 中的 FailedAttempt 的布局如下，它会覆盖原先的 slot0 到 slot2 的内容： deposit 中的 SafeBox 的布局如下，它会覆盖原先的 slot0 到 slot1 的内容： 如果当 FailedAttempt 中的 tx.origin 足够大的时候，就可以覆盖 safeboxes.length 并把它也改成一个足够大的值，这样在调用 withdraw 函数的时候就可以将访问到 failedLogs，我们便可以控制 callback 为任意的内容并控制程序执行流。 那么我们需要控制

Documented artifact:
pragma solidity ^0.4.24;

contract Bank {
    event SendEther(address addr);
    event SendFlag(address addr);
    
    address public owner;
    uint randomNumber = 0;
    
    constructor() public {
        owner = msg.sender;
    }
    
    struct SafeBox {
        bool done;
        function(uint, bytes12) internal callback;
        bytes12 hash;
        uint value;
    }
    SafeBox[] safeboxes;
    
    struct FailedAttempt {
        uint idx;
        uint time;
        bytes12 triedPass;
        address origin;
    }
    mapping(address => FailedAttempt[]) failedLogs;
    
    modifier onlyPass(uint idx, bytes12 pass) {
        if (bytes12(sha3(pass)) != safeboxes[idx].hash) {
            FailedAttempt info;
            info.idx = idx;
            info.time = now;
            info.triedPass = pass;
            info.origin = tx.origin;
            failedLogs[msg.sender].push(info);
        }
        else {
            _;
        }
    }
    
    function de

**Expected:** modifier onlyPass(uint idx, bytes12 pass) {
[...]
    FailedAttempt info; <--
[...]
}

function deposit(bytes12 hash) payable public returns(uint) {
[...]
    SafeBox box; <--
[...]
}

### analysis: 2019 BalsnCTF Bank (command 2)

以 2019 Balsn CTF 的 Bank 的 WP 作为参考，讲解一下未初始化的存储指针的攻击方式。题目合约的源码如下： 我们的目标是要执行 emit SendFlag(msg.sender)，很明显不能通过 sendFlag 函数来触发，因为我们肯定不能满足 msg.value >= 100000000 ether。 如果我们仔细观察代码，会发现有两处未初始化的存储指针： 那么我们需要思考如何利用它们。我们首先来看看合约刚创建的时候的 slot 的布局： onlyPass 中的 FailedAttempt 的布局如下，它会覆盖原先的 slot0 到 slot2 的内容： deposit 中的 SafeBox 的布局如下，它会覆盖原先的 slot0 到 slot1 的内容： 如果当 FailedAttempt 中的 tx.origin 足够大的时候，就可以覆盖 safeboxes.length 并把它也改成一个足够大的值，这样在调用 withdraw 函数的时候就可以将访问到 failedLogs，我们便可以控制 callback 为任意的内容并控制程序执行流。 那么我们需要控制

Documented artifact:
-----------------------------------------------------
|     unused (12)     |          owner (20)         | <- slot 0
-----------------------------------------------------
|                 randomNumber (32)                 | <- slot 1
-----------------------------------------------------
|               safeboxes.length (32)               | <- slot 2
-----------------------------------------------------
|       occupied by failedLogs but unused (32)      | <- slot 3
-----------------------------------------------------

**Expected:** modifier onlyPass(uint idx, bytes12 pass) {
[...]
    FailedAttempt info; <--
[...]
}

function deposit(bytes12 hash) payable public returns(uint) {
[...]
    SafeBox box; <--
[...]
}

### analysis: 2019 BalsnCTF Bank (command 3)

以 2019 Balsn CTF 的 Bank 的 WP 作为参考，讲解一下未初始化的存储指针的攻击方式。题目合约的源码如下： 我们的目标是要执行 emit SendFlag(msg.sender)，很明显不能通过 sendFlag 函数来触发，因为我们肯定不能满足 msg.value >= 100000000 ether。 如果我们仔细观察代码，会发现有两处未初始化的存储指针： 那么我们需要思考如何利用它们。我们首先来看看合约刚创建的时候的 slot 的布局： onlyPass 中的 FailedAttempt 的布局如下，它会覆盖原先的 slot0 到 slot2 的内容： deposit 中的 SafeBox 的布局如下，它会覆盖原先的 slot0 到 slot1 的内容： 如果当 FailedAttempt 中的 tx.origin 足够大的时候，就可以覆盖 safeboxes.length 并把它也改成一个足够大的值，这样在调用 withdraw 函数的时候就可以将访问到 failedLogs，我们便可以控制 callback 为任意的内容并控制程序执行流。 那么我们需要控制

Documented artifact:
-----------------------------------------------------
|                      idx (32)                     |
-----------------------------------------------------
|                     time (32)                     |
-----------------------------------------------------
|          tx.origin (20)      |   triedPass (12)   |
-----------------------------------------------------

**Expected:** modifier onlyPass(uint idx, bytes12 pass) {
[...]
    FailedAttempt info; <--
[...]
}

function deposit(bytes12 hash) payable public returns(uint) {
[...]
    SafeBox box; <--
[...]
}

## Source

- Repository: `ctf-wiki/ctf-wiki`
- Path: `docs/zh/docs/blockchain/ethereum/attacks/uninitialized-storage-pointer.md`
- Commit: `22795492eff4b7ffa633a041db5302b03a9120d3`
- URL: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/blockchain/ethereum/attacks/uninitialized-storage-pointer.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
