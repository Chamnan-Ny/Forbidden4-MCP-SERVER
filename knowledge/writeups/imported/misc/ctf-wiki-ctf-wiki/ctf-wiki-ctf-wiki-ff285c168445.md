# Ethereum Basics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F8D15C1A2B70F39`
> Repository: ctf-wiki/ctf-wiki
> Original path: docs/zh/docs/blockchain/ethereum/basics.md
> Source: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/blockchain/ethereum/basics.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Wiki
**Difficulty:** 

## Description

Solidity is an object-oriented programming language for writing smart contracts. It is used for implementing smart contracts on various blockchain platforms, most notably, Ethereum. It was developed by Christian Reitwiessner, Alex Beregszaszi, and several former Ethereum core contributors to enable writing smart contracts on blockchain platforms such as Ethereum. ------ from wikipedia Solidity 是一种用于编写智能合约的高级语言，语法类似于 JavaScript。在以太坊平台上，Solidity 编写的智能合约可以被编译成字节码在以太坊虚拟机 EVM 上运行。 可参考 官方网站 进行学习，不再展开介绍。

## Concept

Solidity is an object-oriented programming language for writing smart contracts. It is used for implementing smart contracts on various blockchain platforms, most notably, Ethereum. It was developed by Christian Reitwiessner, Alex Beregszaszi, and several former Ethereum core contributors to enable writing smart contracts on blockchain platforms such as Ethereum. ------ from wikipedia Solidity 是一种用于编写智能合约的高级语言，语法类似于 JavaScript。在以太坊平台上，Solidity 编写的智能合约可以被编译成字节码在以太坊虚拟机 EVM 上运行。 可参考 官方网站 进行学习，不再展开介绍。

## Objective

Reproduce the documented solution for Ethereum Basics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 交易内容
- 交易内容 (command 2)
- 交易内容 (command 3)
- Interact with Contracts

## Tools

python

## Phases

### analysis: 交易内容

以太坊中的交易（Transaction）是指存储一条从外部账户发送到区块链上另一个账户的消息的签名数据包，它既可以是简单的转账，也可以是包含智能合约代码的消息。一条交易包含以下内容： from: 交易发送者的地址，必填； to: 交易接收者的地址，如果为空则意味这是一个创建智能合约的交易； value: 发送者要转移给接收者的以太币数量 data: 存在的数据字段，如果存在，则表明该交易是一个创建或者调用智能合约的交易； Gas Limit: 表示交易允许消耗的最大 Gas 数量； GasPrice: 发送者愿意支付给矿工的 Gas 单价； nonce: 用来区别同一账户发出的不同交易的标记； hash: 由以上信息生成的散列值（哈希值）； r、s、v: 交易签名的三个部分，由发送者的私钥对交易 hash 进行签名生成。 以上是以太坊中交易可能包含的内容，在不同场景下，交易有三种类型。 转帐交易 转账是最简单的一种交易，从一个账户向另一个账户发送 Ether，发送转账交易时只需要指定交易的发送者、接收者、转移的 Ether 数量即可（在客户端发送交易时，Gas Limit、Gas Pr

```nodejs
web3.eth.sendTransaction({
    from: "0x88D3052D12527F1FbE3a6E1444EA72c4DdB396c2",
    to: "0x75e65F3C1BB334ab927168Bd49F5C44fbB4D480f",
    value: 1000
})
```

### analysis: 交易内容 (command 2)

以太坊中的交易（Transaction）是指存储一条从外部账户发送到区块链上另一个账户的消息的签名数据包，它既可以是简单的转账，也可以是包含智能合约代码的消息。一条交易包含以下内容： from: 交易发送者的地址，必填； to: 交易接收者的地址，如果为空则意味这是一个创建智能合约的交易； value: 发送者要转移给接收者的以太币数量 data: 存在的数据字段，如果存在，则表明该交易是一个创建或者调用智能合约的交易； Gas Limit: 表示交易允许消耗的最大 Gas 数量； GasPrice: 发送者愿意支付给矿工的 Gas 单价； nonce: 用来区别同一账户发出的不同交易的标记； hash: 由以上信息生成的散列值（哈希值）； r、s、v: 交易签名的三个部分，由发送者的私钥对交易 hash 进行签名生成。 以上是以太坊中交易可能包含的内容，在不同场景下，交易有三种类型。 转帐交易 转账是最简单的一种交易，从一个账户向另一个账户发送 Ether，发送转账交易时只需要指定交易的发送者、接收者、转移的 Ether 数量即可（在客户端发送交易时，Gas Limit、Gas Pr

```text
web3.eth.sendTransaction({
    from: "0x88D3052D12527F1FbE3a6E1444EA72c4DdB396c2",
    data: "contract binary code"
})
```

### analysis: 交易内容 (command 3)

以太坊中的交易（Transaction）是指存储一条从外部账户发送到区块链上另一个账户的消息的签名数据包，它既可以是简单的转账，也可以是包含智能合约代码的消息。一条交易包含以下内容： from: 交易发送者的地址，必填； to: 交易接收者的地址，如果为空则意味这是一个创建智能合约的交易； value: 发送者要转移给接收者的以太币数量 data: 存在的数据字段，如果存在，则表明该交易是一个创建或者调用智能合约的交易； Gas Limit: 表示交易允许消耗的最大 Gas 数量； GasPrice: 发送者愿意支付给矿工的 Gas 单价； nonce: 用来区别同一账户发出的不同交易的标记； hash: 由以上信息生成的散列值（哈希值）； r、s、v: 交易签名的三个部分，由发送者的私钥对交易 hash 进行签名生成。 以上是以太坊中交易可能包含的内容，在不同场景下，交易有三种类型。 转帐交易 转账是最简单的一种交易，从一个账户向另一个账户发送 Ether，发送转账交易时只需要指定交易的发送者、接收者、转移的 Ether 数量即可（在客户端发送交易时，Gas Limit、Gas Pr

```text
web3.eth.sendTransaction({
    from: "0x88D3052D12527F1FbE3a6E1444EA72c4DdB396c2",
    to: "0x75e65F3C1BB334ab927168Bd49F5C44fbB4D480f",
    data: "hash of the invoked method signature and encoded parameters"
})
```

### analysis: Interact with Contracts

直接通过 Remix 交互 Remix 不能够做到自动化，所以便有开发人员做了一些工作 Python 的 web3.py 库 Nodejs 的 web3.js 库 Infura 提供了 RPC API 供开发者调用，现支持 Ethereum、Eth2、Filecoin 使用 Infura 提供的 RPC API，利用 web3.py 或者 web3.js 库与其进行自动化交互 Infura 现支持如下网络的访问点： !!! note 注：使用时，请务必使用你的Infura仪表盘 中的项目 ID/Project ID 或 Project Secret 来替换以上 URL 中的 YOUR-PROJECT-ID 或 YOUR-PROJECT-SECRET 下面是使用 web3.py 和 Infura API 与智能合约进行交互调用合约函数选择器为 0x00774360 的函数的例子

```python
from web3 import Web3, HTTPProvider

w3 = Web3(Web3.HTTPProvider("https://rinkeby.infura.io/v3/YOUR-PROJECT-ID"))

contract_address = "0x31c883a9aa588d3f890c26c7844062d99444b5d6"
private = "your private key"
public = "0x75e65F3C1BB334ab927168Bd49F5C44fbB4D480f"

def deploy(public):
    txn = {
        'from': Web3.toChecksumAddress(public),
        'to': Web3.toChecksumAddress(contract_address),
        'gasPrice': w3.eth.gasPrice,
        'gas': 3000000,
        'nonce': w3.eth.getTransactionCount(Web3.toChecksumAddress(public)),
        'value': Web3.toWei(0, 'ether'),
        'data': '0x007743600000000000000000000000000000000000000000000000000000000000000020000000000000000000000000000000000000000000000000000000000000001a6100016100016100016100016100016100650361000161fbfbf1000000000000',
    }
    signed_txn = w3.eth.account.signTransaction(txn, private)
    txn_hash = w3.eth.sendRawTransaction(signed_txn.rawTransaction).hex()
    txn_receipt = w3.eth.waitForTransactionReceipt(txn_hash)
    print("txn_hash=", txn_hash)
    return txn_receipt

print(deploy(public))
```

## Source

- Repository: `ctf-wiki/ctf-wiki`
- Path: `docs/zh/docs/blockchain/ethereum/basics.md`
- Commit: `22795492eff4b7ffa633a041db5302b03a9120d3`
- URL: https://github.com/ctf-wiki/ctf-wiki/blob/22795492eff4b7ffa633a041db5302b03a9120d3/docs/zh/docs/blockchain/ethereum/basics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
