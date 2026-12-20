# solver

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2624CB2F1875347E`
> Repository: TCP1P/TCP1P-CTF-2024-Challenges-Public
> Original path: Blockchain/babyerc20/solver/README.md
> Source: https://github.com/TCP1P/TCP1P-CTF-2024-Challenges-Public/blob/2b2beba308ac57f743ee80593c86ce071245c406/Blockchain/babyerc20/solver/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TCP 1 P CTF 2024 Challenges Public
**Difficulty:** 

## Description

cast call $setup "coin()(address)" -r $rpc blockNumber 2 contractAddress cumulativeGasUsed 51046 effectiveGasPrice 3000000000 from 0xe40c61Ae2aca9567155764F49c860b848e332341 gasUsed 51046 logs [{"address":"0x4aee34cadaf9a67b8732a70fd89b254fa7d503a3","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef","0x000000000000000000000000e40c61ae2aca9567155764f49c860b848e332341","0x000000000000000000000000d0e6da23c807df939b5776c47941f966b9ac25d9"],"data":"0x0000000000000000000000000000000000000000000000000000000000000002","blockHash":"0xfe99af518aa33e6fc482489f6b1f2cf9bfcd8a709d2a47726098a9e831bb6fe0","blockNumber":"0x2","transactionHash":"0x7c586c2700dd2869d47c9db2d11cea0d25

## Concept

cast call $setup "coin()(address)" -r $rpc blockNumber 2 contractAddress cumulativeGasUsed 51046 effectiveGasPrice 3000000000 from 0xe40c61Ae2aca9567155764F49c860b848e332341 gasUsed 51046 logs [{"address":"0x4aee34cadaf9a67b8732a70fd89b254fa7d503a3","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef","0x000000000000000000000000e40c61ae2aca9567155764f49c860b848e332341","0x000000000000000000000000d0e6da23c807df939b5776c47941f966b9ac25d9"],"data":"0x0000000000000000000000000000000000000000000000000000000000000002","blockHash":"0xfe99af518aa33e6fc482489f6b1f2cf9bfcd8a709d2a47726098a9e831bb6fe0","blockNumber":"0x2","transactionHash":"0x7c586c2700dd2869d47c9db2d11cea0d25

## Objective

Reproduce the documented solution for solver and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Information
- Information (command 2)
- Information (command 3)

## Phases

### analysis: Information

cast call $setup "coin()(address)" -r $rpc blockNumber 2 contractAddress cumulativeGasUsed 51046 effectiveGasPrice 3000000000 from 0xe40c61Ae2aca9567155764F49c860b848e332341 gasUsed 51046 logs [{"address":"0x4aee34cadaf9a67b8732a70fd89b254fa7d503a3","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef","0x000000000000000000000000e40c61ae2aca9567155764f49c860b848e332341","0x000000000000000000000000d0e6da23c807df939b5776c47941f966b9ac25d9"],"data":"0x0000000000000000000000

Documented artifact:
## Exploitation

- The intended solution in here, is because `require(balanceOf[msg.sender] - _value >= 0, "Insufficient Balance");` is invalid. This code can lead to *Improper Validation* and *Integer Underflow*, for Solidity versions before 0.8.0, it’s a good idea to use the [SafeMath](https://github.com/ConsenSysMesh/openzeppelin-solidity/blob/master/contracts/math/SafeMath.sol) library to handle such cases more safely. 

- This specific check might not always be accurate or sufficient because it could lead to unexpected behavior. For example, if `balances[msg.sender]` is **1** and `_value` is **2**, the result of `balances[msg.sender]` - `_value` would be **-1**, which is negative. However, instead of throwing an error, Solidity handles this by *underflowing*.

- In this case, the number wraps around to the maximum value that can be stored in the type, which for **uint256** is:

**Expected:** - Thus, if `balances[msg.sender]` is **1** and you subtract **2**, the result will wrap around to the largest possible value for **uint256**, which is the number above.

- In this case, if an attacker sends greater amount than the balance, solidity will pass the checks because the result is non-negative value, so we can send greater amount than the balance.
...
Output :
...
- After transfering, we need to call `setPlayer()` and pass our wallet address from web launcher
...
Output :

### analysis: Information (command 2)

cast call $setup "coin()(address)" -r $rpc blockNumber 2 contractAddress cumulativeGasUsed 51046 effectiveGasPrice 3000000000 from 0xe40c61Ae2aca9567155764F49c860b848e332341 gasUsed 51046 logs [{"address":"0x4aee34cadaf9a67b8732a70fd89b254fa7d503a3","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef","0x000000000000000000000000e40c61ae2aca9567155764f49c860b848e332341","0x000000000000000000000000d0e6da23c807df939b5776c47941f966b9ac25d9"],"data":"0x0000000000000000000000

**Expected:** - Thus, if `balances[msg.sender]` is **1** and you subtract **2**, the result will wrap around to the largest possible value for **uint256**, which is the number above.

- In this case, if an attacker sends greater amount than the balance, solidity will pass the checks because the result is non-negative value, so we can send greater amount than the balance.
...
Output :
...
- After transfering, we need to call `setPlayer()` and pass our wallet address from web launcher
...
Output :

### analysis: Information (command 3)

cast call $setup "coin()(address)" -r $rpc blockNumber 2 contractAddress cumulativeGasUsed 51046 effectiveGasPrice 3000000000 from 0xe40c61Ae2aca9567155764F49c860b848e332341 gasUsed 51046 logs [{"address":"0x4aee34cadaf9a67b8732a70fd89b254fa7d503a3","topics":["0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef","0x000000000000000000000000e40c61ae2aca9567155764f49c860b848e332341","0x000000000000000000000000d0e6da23c807df939b5776c47941f966b9ac25d9"],"data":"0x0000000000000000000000

**Expected:** - Thus, if `balances[msg.sender]` is **1** and you subtract **2**, the result will wrap around to the largest possible value for **uint256**, which is the number above.

- In this case, if an attacker sends greater amount than the balance, solidity will pass the checks because the result is non-negative value, so we can send greater amount than the balance.
...
Output :
...
- After transfering, we need to call `setPlayer()` and pass our wallet address from web launcher
...
Output :

## Source

- Repository: `TCP1P/TCP1P-CTF-2024-Challenges-Public`
- Path: `Blockchain/babyerc20/solver/README.md`
- Commit: `2b2beba308ac57f743ee80593c86ce071245c406`
- URL: https://github.com/TCP1P/TCP1P-CTF-2024-Challenges-Public/blob/2b2beba308ac57f743ee80593c86ce071245c406/Blockchain/babyerc20/solver/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
