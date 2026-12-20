# Web3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F71D2EAD042857B6`
> Repository: ByamB4/Common-CTF-Challenges
> Original path: web3/README.md
> Source: https://github.com/ByamB4/Common-CTF-Challenges/blob/fa3d3f5fd43e723c163ef2fe568c6c724091745f/web3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Common CTF Challenges
**Difficulty:** 

## Description

Use explorers/analyzers to understand contract flows before manual calls Look for mis-set ownership, insecure delegatecalls, or unchecked external calls Check for integer overflow in Solidity < 0.8.0 Always verify msg.sender vs tx.origin usage

## Concept

Dedaub - Contract decompiler Etherscan Decompiler Remix IDE - Browser IDE Slither - Static analyzer Mythril - Security analysis

## Objective

Reproduce the documented solution for Web3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reentrancy
- Integer Overflow/Underflow (pre-0.8.0)
- tx.origin vs msg.sender
- Delegatecall

## Tools

curl, python

## Phases

### analysis: Reentrancy

Perform the documented Reentrancy step.

Documented artifact:
// VULNERABLE
function withdraw() public {
    uint amount = balances[msg.sender];
    (bool success, ) = msg.sender.<REDACTED_FLAG>("");  // External call BEFORE state update
    balances[msg.sender] = 0;  // State change after external call!
}

// FIXED - Checks-Effects-Interactions pattern
function withdraw() public {
    uint amount = balances[msg.sender];
    balances[msg.sender] = 0;  // State change BEFORE external call
    (bool success, ) = msg.sender.<REDACTED_FLAG>("");
}

### analysis: Integer Overflow/Underflow (pre-0.8.0)

Perform the documented Integer Overflow/Underflow (pre-0.8.0) step.

Documented artifact:
// Solidity < 0.8.0 - vulnerable
uint8 balance = 255;
balance += 1;  // Now 0!

uint8 balance = 0;
balance -= 1;  // Now 255!

### analysis: tx.origin vs msg.sender

Perform the documented tx.origin vs msg.sender step.

Documented artifact:
// VULNERABLE - can be exploited via phishing
function transfer(address to, uint amount) public {
    require(tx.origin == owner);  // Bad!
    // ...
}

// FIXED
function transfer(address to, uint amount) public {
    require(msg.sender == owner);  // Good
    // ...
}

### analysis: Delegatecall

Perform the documented Delegatecall step.

Documented artifact:
// DANGEROUS - context preservation
// Caller's storage is modified, not callee's
(bool success, ) = targetContract.delegatecall(data);

### analysis: Local Development

Perform the documented Local Development step.

```bash
# Foundry (recommended)
curl -L https://foundry.paradigm.xyz | bash
foundryup

# Create project
forge init myproject
forge build
forge test -vvv

# Deploy
forge create --rpc-url $RPC_URL --private-key $PRIVATE_KEY src/Contract.sol:Contract
```

### analysis: Hardhat

Perform the documented Hardhat step.

```bash
npx hardhat init
npx hardhat compile
npx hardhat test
npx hardhat run scripts/deploy.js
```

### analysis: Web3.py

Perform the documented Web3.py step.

```python
from web3 import Web3

# Connect
w3 = Web3(Web3.HTTPProvider('http://localhost:8545'))

# Load contract
contract = w3.eth.contract(address=addr, abi=abi)

# Read
result = contract.functions.someFunction().call()

# Write
tx = contract.functions.someFunction().transact({'from': account})
```

### analysis: Cast (Foundry)

Perform the documented Cast (Foundry) step.

```bash
# Call function
cast call $CONTRACT "balanceOf(address)" $ADDR --rpc-url $RPC

# Send transaction
cast send $CONTRACT "transfer(address,uint256)" $TO 1000 --rpc-url $RPC --private-key $KEY

# Decode calldata
cast calldata-decode "transfer(address,uint256)" $DATA
```

### analysis: ethers.js

Perform the documented ethers.js step.

```javascript
const { ethers } = require("ethers");

const provider = new ethers.JsonRpcProvider("http://localhost:8545");
const contract = new ethers.Contract(address, abi, provider);

// Read
const result = await contract.someFunction();

// Write (needs signer)
const signer = new ethers.Wallet(privateKey, provider);
const tx = await contract.connect(signer).someFunction();
```

### analysis: Local node

Perform the documented Local node step.

```bash
# Anvil (Foundry)
anvil

# Hardhat
npx hardhat node

# Ganache
ganache-cli
```

### analysis: Get test ETH

Perform the documented Get test ETH step.

```bash
# Anvil provides funded accounts
# Use first account private key for testing
cast send --private-key 0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80 $TARGET 1ether
```

## Source

- Repository: `ByamB4/Common-CTF-Challenges`
- Path: `web3/README.md`
- Commit: `fa3d3f5fd43e723c163ef2fe568c6c724091745f`
- URL: https://github.com/ByamB4/Common-CTF-Challenges/blob/fa3d3f5fd43e723c163ef2fe568c6c724091745f/web3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
