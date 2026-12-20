# 0x00

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6DE408A26153A2A7`
> Repository: ProbiusOfficial/Hello-CTF
> Original path: docs/hc-blockchain/Move/0x00.md
> Source: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-blockchain/Move/0x00.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hello CTF
**Difficulty:** 

## Description

初次看到题是否有些懵？在开始之前，我们先给大家介绍一下这个题面的构成。 在传统CTF中，我们的动态题目通常使用Docker实现，这一点在区块链题目中稍有不同。 在区块链题目中，题目通常是围绕一个运行中的区块链网络展开的。这个网络可以是一个公共的测试网，也可以是专门为比赛搭建的私有网络。 而题目的交互则由 全节点RPC端点 (Fullnode rpc endpoint) 实现 —— 区块链网络中的全节点提供了一个RPC（远程过程调用）接口，允许选手通过网络请求与区块链交互。这就是题目中提到的 Sui fullnode rpc endpoint的作用。 如下便是本题目运行的网络，也是答题需要接入的测试网。 当然这种独特的交互方式从一定意义上影响了环境需求 —— 选手可能需要配置特定的区块链开发环境，从而实现连接到指定的RPC端点。 在区块链中，每一个动作都需要一定的成本，我们称之为 Gas ，即衡量动作消耗的计算资源的基本单位，每次操作都会以 Gas * Gas Price ，即单位 Gas 所需的手续费，扣除你的对应币种。 这里给出了测试币的获取方法，在Sui中，地址由 32 字节（bytes）组成，经常以 base58 编码形式呈现，并带有 0x 前缀，如示例中给出的形式。 在配置好Sui的开发环境后，使用 sui client addresses 可获取你的账户地址，别担心，我们后面会详细的介绍如何配置好Sui的开发环境。 然后按照题目中给出的curl指令向测试网络发送对应请求即可领取测试币。 这个底部的链接就是题面，在题面中会告知你需要完成的任务。 完成对应任务后即可获取f

## Concept

初次看到题是否有些懵？在开始之前，我们先给大家介绍一下这个题面的构成。 在传统CTF中，我们的动态题目通常使用Docker实现，这一点在区块链题目中稍有不同。 在区块链题目中，题目通常是围绕一个运行中的区块链网络展开的。这个网络可以是一个公共的测试网，也可以是专门为比赛搭建的私有网络。 而题目的交互则由 全节点RPC端点 (Fullnode rpc endpoint) 实现 —— 区块链网络中的全节点提供了一个RPC（远程过程调用）接口，允许选手通过网络请求与区块链交互。这就是题目中提到的 Sui fullnode rpc endpoint的作用。 如下便是本题目运行的网络，也是答题需要接入的测试网。 当然这种独特的交互方式从一定意义上影响了环境需求 —— 选手可能需要配置特定的区块链开发环境，从而实现连接到指定的RPC端点。 在区块链中，每一个动作都需要一定的成本，我们称之为 Gas ，即衡量动作消耗的计算资源的基本单位，每次操作都会以 Gas * Gas Price ，即单位 Gas 所需的手续费，扣除你的对应币种。 这里给出了测试币的获取方法，在Sui中，地址由 32 字节（bytes）组成，经常以 base58 编码形式呈现，并带有 0x 前缀，如示例中给出的形式。 在配置好Sui的开发环境后，使用 sui client addresses 可获取你的账户地址，别担心，我们后面会详细的介绍如何配置好Sui的开发环境。 然后按照题目中给出的curl指令向测试网络发送对应请求即可领取测试币。 这个底部的链接就是题面，在题面中会告知你需要完成的任务。 完成对应任务后即可获取f

## Objective

Reproduce the documented solution for 0x00 and recover the flag.

## Prerequisites

- Install: cargo install --locked --git https://github.com/MystenLabs/sui.git --branch devnet sui

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 开始之前
- 使用Docker构建
- 使用二进制文件手动安装
- 编译安装

## Tools

curl, strings, file, git, docker

## Phases

### analysis: 开始之前

初次看到题是否有些懵？在开始之前，我们先给大家介绍一下这个题面的构成。 在传统CTF中，我们的动态题目通常使用Docker实现，这一点在区块链题目中稍有不同。 在区块链题目中，题目通常是围绕一个运行中的区块链网络展开的。这个网络可以是一个公共的测试网，也可以是专门为比赛搭建的私有网络。 而题目的交互则由 全节点RPC端点 (Fullnode rpc endpoint) 实现 —— 区块链网络中的全节点提供了一个RPC（远程过程调用）接口，允许选手通过网络请求与区块链交互。这就是题目中提到的 Sui fullnode rpc endpoint的作用。 如下便是本题目运行的网络，也是答题需要接入的测试网。 当然这种独特的交互方式从一定意义上影响了环境需求 —— 选手可能需要配置特定的区块链开发环境，从而实现连接到指定的RPC端点。 在区块链中，每一个动作都需要一定的成本，我们称之为 Gas ，即衡量动作消耗的计算资源的基本单位，每次操作都会以 Gas * Gas Price ，即单位 Gas 所需的手续费，扣除你的对应币种。 这里给出了测试币的获取方法，在Sui中，地址由 32 字节（by

Documented artifact:
Use the following cURL command to get test coins from the faucet. Replace '0xbc33e6e4818f9f2ef77d020b35c24be738213e64d9e58839ee7b4222029610de' to your account address.

curl --location --request POST 'https://faucet.devnet.sui.io/gas' --header 'Content-Type: application/json' --data-raw '{ "FixedAmountRequest": { "recipient": "" } }'

**Expected:** Sui fullnode rpc endpoint: https://fullnode.devnet.sui.io:443
...
Click on ... below.
http://{target_ip}:13000

### analysis: 使用Docker构建

拉取官方的Docker镜像并使用容器中的终端。

```bash
docker pull mysten/sui-tools:devnet

docker run --name suidevcontainer -itd mysten/sui-tools:devnet

docker exec -it suidevcontainer bash
```

### analysis: 使用二进制文件手动安装

在官方GitHub仓库的Release中有编译好的二进制文件 /> https://github.com/MystenLabs/sui/releases Release 提供四种不同类型的操作系统的二进制文件： 下载对应系统的压缩包后解压你能得到类似于下面结构： 文件名格式为 sui--： sui-faucet--：本地网络上用于铸币的工具。 sui-indexer--：本地 Sui 网络的索引器。 sui--：Sui 的主要执行文件。 sui-node--：用于运行本地节点。 sui-test-validator--：用于开发的本地网络测试验证器。 sui-tool--：提供 Sui 相关的工具。 然后你需要做的就是将这些文件放在一起，移除掉 -- 部分，再将他们添加到系统的环境变量中。 假设，你已经处理了所有文件并将它们放在了当前目录的 sui 文件夹中，那么对应不同系统的操作如下： === "Mac" echo 'export PATH="$PATH:'$(pwd)'/sui"' >> ~/.zshrc source ~/.zshrc === "Linux" echo 'expo

Documented artifact:
+ target
 + release
   - sui-faucet-ubuntu-x86_64
   - sui-node-ubuntu-x86_64
   - sui-test-validator-ubuntu-x86_64
   - sui-tool-ubuntu-x86_64
   - sui-ubuntu-x86_64
external-crates\move\target\release\move-analyzer-ubuntu-x86_64

### analysis: 编译安装

必要组件 当你选择要进行 编译安装 时，你需要根据你的系统安装对应的必要依赖。 === "Linux" Linux 操作系统需要以下必要依赖： cURL Rust 和 Cargo Git 命令行界面（CLI） CMake GNU 编译器集合（GCC） libssl-dev libclang-dev libpq-dev build-essential 使用下面命令一键安装 sudo apt-get install -y curl git-all cmake gcc libssl-dev pkg-config libclang-dev libpq-dev build-essential 如果您的 Linux 版本在安装 libssl-dev、libclang-dev 或 libpq-dev 存在问题，请点击对应的链接寻找等价包。 === "Windows" Windows 10 / 11 操作系统需要以下必要依赖： cURL Rust 和 Cargo Git 命令行界面（CLI） CMake C++ 构建工具 LLVM 编译器 cURL Windows 11 预装了 Microsoft 版

```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
```

**Expected:** cargo install --locked --git https://github.com/MystenLabs/sui.git --branch devnet sui

### analysis: 编译安装 (command 2)

必要组件 当你选择要进行 编译安装 时，你需要根据你的系统安装对应的必要依赖。 === "Linux" Linux 操作系统需要以下必要依赖： cURL Rust 和 Cargo Git 命令行界面（CLI） CMake GNU 编译器集合（GCC） libssl-dev libclang-dev libpq-dev build-essential 使用下面命令一键安装 sudo apt-get install -y curl git-all cmake gcc libssl-dev pkg-config libclang-dev libpq-dev build-essential 如果您的 Linux 版本在安装 libssl-dev、libclang-dev 或 libpq-dev 存在问题，请点击对应的链接寻找等价包。 === "Windows" Windows 10 / 11 操作系统需要以下必要依赖： cURL Rust 和 Cargo Git 命令行界面（CLI） CMake C++ 构建工具 LLVM 编译器 cURL Windows 11 预装了 Microsoft 版

```bash
rustup update stable
```

**Expected:** cargo install --locked --git https://github.com/MystenLabs/sui.git --branch devnet sui

### analysis: 题面

module movectf::checkin { use sui::event; use sui::tx_context::{Self, TxContext}; struct Flag has copy, drop { user: address, flag: bool } public entry fun get_flag(ctx: &mut TxContext) { event::emit(Flag { user: tx_context::sender(ctx), flag: true }) } } Challenge contract is deployed, the transaction hash and packageid are below, try to work out the challenge. packageId: 0x8e0b09235e21ae804598fe44100b83bb092074d492821cf51b946ef88e9f6458 transaction:8qVpnVEyYutrLCmP4cPMtcCoNPhLWSy1CYT4xR3Fw5eZ

Documented artifact:
### 思路

题目已经给出了任务要求和合约代码：

调用 get_flag() 函数触发 Flag 事件，提交 交易哈希 即可获取 flag。

### 部署

点击 Deploy 部署合约，获取自己的 **PACKAGE-ID**。

**Expected:** ### 链接到测试网

首先我们链接到题目部署的测试网络，大概步骤如下：
...
第一次运行sui client时会检查有无现有网络即client.yaml文件是否存在，否则会要求如上述创建。

如果不小心略过啦这个过程，可以使用下面的命令添加并且切换到题目网络：
...
您也可以使用 `sui client envs` 来查看您所有的网络环境。
...
**.eg:**
...
那么根据合约代码，很容易就能构建出Payload：

### analysis: 题面 (command 2)

module movectf::checkin { use sui::event; use sui::tx_context::{Self, TxContext}; struct Flag has copy, drop { user: address, flag: bool } public entry fun get_flag(ctx: &mut TxContext) { event::emit(Flag { user: tx_context::sender(ctx), flag: true }) } } Challenge contract is deployed, the transaction hash and packageid are below, try to work out the challenge. packageId: 0x8e0b09235e21ae804598fe44100b83bb092074d492821cf51b946ef88e9f6458 transaction:8qVpnVEyYutrLCmP4cPMtcCoNPhLWSy1CYT4xR3Fw5eZ

Documented artifact:
/> 更多网络的操作可以查看官方文档 [Connect to a Sui Network](https://docs.sui.io/guides/developer/getting-started/connect)

### 获取钱包地址

在前面创建操作的时候其实就会输出你的钱包地址。如果你没有及时备份，可以使用下面的命令来获取：

`sui client addresses` 这将列出所有的钱包地址

**Expected:** ### 链接到测试网

首先我们链接到题目部署的测试网络，大概步骤如下：
...
第一次运行sui client时会检查有无现有网络即client.yaml文件是否存在，否则会要求如上述创建。

如果不小心略过啦这个过程，可以使用下面的命令添加并且切换到题目网络：
...
您也可以使用 `sui client envs` 来查看您所有的网络环境。
...
**.eg:**
...
那么根据合约代码，很容易就能构建出Payload：

### analysis: 题面 (command 3)

module movectf::checkin { use sui::event; use sui::tx_context::{Self, TxContext}; struct Flag has copy, drop { user: address, flag: bool } public entry fun get_flag(ctx: &mut TxContext) { event::emit(Flag { user: tx_context::sender(ctx), flag: true }) } } Challenge contract is deployed, the transaction hash and packageid are below, try to work out the challenge. packageId: 0x8e0b09235e21ae804598fe44100b83bb092074d492821cf51b946ef88e9f6458 transaction:8qVpnVEyYutrLCmP4cPMtcCoNPhLWSy1CYT4xR3Fw5eZ

Documented artifact:
/> 了解更多请查阅官网 [Get Sui Address](https://docs.sui.io/guides/developer/getting-started/get-address)

### 获取测试币

在得到自己的钱包地址后，就能向测试网获取测试币了，使用题目对应命令即可：

**Expected:** ### 链接到测试网

首先我们链接到题目部署的测试网络，大概步骤如下：
...
第一次运行sui client时会检查有无现有网络即client.yaml文件是否存在，否则会要求如上述创建。

如果不小心略过啦这个过程，可以使用下面的命令添加并且切换到题目网络：
...
您也可以使用 `sui client envs` 来查看您所有的网络环境。
...
**.eg:**
...
那么根据合约代码，很容易就能构建出Payload：

## Source

- Repository: `ProbiusOfficial/Hello-CTF`
- Path: `docs/hc-blockchain/Move/0x00.md`
- Commit: `e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496`
- URL: https://github.com/ProbiusOfficial/Hello-CTF/blob/e1fbc2ebcbc928d378bdaf6aa7e6d23ce585e496/docs/hc-blockchain/Move/0x00.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
