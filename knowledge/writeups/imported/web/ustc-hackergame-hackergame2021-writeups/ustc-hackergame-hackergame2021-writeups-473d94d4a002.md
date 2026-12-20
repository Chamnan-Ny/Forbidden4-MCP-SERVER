# 前言

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2F620EBAB4248327`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/B1ue1nWh1te/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/B1ue1nWh1te/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

WriteUp也发布在了我的博客上,可以访问以获取更好的阅读体验,同时感谢能够指正批评。

## Concept

WriteUp也发布在了我的博客上,可以访问以获取更好的阅读体验,同时感谢能够指正批评。

## Objective

Reproduce the documented solution for 前言 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 轻度失忆
- 轻度失忆 (command 2)
- Level 0
- Level 1

## Tools

python, file, gmpy2, pycryptodome

## Phases

### analysis: 轻度失忆

分类:Binary 分值:150 完成人数:440 附件 [解题过程] 大致读题后发现本质上就是让我们输入一段C的代码,最终让它输出Hello, world!,但是编译后 ELF 文件的 .data 和 .rodata 段会被清零。也就是说不能直接通过printf("Hello, world!")输出,因为字符串常量在编译的时候会被清除。但可以通过ASCII码来变相输出字符,以绕过限制。 粘贴代码到判题终端,成功得到flag。

```c
#include 
int main(){
    char s[]={72,101,108,108,111,44,32,119,111,114,108,100,33,0};
    puts(s);
    return 0;
}
```

### analysis: 轻度失忆 (command 2)

分类:Binary 分值:150 完成人数:440 附件 [解题过程] 大致读题后发现本质上就是让我们输入一段C的代码,最终让它输出Hello, world!,但是编译后 ELF 文件的 .data 和 .rodata 段会被清零。也就是说不能直接通过printf("Hello, world!")输出,因为字符串常量在编译的时候会被清除。但可以通过ASCII码来变相输出字符,以绕过限制。 粘贴代码到判题终端,成功得到flag。

Documented artifact:
<REDACTED_FLAG>

### analysis: Level 0

分类:General 分值:100 完成人数:483 [解题过程] 这题就比较轻松了,只需要写指令让机器人按正确的顺序将菜品放入锅中即可。菜谱的顺序会随着程序集的内容的不同而变化,但本关情况只有四种(0,0),(0,1),(1,0),(1,1),直接一次写好针对每种情况的指令即可。按情况执行,成功得到flag。

Documented artifact:
<REDACTED_FLAG>

**Expected:** (1,0)
向右 2 步
拿起 1 个物品
向下 1 步
向左 2 步
放下 1 个物品
向上 1 步
向右 1 步
拿起 1 个物品
向下 1 步
向左 1 步
放下 1 个物品
向上 1 步

(0,1)
向右 1 步
拿起 1 个物品
向下 1 步
向左 1 步
放下 1 个物品
向上 1 步
向右 2 步
拿起 1 个物品
向下 1 步
向左 2 步
放下 1 个物品
向上 1 步

(0,0)
向右 1 步
拿起 1 个物品
向下 1 步
向左 1 步
放下 1 个物品
向上 1 步
向右 1 步
拿起 1 个物品
向下 1 步
向左 1 步
放下 1 个物品
向上 1 步

(1,1)
向右 2 步
拿起 1 个物品
向下 1 步
向左 2 步
放下 1 个物品
向上 1 步
向右 2 步
拿起 1 个物品
向下 1 步
向左 2 步
放下 1 个物品
向上 1 步

### analysis: Level 1

分类:General 分值:100 完成人数:437 [解题过程] 可以看到菜谱共有73个0,不会变化,但硬写的话行数会超过限制,所以只能借助"如果手上的物品大于等于 n 向上跳转 m 行 ,如果手上的物品大于等于 n 向下跳转 m 行"的指令执行循环操作。 执行后成功得到flag。

Documented artifact:
<REDACTED_FLAG>

**Expected:** 向右 1 步
拿起 73 个物品
向下 1 步
向左 1 步
如果手上的物品大于等于 1 向下跳转 1 行
放下 1 个物品
如果手上的物品大于等于 1 向上跳转 2 行

### analysis: 预言已知

分类:General 分值:200 完成人数:13 附件 [解题过程] 这题异常难受啊,有解出两问的能力但是不知道如何在合约里读另一个合约的非public变量,但是由于是私有链,又没法用web3.eth.getStorageAt(),搜遍了问题看遍了文档也没找到解决办法,遗憾失分。 打开判题终端发现是要输入合约的bytecode,打开附件浏览一遍题目代码,得知是部署在私有链上,合约1的seed变量是public,可以通过另一个合约直接调用,那么通过CREATE2的算法,可以提前算出合约的地址。编写攻击合约的代码,读目标合约的seed变量,而init_code需要通过合约1中Dummy合约的bin-runtime,也就是运行时字节码(而不是bin)来keccak256一下才能得到预期解,Solidity好像算不对,我就提出来用Python计算了。 最后编译攻击合约,将字节码粘贴到判题终端,成功得到flag。注意编译要使用题给的脚本进行,否则可能会出错。 攻击合约代码: 编译合约后: 攻击合约字节码

```solidity
pragma solidity =0.8.9;

import './challenge1.sol';

contract Hack1{
    function predict(address challenge) external returns (address){
        Challenge cha=Challenge(challenge);
        address predictedAddress = address(uint160(uint(keccak256(abi.encodePacked(
            bytes1(0xff),
            challenge,
            cha.seed(),                     
            bytes32(0xfa9e82ddd8dbc9204f2d4547201e19c63d0c253a92ff97cc56ab55aff8eeb51e)
        )))));

        return predictedAddress;
    }
}
```

**Expected:** 608060405234801561001057600080fd5b5061039f806100206000396000f3fe608060405234801561001057600080fd5b506004361061002b5760003560e01c8063901b96e714610030575b600080fd5b61004a600480360381019061004591906101ab565b610060565b60405161005791906101e7565b60405180910390f35b600080829050600060ff60f81b848373ffffffffffffffffffffffffffffffffffffffff16637d94792a6040518163ffffffff1660e01b815260040160206040518083038186803b1580156100b457600080fd5b505afa1580156100c8573d6000803e3d6000fd5b505050506040513d601f19601f820116820180604052508101906100ec9190610238565b7ffa9e82ddd8dbc9204f2d4547201e19c63d0c253a92ff97cc56ab55aff8eeb51e60001b604051602001610123949392919061031b565b6040516020818303038152906040528051906020012060001c90508092505050919050565b600080fd5b600073ffffffffffffffffffffffffffffffffffffffff82169050919050565b60006101788261014d565b9050919050565b6101888161016d565b811461019357600080fd5b50565b6000813590506101a58161017f565b92915050565b6000602082840312156101c1576101c0610148565b5b60006101cf84828501610196565b91505092

### analysis: 预言已知 (command 2)

分类:General 分值:200 完成人数:13 附件 [解题过程] 这题异常难受啊,有解出两问的能力但是不知道如何在合约里读另一个合约的非public变量,但是由于是私有链,又没法用web3.eth.getStorageAt(),搜遍了问题看遍了文档也没找到解决办法,遗憾失分。 打开判题终端发现是要输入合约的bytecode,打开附件浏览一遍题目代码,得知是部署在私有链上,合约1的seed变量是public,可以通过另一个合约直接调用,那么通过CREATE2的算法,可以提前算出合约的地址。编写攻击合约的代码,读目标合约的seed变量,而init_code需要通过合约1中Dummy合约的bin-runtime,也就是运行时字节码(而不是bin)来keccak256一下才能得到预期解,Solidity好像算不对,我就提出来用Python计算了。 最后编译攻击合约,将字节码粘贴到判题终端,成功得到flag。注意编译要使用题给的脚本进行,否则可能会出错。 攻击合约代码: 编译合约后: 攻击合约字节码

Documented artifact:
[
    "608060405234801561001057600080fd5b5061039f806100206000396000f3fe608060405234801561001057600080fd5b506004361061002b5760003560e01c8063901b96e714610030575b600080fd5b61004a600480360381019061004591906101ab565b610060565b60405161005791906101e7565b60405180910390f35b600080829050600060ff60f81b848373ffffffffffffffffffffffffffffffffffffffff16637d94792a6040518163ffffffff1660e01b815260040160206040518083038186803b1580156100b457600080fd5b505afa1580156100c8573d6000803e3d6000fd5b505050506040513d601f19601f820116820180604052508101906100ec9190610238565b7ffa9e82ddd8dbc9204f2d4547201e19c63d0c253a92ff97cc56ab55aff8eeb51e60001b604051602001610123949392919061031b565b6040516020818303038152906040528051906020012060001c90508092505050919050565b600080fd5b600073ffffffffffffffffffffffffffffffffffffffff82169050919050565b60006101788261014d565b9050919050565b6101888161016d565b811461019357600080fd5b50565b6000813590506101a58161017f565b92915050565b6000602082840312156101c1576101c0610148565b5b60006101cf84828501610196565b91505092915050565b6101e1

**Expected:** 608060405234801561001057600080fd5b5061039f806100206000396000f3fe608060405234801561001057600080fd5b506004361061002b5760003560e01c8063901b96e714610030575b600080fd5b61004a600480360381019061004591906101ab565b610060565b60405161005791906101e7565b60405180910390f35b600080829050600060ff60f81b848373ffffffffffffffffffffffffffffffffffffffff16637d94792a6040518163ffffffff1660e01b815260040160206040518083038186803b1580156100b457600080fd5b505afa1580156100c8573d6000803e3d6000fd5b505050506040513d601f19601f820116820180604052508101906100ec9190610238565b7ffa9e82ddd8dbc9204f2d4547201e19c63d0c253a92ff97cc56ab55aff8eeb51e60001b604051602001610123949392919061031b565b6040516020818303038152906040528051906020012060001c90508092505050919050565b600080fd5b600073ffffffffffffffffffffffffffffffffffffffff82169050919050565b60006101788261014d565b9050919050565b6101888161016d565b811461019357600080fd5b50565b6000813590506101a58161017f565b92915050565b6000602082840312156101c1576101c0610148565b5b60006101cf84828501610196565b91505092

### analysis: 预言已知 (command 3)

分类:General 分值:200 完成人数:13 附件 [解题过程] 这题异常难受啊,有解出两问的能力但是不知道如何在合约里读另一个合约的非public变量,但是由于是私有链,又没法用web3.eth.getStorageAt(),搜遍了问题看遍了文档也没找到解决办法,遗憾失分。 打开判题终端发现是要输入合约的bytecode,打开附件浏览一遍题目代码,得知是部署在私有链上,合约1的seed变量是public,可以通过另一个合约直接调用,那么通过CREATE2的算法,可以提前算出合约的地址。编写攻击合约的代码,读目标合约的seed变量,而init_code需要通过合约1中Dummy合约的bin-runtime,也就是运行时字节码(而不是bin)来keccak256一下才能得到预期解,Solidity好像算不对,我就提出来用Python计算了。 最后编译攻击合约,将字节码粘贴到判题终端,成功得到flag。注意编译要使用题给的脚本进行,否则可能会出错。 攻击合约代码: 编译合约后: 攻击合约字节码

Documented artifact:
<REDACTED_FLAG>

**Expected:** 608060405234801561001057600080fd5b5061039f806100206000396000f3fe608060405234801561001057600080fd5b506004361061002b5760003560e01c8063901b96e714610030575b600080fd5b61004a600480360381019061004591906101ab565b610060565b60405161005791906101e7565b60405180910390f35b600080829050600060ff60f81b848373ffffffffffffffffffffffffffffffffffffffff16637d94792a6040518163ffffffff1660e01b815260040160206040518083038186803b1580156100b457600080fd5b505afa1580156100c8573d6000803e3d6000fd5b505050506040513d601f19601f820116820180604052508101906100ec9190610238565b7ffa9e82ddd8dbc9204f2d4547201e19c63d0c253a92ff97cc56ab55aff8eeb51e60001b604051602001610123949392919061031b565b6040516020818303038152906040528051906020012060001c90508092505050919050565b600080fd5b600073ffffffffffffffffffffffffffffffffffffffff82169050919050565b60006101788261014d565b9050919050565b6101888161016d565b811461019357600080fd5b50565b6000813590506101a58161017f565b92915050565b6000602082840312156101c1576101c0610148565b5b60006101cf84828501610196565b91505092

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/B1ue1nWh1te/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/B1ue1nWh1te/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
