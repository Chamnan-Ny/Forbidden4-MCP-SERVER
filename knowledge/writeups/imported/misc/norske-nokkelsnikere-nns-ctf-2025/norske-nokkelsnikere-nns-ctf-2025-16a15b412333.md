# huffameg

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46012BADDBFCA5E1`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: writeups/blockchain/huffameg/datasnok/README.md
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/blockchain/huffameg/datasnok/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

I don't understand, this just needs to return true! Hey Alexa, play "Tante Sofies sinte vise" until we've solved this challenge...

## Concept

I don't understand, this just needs to return true! Hey Alexa, play "Tante Sofies sinte vise" until we've solved this challenge...

## Objective

Reproduce the documented solution for huffameg and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The Challenge
- Exploitation

## Tools

python, strings

## Phases

### analysis: The Challenge

The solution seems simple at first - we need to call solve() with a parameter that is not SOLVE_SIG. Easy peasy, right? Let's just do that and... oh wait. We also need to be the owner to call solve(). But don't worry! We have implementation.sol that gives us the function callFunction(). With that detour, the solve() function gets called by the owner and we get our flag, right? Right?!

Documented artifact:
function callFunction(string memory functionName) external returns (bool success) {
    string memory functionSignature = string(abi.encodePacked(functionName, "()"));
    bytes4 selector = bytes4(keccak256(bytes(functionSignature)));
    bytes32 fullHash = keccak256(bytes(functionSignature));
    bytes memory callData = abi.encodePacked(selector, fullHash);
    (success, ) = address(challengeContract).call(callData);
    if (success) {
        isSolved = true;
    }
    return success;
}

**Expected:** gives us the function callFunction().

### exploitation: Exploitation

Now we send this collision string to the callFunction() at the implementation address: We check the website for the emitted flag and collect our prize: Flag: <REDACTED_FLAG>

```bash
cast send 0x6f1A46aacCD557F42d349b4999A1d63b10fdD37e "callFunction(string)" "d6l3eB" \
  --rpc-url https://c423299b-f15c-4b75-87f6-c2b92183f62b.chall.nnsc.tf/rpc \
  --private-key 0x441f31fe4bc26e0735af1e2b9bc18472cc10f5110c77e63463e8585e5150a141
```

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `writeups/blockchain/huffameg/datasnok/README.md`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/writeups/blockchain/huffameg/datasnok/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
