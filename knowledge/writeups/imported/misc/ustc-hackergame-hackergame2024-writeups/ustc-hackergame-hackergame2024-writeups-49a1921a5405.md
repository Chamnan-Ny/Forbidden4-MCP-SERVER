# 链上转账助手

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43228B2751C9B581`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: official/链上转账助手/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/链上转账助手/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：转账失败（150）+ 转账又失败（100）+ 转账再失败（200） 以下内容包含 AI 辅助创作 作为一名优秀的区块链开发者，你总是相信技术的力量。当你写出那个用于批量转账的智能合约时，内心充满了自豪——这将是一个完美的作品，将会帮助无数人省去逐笔转账的烦恼。 然而事情并没有那么简单。 第一次部署时，你发现有人在合约中设下了陷阱，只要你试图转账就会被残忍地拒绝。 「这算什么？」你不屑一顾，很快写出了新版本的合约：「现在即使有转账失败，其他地址也能正常收到款项」。 但你错了。那些神秘的地址们仿佛商量好了一般，用各种匪夷所思的方式阻挠你的转账，让你的合约陷入窘境。 在经历了无数次失败后，你终于明白：在区块链的世界里，每一个看似简单的转账，都可能隐藏着一个精心设计的陷阱。而现在，你必须找出这些陷阱背后的真相。 AI 辅助创作部分结束 下载题目源代码 你可以通过 nc {target_ip} 10222 来连接，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Concept

题目分类：general 题目分值：转账失败（150）+ 转账又失败（100）+ 转账再失败（200） 以下内容包含 AI 辅助创作 作为一名优秀的区块链开发者，你总是相信技术的力量。当你写出那个用于批量转账的智能合约时，内心充满了自豪——这将是一个完美的作品，将会帮助无数人省去逐笔转账的烦恼。 然而事情并没有那么简单。 第一次部署时，你发现有人在合约中设下了陷阱，只要你试图转账就会被残忍地拒绝。 「这算什么？」你不屑一顾，很快写出了新版本的合约：「现在即使有转账失败，其他地址也能正常收到款项」。 但你错了。那些神秘的地址们仿佛商量好了一般，用各种匪夷所思的方式阻挠你的转账，让你的合约陷入窘境。 在经历了无数次失败后，你终于明白：在区块链的世界里，每一个看似简单的转账，都可能隐藏着一个精心设计的陷阱。而现在，你必须找出这些陷阱背后的真相。 AI 辅助创作部分结束 下载题目源代码 你可以通过 nc {target_ip} 10222 来连接，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？ 打开/下载题目

## Objective

Reproduce the documented solution for 链上转账助手 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 转账失败
- 转账又失败
- 转账再失败
- 转账再失败 (command 2)

## Tools

netcat, python

## Phases

### analysis: 转账失败

第一问要求转账失败即可，直接在智能合约的 receive 函数中 revert 即可。receive 函数指的就是智能合约接收到普通转账（即 input data 为空的时候）会执行的逻辑。 解题代码： 这里补充一下，使用一个空的 Solidity 合约代码也是可以通过的，因为不写 receive 函数的话，默认的行为就是，收到转账的时候会回滚。 至于如何把智能合约编译成题目要求输入的字节码，你可以参考题目附件提供的 compile.py，也可以在 Remix IDE 编译后点击复制 Bytecode 的按钮。

Documented artifact:
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Receiver {
    receive() external payable {
        revert();
    }
}

### analysis: 转账又失败

第二问题目增加了对某个地址转账失败时继续给其他地址转账的逻辑，也就是说通过直接的 revert 操作，只会让批量转账合约跳过你这个地址，不会满足输出 flag 的要求。要得到 flag，我们得让整个批量转账合约执行失败。这一小问的解法就是把批量转账合约的 gas 耗尽即可。如果没有直接想到这点，其实通过对比第二问和第三问的代码也很容易发现，因为第三问代码相比第二问唯一的改动就是在转账的时候限制了一下 gas。 解题代码： 如果想深入这一小问的细节的话，其实智能合约在调用另一个智能合约的时候，只会传递剩余 gas 的 63/64。所以一次转账的时候接收者耗尽了 gas，并不会让批量转账合约也立即就耗尽 gas。但是，由于这题是 10 次转账，每次都会把剩下的 gas 传递过去，而合约调用本身又会消耗不少的固定 gas，所以很快就会导致批量转账合约的 gas 耗尽。

Documented artifact:
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Receiver {
    receive() external payable {
        while(gasleft() > 100) {}
    }
}

### analysis: 转账再失败

最后一问就比较有趣了。既然限制了 gas 消耗，并且当转账失败的时候跳过，那还能怎么搞呢？实际上，这一小问考的是「returnbomb attack」。具体来说，Solidity 语言的行为是，即使你没有用到一个底层调用返回的数据，编译出来的字节码也会把这些数据复制到内存中。这里要注意，智能合约互相调用时每次调用是独立的内存空间，消耗的 gas 也只是根据当前合约的内存用量来决定的。而智能合约的 gas 消耗是内存使用量的二次函数，所以当 10 次转账的接收合约都返回尽可能大的字节串的时候，会导致批量转账合约消耗过多的 gas。如果之前完全没了解过这种攻击，也可以通过研究 EVM 的指令 并且阅读题目合约的汇编指令的方式，来思考所有转账接收合约可以对批量转账合约造成的影响，并且找到如何让批量转账合约失败。 如果想了解更多信息，可以参考 这里、这里 和 这里。 在这道题中，返回多少长度的内容，才能让转账接收合约在自己不要耗尽 gas 的前提下，尽可能消耗批量转账合约的 gas 呢？比较暴力的方法就是写个脚本来不断增加长度穷举一下。更好的方法是直接使用公式来计算。 智能合约的 gas 消耗

```python
memory_size_word = (memory_byte_size + 31) / 32
memory_cost = (memory_size_word ** 2) / 512 + (3 * memory_size_word)
```

### analysis: 转账再失败 (command 2)

最后一问就比较有趣了。既然限制了 gas 消耗，并且当转账失败的时候跳过，那还能怎么搞呢？实际上，这一小问考的是「returnbomb attack」。具体来说，Solidity 语言的行为是，即使你没有用到一个底层调用返回的数据，编译出来的字节码也会把这些数据复制到内存中。这里要注意，智能合约互相调用时每次调用是独立的内存空间，消耗的 gas 也只是根据当前合约的内存用量来决定的。而智能合约的 gas 消耗是内存使用量的二次函数，所以当 10 次转账的接收合约都返回尽可能大的字节串的时候，会导致批量转账合约消耗过多的 gas。如果之前完全没了解过这种攻击，也可以通过研究 EVM 的指令 并且阅读题目合约的汇编指令的方式，来思考所有转账接收合约可以对批量转账合约造成的影响，并且找到如何让批量转账合约失败。 如果想了解更多信息，可以参考 这里、这里 和 这里。 在这道题中，返回多少长度的内容，才能让转账接收合约在自己不要耗尽 gas 的前提下，尽可能消耗批量转账合约的 gas 呢？比较暴力的方法就是写个脚本来不断增加长度穷举一下。更好的方法是直接使用公式来计算。 智能合约的 gas 消耗

Documented artifact:
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Receiver {
    receive() external payable {
        assembly {
            return(0, 59200)
        }
    }
}

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `official/链上转账助手/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/official/链上转账助手/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
