# 链上预言家

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E65503EA1C5A7DAA`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: official/链上预言家/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/链上预言家/README.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

题目分类：general 题目分值：预测已知（200）+ 预测未知（250） 题目链接：http://{target_ip}:10101/?token=<REDACTED_SECRET> 「看，我可以预测你创建的以太坊智能合约的地址，然后向每个地址转账 114514 wei。」（此链接与本题解法无关） 「太过分了！我以后要用 CREATE2 来创建我的智能合约，并且用随机数作为种子，这样地址就不会被你提前猜到了。」 「猜不到是不可能的，不仅我可以猜到，我写的智能合约都可以猜到，不信你看看。」 下载题目源代码 你可以通过 nc {target_ip} 10100 来连接，也可以点击下面按钮打开网页终端。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Concept

题目分类：general 题目分值：预测已知（200）+ 预测未知（250） 题目链接：http://{target_ip}:10101/?token=<REDACTED_SECRET> 「看，我可以预测你创建的以太坊智能合约的地址，然后向每个地址转账 114514 wei。」（此链接与本题解法无关） 「太过分了！我以后要用 CREATE2 来创建我的智能合约，并且用随机数作为种子，这样地址就不会被你提前猜到了。」 「猜不到是不可能的，不仅我可以猜到，我写的智能合约都可以猜到，不信你看看。」 下载题目源代码 你可以通过 nc {target_ip} 10100 来连接，也可以点击下面按钮打开网页终端。 如果你不知道 nc 是什么，或者在使用上面的命令时遇到了困难，可以参考我们编写的 萌新入门手册：如何使用 nc/ncat？

## Objective

Reproduce the documented solution for 链上预言家 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 预测已知
- 预测已知 (command 2)
- 预测未知

## Tools

netcat

## Phases

### analysis: 预测已知

题目合约： 第一问比较简单，需要选手提交一个智能合约的字节码，这个智能合约要实现一个 predict 函数，用来预测题目合约创建的子合约的地址。做过智能合约题目的选手应该都可以解出来吧。（为什么解出人数这么少？2019 年我出的「韭菜银行」题目解出人数都比这道题多很多） 题目中提示了 CREATE2，通过 CREATE2 创建的智能合约地址是可以确定性计算出来的，根据 CREATE2 的 EIP，地址的计算公式是： keccak256( 0xff ++ address ++ salt ++ keccak256(init_code))[12:] 甚至可以很容易查到 Solidity 语言中如何计算 CREATE2 地址。 公式中 address 就是题目合约的地址，已经作为参数传给你的合约了（并且每次运行它都不会变）。 salt 就是题目合约中那个 bytes32 public seed，是公开变量，可以通过调用题目合约的 seed() 来查询。 init_code 是 Dummy 合约的字节码，想获取它可以自己编译，也可以从 Challenge 的字节码中抠出来，还可以在题目服务器上通

Documented artifact:
pragma solidity =0.8.9;

interface Predictor {
    function predict(address challenge) external returns (address);
}

contract Dummy {
    function hello() public pure returns (string memory) {
        return "Hello!";
    }
}

contract Challenge {
    bytes32 public seed;

    constructor(bytes32 _seed) {
        seed = _seed;
    }

    function create_child() public returns (address) {
        return address(new <REDACTED_FLAG>());
    }

    function predict_child(Predictor p) public returns (bool) {
        address predicted = p.predict(address(this));
        address real = create_child();
        return predicted == real;
    }
}

**Expected:** 608060405234801561001057600080fd5b5061017c806100206000396000f3fe608060405234801561001057600080fd5b506004361061002b5760003560e01c806319ff1d2114610030575b600080fd5b61003861004e565b6040516100459190610124565b60405180910390f35b60606040518060400160405280600681526020017f48656c6c6f210000000000000000000000000000000000000000000000000000815250905090565b600081519050919050565b600082825260208201905092915050565b60005b838110156100c55780820151818401526020810190506100aa565b838111156100d4576000848401525b50505050565b6000601f19601f8301169050919050565b60006100f68261008b565b6101008185610096565b93506101108185602086016100a7565b610119816100da565b840191505092915050565b6000602082019050818103600083015261013e81846100eb565b90509291505056fea2646970667358221220d65c19c2e3411473f3d909b5c1ceaa44b64961c56ca58c247accae052461048364736f6c63430008090033

### analysis: 预测已知 (command 2)

题目合约： 第一问比较简单，需要选手提交一个智能合约的字节码，这个智能合约要实现一个 predict 函数，用来预测题目合约创建的子合约的地址。做过智能合约题目的选手应该都可以解出来吧。（为什么解出人数这么少？2019 年我出的「韭菜银行」题目解出人数都比这道题多很多） 题目中提示了 CREATE2，通过 CREATE2 创建的智能合约地址是可以确定性计算出来的，根据 CREATE2 的 EIP，地址的计算公式是： keccak256( 0xff ++ address ++ salt ++ keccak256(init_code))[12:] 甚至可以很容易查到 Solidity 语言中如何计算 CREATE2 地址。 公式中 address 就是题目合约的地址，已经作为参数传给你的合约了（并且每次运行它都不会变）。 salt 就是题目合约中那个 bytes32 public seed，是公开变量，可以通过调用题目合约的 seed() 来查询。 init_code 是 Dummy 合约的字节码，想获取它可以自己编译，也可以从 Challenge 的字节码中抠出来，还可以在题目服务器上通

Documented artifact:
pragma solidity =0.8.9;

interface Challenge {
    function seed() external returns (bytes32);
}

contract Hack {
    function predict(address challenge) external returns (address) {
        return address(uint160(uint(keccak256(
            abi.encodePacked(bytes1(0xff), challenge, Challenge(challenge).seed(), keccak256(hex"608060405234801561001057600080fd5b5061017c806100206000396000f3fe608060405234801561001057600080fd5b506004361061002b5760003560e01c806319ff1d2114610030575b600080fd5b61003861004e565b6040516100459190610124565b60405180910390f35b60606040518060400160405280600681526020017f48656c6c6f210000000000000000000000000000000000000000000000000000815250905090565b600081519050919050565b600082825260208201905092915050565b60005b838110156100c55780820151818401526020810190506100aa565b838111156100d4576000848401525b50505050565b6000601f19601f8301169050919050565b60006100f68261008b565b6101008185610096565b93506101108185602086016100a7565b610119816100da565b840191505092915050565b

**Expected:** 608060405234801561001057600080fd5b5061017c806100206000396000f3fe608060405234801561001057600080fd5b506004361061002b5760003560e01c806319ff1d2114610030575b600080fd5b61003861004e565b6040516100459190610124565b60405180910390f35b60606040518060400160405280600681526020017f48656c6c6f210000000000000000000000000000000000000000000000000000815250905090565b600081519050919050565b600082825260208201905092915050565b60005b838110156100c55780820151818401526020810190506100aa565b838111156100d4576000848401525b50505050565b6000601f19601f8301169050919050565b60006100f68261008b565b6101008185610096565b93506101108185602086016100a7565b610119816100da565b840191505092915050565b6000602082019050818103600083015261013e81846100eb565b90509291505056fea2646970667358221220d65c19c2e3411473f3d909b5c1ceaa44b64961c56ca58c247accae052461048364736f6c63430008090033

### analysis: 预测未知

这一问很有趣，seed 变量变为了 private 变量，其他部分跟第一问完全一样。无论你怎么尝试，一个合约都不可能读到另一个合约的私有变量。（当然，私有变量并不私密，在公开的区块链上，任何人都可以直接读取私有变量的值。） 如果你调用题目合约的 create_child 函数，可以得到子合约的地址，但是这时子合约已经创建了，当判题函数 predict_child 再次调用 create_child 时，目标地址上已经有智能合约了，所以会失败，导致无法通过检查。 调用 create_child 函数才能得到子合约的地址，但是我们却不希望子合约被真的创建出来，怎么办呢？ 答案是使用 revert 来回滚 create_child 的调用，然后想办法把得到的地址“偷”出来。 在 EVM 中，一个 call 被 revert 的时候，它产生的所有副作用都会回滚，就跟无事发生过一样（除了消耗 gas）。 由于我们不能让 create_child 自己 revert，所以我们要把它包在一个函数里然后主动 revert。 EVM 中，一个 call 被 revert 的时候，你可以忽略这个错误，然后

Documented artifact:
pragma solidity =0.8.9;

interface Challenge {
    function create_child() external returns (address);
}

contract Hack {
    function predict(address challenge) external returns (address) {
        try this.revert_with_child_address(challenge) {
        } catch Error(string memory reason) {
            return abi.decode(bytes(reason), (address));
        }
    }

    function revert_with_child_address(address challenge) public {
        address a = Challenge(challenge).create_child();
        revert(string(abi.encode(a)));
    }
}

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `official/链上预言家/README.md`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/official/链上预言家/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
