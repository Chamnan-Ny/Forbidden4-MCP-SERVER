# Capture The Flag - CODEGATE 2022 Finals Blockchain Challenge Look It Up Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3A5E6506F6400BBF`
> Repository: pcw109550/write-up
> Original path: 2022/CODEGATE/Final/Look_It_Up/README.md
> Source: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/CODEGATE/Final/Look_It_Up/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2022
**Difficulty:** 

## Description

Submitted to KAIST Orakle Blockchain Academy Hi. The KAIST GoN team won the CODEGATE 2022 International Hacking Defense Competition (CTF) university division held on November 7 and 8, 2022. Our team consisted of a team of 4 including me, and I contributed by solving problems related to blockchain and cryptography during the finals. In this article, I would like to introduce CTF, solve the blockchain problem (problem name: Look It Up) that was presented in the finals, and deal with the background knowledge to understand it. I hope this article is a pleasant starting point for understanding blockchain security. If you want to directly go to solutions for Look It Up challenge, jump here.

## Concept

Method arguments must satisfy the following conditions. 1. $n + 1$ is a power of 2. 2. The length of $f$ is $n$. The length of $t$, $s_{1}$, and $s_{2}$ is $n + 1$. 3. Elements that make up $f$, $t$, $s_{1}$, and $s_{2}$ are finite field $GF(p )$ elements(all must be non-negative integers less than $p$). It is because $p$ is prime.

## Objective

Reproduce the documented solution for Capture The Flag - CODEGATE 2022 Finals Blockchain Challenge Look It Up Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- A taste of the CTF problem
- Recon
- Recon (command 2)
- Recon (command 3)

## Tools

netcat, python, strings, file

## Phases

### analysis: A taste of the CTF problem

Let's take a very simple blockchain problem as an example. The Ethereum smart contract code and its address below will be given to the problem solver. The intent of the problem is clear. We need to figure out the value of flag. At first glance, it seems that we have to pay 10000 ETH to get a 'flag' by calling the payable 'query' method. But we don't have that much money. What should I do? All data above the smart contract is readable! even if the variable is declared private. Using getStorageAt

Documented artifact:
contract Challenge {
    string private flag;

    constructor(string memory _flag) {
        flag = _flag;
    }

    function query() public payable returns (string memory) {
        require(msg.value >= 10000 ether);
        return flag;
    }
}

### recon: Recon

A Description of the problem. After reading the description, it says that the infrastructure used in Paradigm CTF was used. Let's connect to the given problem endpoint. Using the nc command, interact with the problem using the given IP and PORT (Currently, the problem server is shut down and cannot connect to the endpoint. Infrastructure can be used to build the same environment). To tinker with the problem, I entered action(1) and ticket(kaistgonbestteam) as Stdin. Stdout to it yields: It is sa

Documented artifact:
Oh wow, a solidity code. I have zero knowledge on solidity code. Better look it up.

This is deployed using Paradigm CTF 2022's dockerfiles. For example, see

https://github.com/paradigmxyz/paradigm-ctf-2022/tree/main/sourcecode
https://github.com/paradigmxyz/paradigm-ctf-infrastructure
In other words, this is deployed using foundry's default settings. Please test your solutions before deploying the challenge.

Also, make sure to kill your instances after you get the flag.

nc {target_ip} 31337

**Expected:** return true solves the problem.

### recon: Recon (command 2)

A Description of the problem. After reading the description, it says that the infrastructure used in Paradigm CTF was used. Let's connect to the given problem endpoint. Using the nc command, interact with the problem using the given IP and PORT (Currently, the problem server is shut down and cannot connect to the endpoint. Infrastructure can be used to build the same environment). To tinker with the problem, I entered action(1) and ticket(kaistgonbestteam) as Stdin. Stdout to it yields: It is sa

```bash
nc {target_ip} 31337
1 - launch new instance
2 - kill instance
3 - get flag
action? 1
ticket please: kaistgonbestteam
```

**Expected:** return true solves the problem.

### recon: Recon (command 3)

A Description of the problem. After reading the description, it says that the infrastructure used in Paradigm CTF was used. Let's connect to the given problem endpoint. Using the nc command, interact with the problem using the given IP and PORT (Currently, the problem server is shut down and cannot connect to the endpoint. Infrastructure can be used to build the same environment). To tinker with the problem, I entered action(1) and ticket(kaistgonbestteam) as Stdin. Stdout to it yields: It is sa

Documented artifact:
your private blockchain has been deployed
it will automatically terminate in 30 minutes
here's some useful information
uuid:           13d5525e-d46f-4b30-861c-ab2b16be2eff
rpc endpoint:   http://{target_ip}:8545/13d5525e-d46f-4b30-861c-ab2b16be2eff
private key:    0xa6855daade7763293890ba6f8aceec84c40811653d22970650db5f7a962e52d3
setup contract: 0x5aB95D9cabC56DA53767904dD1884A918fa17902

**Expected:** return true solves the problem.

### analysis: Passing `challenge1`

$\beta$ and $\gamma$ are calculated as: Since the keccak256 method is the Cryptographic Hash Function (CHF), avalanche effect is satisfied. In simple terms, even if the input changes slightly, the output changes a lot (with a 50% chance each bit in the output is flipped). Also, the abi.encode method encodes various data including dynamic types. We avoid abi collision using encoding. abi.encode is an affine function with a one-to-one correspondence (bijectivity). To put it simply, it is a transfo

Documented artifact:
bytes32 beta = keccak256(abi.encode(n, f, t, s1, s2, uint256(1)));
bytes32 gamma = keccak256(abi.encode(n, f, t, s1, s2, uint256(2)));

**Expected:** output changes a lot (with a 50% chance each bit in the output is flipped).

### analysis: Passing `challenge2`

The logic for calculating $\beta$ and $\gamma$ compared to challenge1 has been replaced with a Solidity inline assembly. Similar to challenge1, it computes $\beta$ and $\gamma$ with the keccak256 opcode. So, why not use the result of challenge1 as it is? Not a chance. The following require is added. The newly added contraint gives me a headache. It is not easy to find an input that satisfies $s_{1}[n] = s_{2}[0]$ even with a long manual calcuation. Let's think more mathematically. $\beta$ and $\

Documented artifact:
require(s1[n] == s2[0], "middle equality check failed");

### analysis: EVM Assembly Analysis

If so, the assumption made above is wrong. Naturally, we start thinking about why the logic for calculating $\beta$ and $\gamma$ has changed. Let's take a look at the inline assembly step by step to check again whether $\beta$ and $\gamma$ are really determined according to the method arguments we entered. Let's refer to EVM Opcode Specification. 1. mload(0x40): ptr = memory[0x40:0x40 + 32]. In 0x40, EVM's free memory pointer is stored. It is to first secure the location of memory necessary for

Documented artifact:
uint256 len = (12 + 4 * n) * 0x20;
bytes32 beta; bytes32 gamma;
assembly {
    let ptr := mload(0x40)
    calldatacopy(ptr, 4, len)
    mstore(add(ptr, len), 1)
    beta := keccak256(ptr, add(len, 32))
    mstore(add(ptr, len), 2)
    gamma := keccak256(ptr, add(len, 32))
}

### analysis: Transaction Calldata Layout

Here is a detailed article dealing with the structure of calldata. Let's understand calldata structure by referring to this content. Let's first create a calldata which method function challenge2(uint256 n, uint256[] memory f, uint256[] memory t, uint256[] memory s1, uint256[] memory s2) is called with the following arguments. It cannot pass challenge2, but it is for figuring out the calldata structure. $$ n = 3, f = [1, 2, 3], t = [4, 5, 6, 7], s_{1} = [8, 9, 10, 11], s_{2} = [12, 13, 14, 15] $

```python
from solcx import compile_source, install_solc
from web3 import HTTPProvider, Web3

web3 = Web3()

install_solc(version="0.8.0")

with open("Challenge.sol") as f:
    source = f.read()

compiled_sol = compile_source(source, output_values=["abi", "bin"])

challenge = web3.eth.contract(
    abi=compiled_sol[":Challenge"]["abi"],
    bytecode=compiled_sol[":Challenge"]["bin"],
)

n = 0x3
f = [0x1, 0x2, 0x3]
t = [0x4, 0x5, 0x6, 0x7]
s1 = [0x8, 0x9, 0xa, 0xb]
s2 = [0xc, 0xd, 0xe, 0xf]

calldata = challenge.functions.challenge2(n, f, t, s1, s2)._encode_transaction_data()
# remove 0x prefix and remove function selector b6ebb13b
layout = bytes.fromhex(calldata.lstrip("0x"))[4:]
for i in range(len(layout) // 32):
    print("{:03x}".format(i * 32), layout[32 * i : 32 * i + 32].hex())
```

**Expected:** The result is presented below.

### analysis: Transaction Calldata Layout (command 2)

Here is a detailed article dealing with the structure of calldata. Let's understand calldata structure by referring to this content. Let's first create a calldata which method function challenge2(uint256 n, uint256[] memory f, uint256[] memory t, uint256[] memory s1, uint256[] memory s2) is called with the following arguments. It cannot pass challenge2, but it is for figuring out the calldata structure. $$ n = 3, f = [1, 2, 3], t = [4, 5, 6, 7], s_{1} = [8, 9, 10, 11], s_{2} = [12, 13, 14, 15] $

Documented artifact:
000 0000000000000000000000000000000000000000000000000000000000000003    # 1st argument: n = 0x3
020 00000000000000000000000000000000000000000000000000000000000000a0    # 2nd argument offset: f starts at 0x0a0
040 0000000000000000000000000000000000000000000000000000000000000120    # 3rd argument offset: t starts at 0x120
060 00000000000000000000000000000000000000000000000000000000000001c0    # 4th argument offset: s1 starts at 0x1c0
080 0000000000000000000000000000000000000000000000000000000000000260    # 5th argument offset: s2 starts at 0x260
0a0 0000000000000000000000000000000000000000000000000000000000000003    # 2nd argument: f.length = 0x3
0c0 0000000000000000000000000000000000000000000000000000000000000001    # 2nd argument: f[0] = 0x1
0e0 0000000000000000000000000000000000000000000000000000000000000002    # 2nd argument: f[1] = 0x2
100 0000000000000000000000000000000000000000000000000000000000000003    # 2nd argument: f[2] = 0x3
120 00000000000000000000000

**Expected:** The result is presented below.

### analysis: Calldata Offset Manipulation to Fix $\beta$ and $\gamma$

If $\beta$ and $\gamma$ are fixed values regardless of input arguments, and if they are known values, is it easy to find an input that satisfies the equations $A$ and $s_{1}[n] = s_{2}[0]$? As we did in challenge1, let's observe the equation $A$ again. $$ (1 + \beta)^{n} \prod_{i=0}^{n} (\gamma (1 + \beta) + t[i + 1] \beta + t[i]) \prod_{i=0}^{n} (\gamma + f[i]) = \newline \prod_{i=0}^{n} (\gamma (1 + \beta) + s_{1}[i + 1] \beta + s_{1}[i]) \prod_{i=0}^{n} (\gamma (1 + \beta) + s_{2}[i + 1] \bet

Documented artifact:
...
020 00000000000000000000000000000000000000000000000000000000000000a0    # 2nd argument offset: f starts at 0x0a0
...
0a0 0000000000000000000000000000000000000000000000000000000000000003    # 2nd argument: f.length = 0x3
0c0 0000000000000000000000000000000000000000000000000000000000000001    # 2nd argument: f[0] = 0x1
0e0 0000000000000000000000000000000000000000000000000000000000000002    # 2nd argument: f[1] = 0x2
100 0000000000000000000000000000000000000000000000000000000000000003    # 2nd argument: f[2] = 0x3
...

### analysis: Calldata Offset Manipulation to Fix $\beta$ and $\gamma$ (command 2)

If $\beta$ and $\gamma$ are fixed values regardless of input arguments, and if they are known values, is it easy to find an input that satisfies the equations $A$ and $s_{1}[n] = s_{2}[0]$? As we did in challenge1, let's observe the equation $A$ again. $$ (1 + \beta)^{n} \prod_{i=0}^{n} (\gamma (1 + \beta) + t[i + 1] \beta + t[i]) \prod_{i=0}^{n} (\gamma + f[i]) = \newline \prod_{i=0}^{n} (\gamma (1 + \beta) + s_{1}[i + 1] \beta + s_{1}[i]) \prod_{i=0}^{n} (\gamma (1 + \beta) + s_{2}[i + 1] \bet

Documented artifact:
...
020 0000000000000000000000000000000000000000000000000000000000000300    # 2nd argument modified offset: f starts at 0x300
...
0a0 0000000000000000000000000000000000000000000000000000000000000000    # dummy value: 0x0
0c0 0000000000000000000000000000000000000000000000000000000000000000    # dummy value: 0x0
0e0 0000000000000000000000000000000000000000000000000000000000000000    # dummy value: 0x0
100 0000000000000000000000000000000000000000000000000000000000000000    # dummy value: 0x0
...
300 0000000000000000000000000000000000000000000000000000000000000003    # 2nd argument: f.length = 0x3
320 0000000000000000000000000000000000000000000000000000000000000001    # 2nd argument: f[0] = 0x1
340 0000000000000000000000000000000000000000000000000000000000000002    # 2nd argument: f[1] = 0x2
360 0000000000000000000000000000000000000000000000000000000000000003    # 2nd argument: f[2] = 0x3

### analysis: Calldata Offset Manipulation to Fix $\beta$ and $\gamma$ (command 3)

If $\beta$ and $\gamma$ are fixed values regardless of input arguments, and if they are known values, is it easy to find an input that satisfies the equations $A$ and $s_{1}[n] = s_{2}[0]$? As we did in challenge1, let's observe the equation $A$ again. $$ (1 + \beta)^{n} \prod_{i=0}^{n} (\gamma (1 + \beta) + t[i + 1] \beta + t[i]) \prod_{i=0}^{n} (\gamma + f[i]) = \newline \prod_{i=0}^{n} (\gamma (1 + \beta) + s_{1}[i + 1] \beta + s_{1}[i]) \prod_{i=0}^{n} (\gamma (1 + \beta) + s_{2}[i + 1] \bet

Documented artifact:
000 0000000000000000000000000000000000000000000000000000000000000003    # 1st argument: n = 0x3
020 0000000000000000000000000000000000000000000000000000000000000300    # 2nd argument modified offset: f starts at 0x300
040 0000000000000000000000000000000000000000000000000000000000000380    # 3rd argument modified offset: t starts at 0x380
060 0000000000000000000000000000000000000000000000000000000000000420    # 4th argument modified offset: s1 starts at 0x420
080 00000000000000000000000000000000000000000000000000000000000004c0    # 5th argument modified offset: s2 starts at 0x4c0
0a0 0000000000000000000000000000000000000000000000000000000000000000    # dummy value: 0x0
0c0 0000000000000000000000000000000000000000000000000000000000000000    # dummy value: 0x0
0e0 0000000000000000000000000000000000000000000000000000000000000000    # dummy value: 0x0
100 0000000000000000000000000000000000000000000000000000000000000000    # dummy value: 0x0
120 00000000000000000000000

## Source

- Repository: `pcw109550/write-up`
- Path: `2022/CODEGATE/Final/Look_It_Up/README.md`
- Commit: `a0f35e8a326e930238e72df933284fc14513e9e6`
- URL: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/CODEGATE/Final/Look_It_Up/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
