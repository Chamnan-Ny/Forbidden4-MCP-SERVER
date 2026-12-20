# QuinEVM Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02C063844A14E891`
> Repository: pcw109550/write-up
> Original path: 2022/Lake/QuinEVM/README.md
> Source: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/Lake/QuinEVM/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2022
**Difficulty:** 

## Description

Do you even quine bro? nc chall.polygl0ts.ch 4800 quinevm.py

## Concept

Python script is given. Below code is the relevant logic to get flag. I must make verify method to return True. Upper python snippet first asks me to provide valid ethereum address, which satisfies below two conditions. If those conditions are met, I get flag. 1. Contract bytecode length must be less than 8. 2. Contract bytecode must be equal to the return value of method quinevm implemented in the contract. In other words, I must implement a quine), a program which takes no input and produces a copy of its own source code as its only output. I now know why the challenge name is QuinEVM.

## Objective

Reproduce the documented solution for QuinEVM Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Truffle to get flag
- Truffle to get flag (command 2)
- Truffle to get flag (command 3)

## Tools

curl, netcat, python

## Phases

### analysis: Analysis

Python script is given. Below code is the relevant logic to get flag. I must make verify method to return True. Upper python snippet first asks me to provide valid ethereum address, which satisfies below two conditions. If those conditions are met, I get flag. 1. Contract bytecode length must be less than 8. 2. Contract bytecode must be equal to the return value of method quinevm implemented in the contract. In other words, I must implement a quine), a program which takes no input and produces a

```python
def verify(addr):
    code = web3.eth.get_code(addr)
    if not 0 < len(code) < 8:
        return False

    contract = web3.eth.contract(addr, abi=[ { "inputs": [], "name": "quinevm", "outputs": [ { "internalType": "raw", "name": "", "type": "raw" } ], "stateMutability": "view", "type": "function" } ])
    return contract.caller.quinevm() == code

if __name__ == "__main__":
    addr = input("addr? ").strip()
    if verify(addr):
        gib_flag()
    else:
        print("https://i.imgflip.com/34mvav.jpg")
```

**Expected:** return True.

### flag_recovery: Truffle to get flag

There are bunch of toolkits to interact with rpc node. Hardhat, Foundry, curl, etc. This time, I will use Truffle to deploy and test my solution. Let me boot up truffle. This spawns truffle node and generates accounts which are funded. I also get interactive truffle shell: truffle(develop)>. Let me test my exploit and get deployed contract address. Attack.sol is implemented to deploy contracts using CREATE. TestAttack.sol tests using Attack.sol and check quine property. Provide --show-events to

```bash
truffle develop
```

**Expected:** show-events to get address value.

### flag_recovery: Truffle to get flag (command 2)

There are bunch of toolkits to interact with rpc node. Hardhat, Foundry, curl, etc. This time, I will use Truffle to deploy and test my solution. Let me boot up truffle. This spawns truffle node and generates accounts which are funded. I also get interactive truffle shell: truffle(develop)>. Let me test my exploit and get deployed contract address. Attack.sol is implemented to deploy contracts using CREATE. TestAttack.sol tests using Attack.sol and check quine property. Provide --show-events to

Documented artifact:
Truffle Develop started at http://127.0.0.1:9545/

Accounts:
(0) 0xe3d79d970545aad6656cf97c9b65ed657ff6acf4
...
truffle(develop)>

**Expected:** show-events to get address value.

### flag_recovery: Truffle to get flag (command 3)

There are bunch of toolkits to interact with rpc node. Hardhat, Foundry, curl, etc. This time, I will use Truffle to deploy and test my solution. Let me boot up truffle. This spawns truffle node and generates accounts which are funded. I also get interactive truffle shell: truffle(develop)>. Let me test my exploit and get deployed contract address. Attack.sol is implemented to deploy contracts using CREATE. TestAttack.sol tests using Attack.sol and check quine property. Provide --show-events to

Documented artifact:
contract Attack {
    event Result(address addr, bytes bytecode);

    function deployBytecode(bytes memory bytecode) public returns (address) {
        address addr;
        uint256 length = bytecode.length;
        /*
            NOTE: How to call create

            create(v, p, n)
            create new contract with code at memory p to p + n
            and send v wei
            and return the new address
        */
        assembly {
            addr := create(
                0,                   // 0 wei sent
                add(bytecode, 0x20), // ignore offset data. Can be hardcode to 0xa0 
                length               // bytecode length
            )
        }
        emit Result(addr, addr.code);
        return addr;
   }
}

**Expected:** show-events to get address value.

## Source

- Repository: `pcw109550/write-up`
- Path: `2022/Lake/QuinEVM/README.md`
- Commit: `a0f35e8a326e930238e72df933284fc14513e9e6`
- URL: https://github.com/pcw109550/write-up/blob/a0f35e8a326e930238e72df933284fc14513e9e6/2022/Lake/QuinEVM/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
