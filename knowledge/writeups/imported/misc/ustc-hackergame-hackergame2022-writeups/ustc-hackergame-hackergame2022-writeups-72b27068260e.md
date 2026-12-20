# 链上记忆大师

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCEEBEAD545A4F67`
> Repository: USTC-Hackergame/hackergame2022-writeups
> Original path: official/链上记忆大师/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/链上记忆大师/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：记忆练习（200）+ 牛刀小试（250）+ 终极挑战（250） 听说你在区块链上部署的智能合约有过目不忘的能力。 下载题目源代码 你可以通过 nc {target_ip} 10100 来连接，或者点击下面的 "打开/下载题目" 按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Concept

题目分类：general 题目分值：记忆练习（200）+ 牛刀小试（250）+ 终极挑战（250） 听说你在区块链上部署的智能合约有过目不忘的能力。 下载题目源代码 你可以通过 nc {target_ip} 10100 来连接，或者点击下面的 "打开/下载题目" 按钮通过网页终端与远程交互。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Objective

Reproduce the documented solution for 链上记忆大师 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 记忆练习
- 记忆练习 (command 2)
- 牛刀小试
- 牛刀小试 (command 2)

## Tools

netcat

## Phases

### analysis: 记忆练习

第一问是送分题，用来给选手熟悉一下以太坊智能合约编译成字节码的流程，以及本题使用的框架。 题目合约内容是： 我们需要写一个 MemoryMaster 合约，提供 memorize(n) 和 recall() 两个函数，第一个函数被调用时会传入一个 n，第二个函数被调用时返回刚才得到的 n 即可。第一问没有任何额外限制，直接用 Solidity 语言的变量（对应 EVM 的 Storage）存储即可： 至于如何把智能合约源代码编译成字节码，可以参考题目源代码中的编译脚本，也可以直接用在线的 Remix IDE。在 Remix IDE 中编译后点击复制 Bytecode 的按钮，即可复制出一段包含字节码的 JSON。

Documented artifact:
pragma solidity =0.8.17;

interface MemoryMaster {
    function memorize(uint256 n) external;
    function recall() external view returns (uint256);
}

contract Challenge {
    function test(MemoryMaster m, uint256 n) external returns (bool) {
        m.memorize(n);
        uint256 recalled = m.recall();
        return recalled == n;
    }
}

### analysis: 记忆练习 (command 2)

第一问是送分题，用来给选手熟悉一下以太坊智能合约编译成字节码的流程，以及本题使用的框架。 题目合约内容是： 我们需要写一个 MemoryMaster 合约，提供 memorize(n) 和 recall() 两个函数，第一个函数被调用时会传入一个 n，第二个函数被调用时返回刚才得到的 n 即可。第一问没有任何额外限制，直接用 Solidity 语言的变量（对应 EVM 的 Storage）存储即可： 至于如何把智能合约源代码编译成字节码，可以参考题目源代码中的编译脚本，也可以直接用在线的 Remix IDE。在 Remix IDE 中编译后点击复制 Bytecode 的按钮，即可复制出一段包含字节码的 JSON。

Documented artifact:
pragma solidity =0.8.17;

contract MemoryMaster {
    uint s;
    function memorize(uint256 n) external {
        s = n;
    }
    function recall() external returns (uint256){
        return s;
    }
}

### analysis: 牛刀小试

这一小问相比上一个小问的区别是，n 的类型从 uint256 变成了 uint16，并且 memorize 函数执行完之后会被回滚。 EVM 中永久存储状态的变化会被回滚，所以这里没办法使用变量（对应 EVM 的 Storage）或者地址的余额等信息来记录 n 的值。我们可以想一想 EVM 中发生回滚的时候什么东西没有被回退到之前的状态，那就是 gas。在 EVM 中，gas 是对字节码执行过程中消耗的计算资源的测量，例如说一次加法会消耗 3 个 gas，一次乘法会消耗 5 个 gas，创建一个新合约要消耗至少几万个 gas。EVM 回滚的时候 gas 不会被回滚。（不然的话你岂不是白嫖了宝贵的计算资源！） 想了解 EVM 的一些细节可以参考这个网站。 所以我们这里可以在 memorize(n) 函数中根据 n 的值来故意消耗不同数量的 gas，然后在 recall() 函数中获取一下当前剩余的 gas 即可得到之前遗留下来的信息。 但是，这个对应关系怎么确定？最差的方法是，对 65536 种情况分别进行测试，并且打一个表。但是，如果你对 EVM 比较了解，其实 gas 之间的关系很容

Documented artifact:
pragma solidity =0.8.17;

interface MemoryMaster {
    function memorize(uint16 n) external;
    function recall() external view returns (uint16);
}

contract Challenge {
    function test(MemoryMaster m, uint16 n) external returns (bool) {
        try this.memorize_revert(m, n) {
        } catch (bytes memory) {
        }

        uint16 recalled = m.recall();
        return recalled == n;
    }

    function memorize_revert(MemoryMaster m, uint16 n) external {
        m.memorize(n);
        revert();
    }
}

### analysis: 牛刀小试 (command 2)

这一小问相比上一个小问的区别是，n 的类型从 uint256 变成了 uint16，并且 memorize 函数执行完之后会被回滚。 EVM 中永久存储状态的变化会被回滚，所以这里没办法使用变量（对应 EVM 的 Storage）或者地址的余额等信息来记录 n 的值。我们可以想一想 EVM 中发生回滚的时候什么东西没有被回退到之前的状态，那就是 gas。在 EVM 中，gas 是对字节码执行过程中消耗的计算资源的测量，例如说一次加法会消耗 3 个 gas，一次乘法会消耗 5 个 gas，创建一个新合约要消耗至少几万个 gas。EVM 回滚的时候 gas 不会被回滚。（不然的话你岂不是白嫖了宝贵的计算资源！） 想了解 EVM 的一些细节可以参考这个网站。 所以我们这里可以在 memorize(n) 函数中根据 n 的值来故意消耗不同数量的 gas，然后在 recall() 函数中获取一下当前剩余的 gas 即可得到之前遗留下来的信息。 但是，这个对应关系怎么确定？最差的方法是，对 65536 种情况分别进行测试，并且打一个表。但是，如果你对 EVM 比较了解，其实 gas 之间的关系很容

Documented artifact:
pragma solidity =0.8.17;

contract MemoryMaster {
    function memorize(uint16 n) external view {
        uint g = gasleft();
        while (gasleft() > g - uint(n) * 700) gasleft();
    }
    function recall() external view returns (uint16){
        uint x = gasleft();
        revert(integerToString(x));
    }

    function integerToString(uint _i) public pure returns (string memory) {
        if (_i == 0) {
            return "0";
        }
        uint j = _i;
        uint len;
        while (j != 0) {
            len++;
            j /= 10;
        }
        bytes memory bstr = new bytes(len);
        uint k = len - 1;
        while (_i != 0) {
            bstr[k] = bytes1(uint8(48 + _i % 10));
            if (k > 0) k--;
            _i /= 10;
        }
        return string(bstr);
    }
}

### analysis: 牛刀小试 (command 3)

这一小问相比上一个小问的区别是，n 的类型从 uint256 变成了 uint16，并且 memorize 函数执行完之后会被回滚。 EVM 中永久存储状态的变化会被回滚，所以这里没办法使用变量（对应 EVM 的 Storage）或者地址的余额等信息来记录 n 的值。我们可以想一想 EVM 中发生回滚的时候什么东西没有被回退到之前的状态，那就是 gas。在 EVM 中，gas 是对字节码执行过程中消耗的计算资源的测量，例如说一次加法会消耗 3 个 gas，一次乘法会消耗 5 个 gas，创建一个新合约要消耗至少几万个 gas。EVM 回滚的时候 gas 不会被回滚。（不然的话你岂不是白嫖了宝贵的计算资源！） 想了解 EVM 的一些细节可以参考这个网站。 所以我们这里可以在 memorize(n) 函数中根据 n 的值来故意消耗不同数量的 gas，然后在 recall() 函数中获取一下当前剩余的 gas 即可得到之前遗留下来的信息。 但是，这个对应关系怎么确定？最差的方法是，对 65536 种情况分别进行测试，并且打一个表。但是，如果你对 EVM 比较了解，其实 gas 之间的关系很容

Documented artifact:
Testing 1/10...
n = 54232
...
web3.exceptions.ContractLogicError: execution reverted: 11819604

### analysis: 终极挑战

上一问不难想到答案，但是实现起来比较折腾。这一问是比较难想到，但是一旦想到实现起来比较容易。 题目合约： 这一问跟第一问的唯一区别是，memorize 函数被限制成了 view，也就是只读的函数。在 EVM 层面，调用 view 的函数意味着生成的指令是 STATICCALL，这种函数调用里面不能出现任何对永久存储状态的改变（包括读写 Storage、转账、创建合约、自毁等），否则会报错回滚。 如果仍然按照第二问的思路，通过 gas 这单一信道的信息，是不可能传输 256 bit 的整数的，因为 gas 的取值范围一共就只有那么大。 仔细阅读 EVM 相关资料或者代码可以发现，EVM 执行过程中会维护 accessed_addresses 和 accessed_storage_keys 数据结构（注意它与交易参数中的 Access List 不同），这是在 EIP-2929 中定义的，并在去年的 Berlin 网络升级中启用（之后进行过一些修改）。 通俗地讲，就是 EVM 初次访问一些地址和存储单元的时候 gas 比较贵（“冷地址/存储”），而同一个交易内后续访问相同地址和存储单元的时

Documented artifact:
pragma solidity =0.8.17;

interface MemoryMaster {
    function memorize(uint256 n) external view;
    function recall() external view returns (uint256);
}

contract Challenge {
    function test(MemoryMaster m, uint256 n) external returns (bool) {
        m.memorize(n);
        uint256 recalled = m.recall();
        return recalled == n;
    }
}

### analysis: 终极挑战 (command 2)

上一问不难想到答案，但是实现起来比较折腾。这一问是比较难想到，但是一旦想到实现起来比较容易。 题目合约： 这一问跟第一问的唯一区别是，memorize 函数被限制成了 view，也就是只读的函数。在 EVM 层面，调用 view 的函数意味着生成的指令是 STATICCALL，这种函数调用里面不能出现任何对永久存储状态的改变（包括读写 Storage、转账、创建合约、自毁等），否则会报错回滚。 如果仍然按照第二问的思路，通过 gas 这单一信道的信息，是不可能传输 256 bit 的整数的，因为 gas 的取值范围一共就只有那么大。 仔细阅读 EVM 相关资料或者代码可以发现，EVM 执行过程中会维护 accessed_addresses 和 accessed_storage_keys 数据结构（注意它与交易参数中的 Access List 不同），这是在 EIP-2929 中定义的，并在去年的 Berlin 网络升级中启用（之后进行过一些修改）。 通俗地讲，就是 EVM 初次访问一些地址和存储单元的时候 gas 比较贵（“冷地址/存储”），而同一个交易内后续访问相同地址和存储单元的时

Documented artifact:
pragma solidity =0.8.17;

contract MemoryMaster {
    uint constant base = 0x100;
    function memorize(uint256 n) external view {
        for (uint i = 0; i > i) & 1 != 0) {
                uint x = address(uint160(base + i)).balance;
            }
        }
    }
    function recall() external view returns (uint256){
        uint n;
        for (uint i = 0; i < 256; i++) {
            uint start = gasleft();
            uint x = address(uint160(base + i)).balance;
            if (start - gasleft() < 1000) {
                n |= 1 << i;
            }
        }
        return n;
    }
}

## Source

- Repository: `USTC-Hackergame/hackergame2022-writeups`
- Path: `official/链上记忆大师/README.md`
- Commit: `8dd02cd4a1e1208d9e6e2c2c84953ef85845af07`
- URL: https://github.com/USTC-Hackergame/hackergame2022-writeups/blob/8dd02cd4a1e1208d9e6e2c2c84953ef85845af07/official/链上记忆大师/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
