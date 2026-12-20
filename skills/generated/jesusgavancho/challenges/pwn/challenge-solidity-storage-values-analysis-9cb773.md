---
id: challenge-solidity-storage-values-analysis-9cb773
name: solidity storage values analysis
description: Reference: https://tomatosauce.jp/datatype-bytesize/ In Solidity, each data type has the following size:
category: pwn
triggers: [solidity storage values analysis, general, unknown, solidity, storage, values, analysis]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-9edbaa0cd0db
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# solidity storage values analysis

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-9edbaa0cd0db.json` (`TECH-DE67C7700B109474`)
**Source validation:** `imported`

## When to use

- solidity storage values analysis
- general
- Unknown

## Steps

### 1. Access Storage Slot Values

Reference: https://coinsbench.com/12-privacy-ethernaut-explained-8ee480f303f2 Below is the Solidity contract example. The Solidity’s each slot can store data until 32 bytes. For example below, the ‘Slot 2’ stores multiple variables because each value is just 1 byte, which are 2 bytes in total so less than 32 bytes. Using Web3.js, we can get values of the above variables from outside.

```bash
contract Example {
    // Slot 0 (1 byte)
    bool public isOk = false;
    // Slot 1 (32 bytes)
    uint public money = 100;
    // Slot 2 (1 byte)
    uint8 private score = 10;
    // Slot 2 (1 byte)
    uint8 private quantity = 5;
    // Slot 3, 4, 5 (32 bytes for each element of array)
    bytes32[3] private data;
}
```

### 2. Access Storage Slot Values (command 2)

Reference: https://coinsbench.com/12-privacy-ethernaut-explained-8ee480f303f2 Below is the Solidity contract example. The Solidity’s each slot can store data until 32 bytes. For example below, the ‘Slot 2’ stores multiple variables because each value is just 1 byte, which are 2 bytes in total so less than 32 bytes. Using Web3.js, we can get values of the above variables from outside.

```bash
// Access slot 0
web3.eth.getStorageAt(contract.address, 0);
// Access slot 1
web3.eth.getStorageAt(contract.address, 1);
// Access slot 2
web3.eth.getStorageAt(contract.address, 2);
// Access slot 3 (data[0])
web3.eth.getStorageAt(contract.address, 3);
// Access slot 4 (data[1])
web3.eth.getStorageAt(contract.address, 4);
// Access stlo 5 (data[2])
web3.eth.getStorageAt(contract.address, 5);

// Proxy storage slot (0x123...)
web3.eth.storageAt(contract.address, "0x123...");
```

### 3. Display Values

There are methods to see the storage slot values in appropriate format.

```bash
const slotValue = await web3.eth.getStorageAt(contract.address, 0);

// for string value
web3.utils.toAscii(slotValue);
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
