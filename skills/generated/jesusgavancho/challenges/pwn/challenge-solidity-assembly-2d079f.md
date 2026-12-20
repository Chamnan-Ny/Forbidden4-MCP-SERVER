---
id: challenge-solidity-assembly-2d079f
name: solidity assembly
description: Public write-up for solidity assembly.
category: pwn
triggers: [solidity assembly, general, unknown, solidity, assembly]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-5e53c7c36dd3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# solidity assembly

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-5e53c7c36dd3.json` (`TECH-A69A6FB5DCFB5E74`)
**Source validation:** `imported`

## When to use

- solidity assembly
- general
- Unknown

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
pragma solidity ^0.8.0;

contract Simple {
	constructor(address _addr) {
		assembly {
			// Get the size of the code
			let size := extcodesize(_addr);
			// Allocate output byte array
			code := mload(0x40);
			// New "memory end" including padding
			mstore(0x40, add(code, and(add(add(size, 0x20), 0x1f), not(0x1f))));
			// Store length in memory
			mstore(code, size);
			// Retrieve the code
			extcodecopy(addr, add(code, 0x20), 0, size);
		}
	}
}
```

### 2. Documented command 2

Run the documented command 2 and inspect its output.

```bash
pragma solidity ^0.8.0;

contract Opcode {
  constructor() {
		address myContract;
    bytes memory opcode = "\x60\x0a\x60\x0c\x60\x00\x39\x60\x0a\x60\x00\xf3\x60\x2a\x60\x80\x52\x60\x20\x60\x80\xf3";

    assembly {
        myContract := create(0, add(opcode, 0x20), mload(opcode))
    }

    // Some code here...
  }
}
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
