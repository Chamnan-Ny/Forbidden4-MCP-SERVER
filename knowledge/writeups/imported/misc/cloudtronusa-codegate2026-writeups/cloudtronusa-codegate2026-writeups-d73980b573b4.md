# blockchain/conero

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-63EE7FB2B6075B34`
> Repository: CloudTronUSA/codegate2026-writeups
> Original path: blockchain/conero.md
> Source: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/blockchain/conero.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

conero is a blockchain challenge built around a custom geth binary. The web service spins up a fresh temporary chain instance, gives us a funded player key, proxies a restricted set of JSON-RPC calls, and checks whether we managed to manipulate the on-chain state into a very specific final condition. The final solution is a repeated-spend attack against a single deposited note. The bug is that the codebase contains a function that canonicalizes and subgroup-checks Ed25519 key images, but the actual ring-signature verifier does not use it. Because Ed25519 has an 8-element torsion subgroup, that omission lets us derive 8 distinct raw key-image encodings from one valid spend. The chain tracks spent notes by the raw key-image bytes, so each torsion-adjusted version is accepted as a fresh spend even though they all represent the same note.

## Concept

conero is a blockchain challenge built around a custom geth binary. The web service spins up a fresh temporary chain instance, gives us a funded player key, proxies a restricted set of JSON-RPC calls, and checks whether we managed to manipulate the on-chain state into a very specific final condition. The final solution is a repeated-spend attack against a single deposited note. The bug is that the codebase contains a function that canonicalizes and subgroup-checks Ed25519 key images, but the actual ring-signature verifier does not use it. Because Ed25519 has an 8-element torsion subgroup, that omission lets us derive 8 distinct raw key-image encodings from one valid spend. The chain tracks spent notes by the raw key-image bytes, so each torsion-adjusted version is accepted as a fresh spend even though they all represent the same note.

## Objective

Reproduce the documented solution for blockchain/conero and recover the flag.

## Prerequisites

- Install: npm install

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Read the instancer first, because it defines the target state
- 1. Read the instancer first, because it defines the target state (command 2)
- 1. Read the instancer first, because it defines the target state (command 3)
- 2. Enumerate the `Conero` surface area inside the binary

## Tools

gdb, objdump, strings, file

## Phases

### analysis: 1. Read the instancer first, because it defines the target state

The important code is in src/instancer/main.go. The first goal is to answer four questions: 1. What on-chain state unlocks the flag? 2. What funds do we start with? 3. How many transactions can we send? 4. What RPC methods are actually available remotely? The flag condition is implemented in handleFlag: This tells us exactly what the chain must look like at the end: the balance of the pool address 0x00000000000000000000000000000000000010c0 must be zero the balance of 0x00000000000000000000000000

```go
func handleFlag(w http.ResponseWriter, r *http.Request, uuid string) {
    ...
    poolAddr := common.HexToAddress(cfg.ConeroPoolAddress)
    addr1337 := common.HexToAddress("0x1337")
    poolBalance, err := fetchBalance(instance.Port, poolAddr)
    ...
    balance1337, err := fetchBalance(instance.Port, addr1337)
    ...
    initialPoolWei, ok := new(big.Int).SetString(cfg.DepositAmountWei, 10)
    ...
    initialPool := new(big.Int).Mul(big.NewInt(int64(cfg.PrefundAccountCount)), initialPoolWei)
    if poolBalance.Cmp(big.NewInt(0)) != 0 {
        writeJSON(w, http.StatusOK, map[string]any{"ok": false, "message": "pool balance is not zero"})
        return
    }
    if balance1337.Cmp(initialPool) <= 0 {
        writeJSON(w, http.StatusOK, map[string]any{"ok": false, "message": "0x1337 balance is not greater than initial deposit pool"})
        return
    }
    ...
}
```

**Expected:** gives us a ready-to-use player key.

### analysis: 1. Read the instancer first, because it defines the target state (command 2)

The important code is in src/instancer/main.go. The first goal is to answer four questions: 1. What on-chain state unlocks the flag? 2. What funds do we start with? 3. How many transactions can we send? 4. What RPC methods are actually available remotely? The flag condition is implemented in handleFlag: This tells us exactly what the chain must look like at the end: the balance of the pool address 0x00000000000000000000000000000000000010c0 must be zero the balance of 0x00000000000000000000000000

```go
cfg := config{
    ConeroPoolAddress:   envOrDefault("CONERO_POOL_ADDRESS", "0x00000000000000000000000000000000000010c0"),
    PlayerPrefundWei:    envOrDefault("PLAYER_PREFUND_WEI", "1100000000000000000"),
    PrefundBalanceWei:   envOrDefault("PREFUND_BALANCE_WEI", "7100000000000000000"),
    DepositAmountWei:    envOrDefault("DEPOSIT_AMOUNT_WEI", "7000000000000000000"),
    PrefundAccountCount: mustParseIntEnv("PREFUND_ACCOUNT_COUNT", 1),
    ...
}
```

**Expected:** gives us a ready-to-use player key.

### analysis: 1. Read the instancer first, because it defines the target state (command 3)

The important code is in src/instancer/main.go. The first goal is to answer four questions: 1. What on-chain state unlocks the flag? 2. What funds do we start with? 3. How many transactions can we send? 4. What RPC methods are actually available remotely? The flag condition is implemented in handleFlag: This tells us exactly what the chain must look like at the end: the balance of the pool address 0x00000000000000000000000000000000000010c0 must be zero the balance of 0x00000000000000000000000000

```go
n := countSendRawTransactionInBody(body)
if n > 0 {
    sendRawTxMu.Lock()
    cur := sendRawTxCountByUUID[uuid]
    if cur+n > maxSendRawTransactionPerInstance {
        ...
        writeRPCError(w, firstID(requestIDs), -32600, fmt.Sprintf("eth_sendRawTransaction limit exceeded (max %d per instance)", maxSendRawTransactionPerInstance))
        return
    }
    sendRawTxCountByUUID[uuid] = cur + n
    sendRawTxMu.Unlock()
}
```

**Expected:** gives us a ready-to-use player key.

### enumeration: 2. Enumerate the `Conero` surface area inside the binary

Before diving into long disassemblies, it helps to map the feature set. A quick strings pass exposes both the custom package name and the domain strings used in hashing: That immediately reveals the interesting pieces: With the package name in hand, symbol enumeration becomes easy: The functions that matter for solving are:

```bash
strings -a src/geth | rg 'conero/|canonicalKeyImage|verifyRingSignature|nativeInputRing|nativeWithdrawSpec|note-commitment|hash-to-point|ring-withdraw-context|ring-transfer-challenge'
```

**Expected:** *conero.OutputNoteSpec
*conero.nativeInputRing
github.com/ethereum/go-ethereum/core/conero.canonicalKeyImage
github.com/ethereum/go-ethereum/core/conero.verifyRingSignature
/src/go-ethereum/core/conero/native.go
/src/go-ethereum/core/conero/conero.go
conero/note-commitment
conero/hash-to-point/base-1
conero/hash-to-point/base-2
conero:ring-withdraw-context
conero/hash-to-point/scalar-1
conero/hash-to-point/scalar-2
conero:ring-transfer-challenge
...
github.com/ethereum/go-ethereum/core/conero.ApplyNative
github.com/ethereum/go-ethereum/core/conero.applyNativeDeposit
github.com/ethereum/go-ethereum/core/conero.applyNativePrivateTransfer
github.com/ethereum/go-ethereum/core/conero.applyNativeWithdraw
github.com/ethereum/go-ethereum/core/conero.parsePrivateTransferData
github.com/ethereum/go-ethereum/core/conero.parseWithdrawData
github.com/ethereum/go-ethereum/core/conero.parseRings
github.com/ethereum/go-ethereum/core/conero.validateInputRing
github.com/ethereum/go-ethereum/core/conero.verifyRingSignature
github.com/ethereum/go-ethereum/core/conero.ringChallenge
github.com/ethereum/go-ethereum/core/conero.transferContextHash
github.com/ethereum/go-ethereum/core/conero.withdrawContex

### enumeration: 2. Enumerate the `Conero` surface area inside the binary (command 2)

Before diving into long disassemblies, it helps to map the feature set. A quick strings pass exposes both the custom package name and the domain strings used in hashing: That immediately reveals the interesting pieces: With the package name in hand, symbol enumeration becomes easy: The functions that matter for solving are:

```bash
nm -an src/geth | rg 'conero'
```

**Expected:** *conero.OutputNoteSpec
*conero.nativeInputRing
github.com/ethereum/go-ethereum/core/conero.canonicalKeyImage
github.com/ethereum/go-ethereum/core/conero.verifyRingSignature
/src/go-ethereum/core/conero/native.go
/src/go-ethereum/core/conero/conero.go
conero/note-commitment
conero/hash-to-point/base-1
conero/hash-to-point/base-2
conero:ring-withdraw-context
conero/hash-to-point/scalar-1
conero/hash-to-point/scalar-2
conero:ring-transfer-challenge
...
github.com/ethereum/go-ethereum/core/conero.ApplyNative
github.com/ethereum/go-ethereum/core/conero.applyNativeDeposit
github.com/ethereum/go-ethereum/core/conero.applyNativePrivateTransfer
github.com/ethereum/go-ethereum/core/conero.applyNativeWithdraw
github.com/ethereum/go-ethereum/core/conero.parsePrivateTransferData
github.com/ethereum/go-ethereum/core/conero.parseWithdrawData
github.com/ethereum/go-ethereum/core/conero.parseRings
github.com/ethereum/go-ethereum/core/conero.validateInputRing
github.com/ethereum/go-ethereum/core/conero.verifyRingSignature
github.com/ethereum/go-ethereum/core/conero.ringChallenge
github.com/ethereum/go-ethereum/core/conero.transferContextHash
github.com/ethereum/go-ethereum/core/conero.withdrawContex

### exploitation: 3. Recover the native operation codes

The function ApplyNative is the dispatch point for the custom note system. Disassembling it is the fastest way to learn what operations exist: The key comparisons are: And each branch targets a named function: 0x01 -> applyNativeDeposit 0x03 -> applyNativePrivateTransfer 0x04 -> applyNativeWithdraw We will use opcode 0x01 to create our own note inside the pool, and opcode 0x04 to spend that note repeatedly into 0x1337.

```bash
objdump -d --demangle --disassemble='github.com/ethereum/go-ethereum/core/conero.ApplyNative' src/geth | sed -n '1,120p'
```

**Expected:** cmp $0x1,%dl
...
cmp $0x3,%dl
...
cmp $0x4,%dl

### exploitation: 4. Recover the in-memory ring and withdraw structures

Because the binary still has debug info, GDB can print the Go types directly: Output: This already answers a major question: each spend is a ring signature over note public keys, and the proof consists of: an amount a ring of member public keys a key image an initial challenge value one response scalar per ring member That structure matches the class of linkable spontaneous anonymous group signatures used by note systems such as Monero. In other words, the key image is the deduplication handle f

```bash
gdb -batch -ex 'file src/geth' \
  -ex "ptype 'github.com/ethereum/go-ethereum/core/conero.nativeInputRing'" \
  -ex "ptype 'github.com/ethereum/go-ethereum/core/conero.nativeWithdrawSpec'" \
  -ex "ptype 'github.com/ethereum/go-ethereum/core/conero.OutputNoteSpec'"
```

**Expected:** type = struct github.com/ethereum/go-ethereum/core/conero.nativeInputRing {
    uint64 Amount;
    [][32]uint8 Members;
    [32]uint8 KeyImage;
    [32]uint8 Challenge0;
    [][32]uint8 Responses;
}
type = struct github.com/ethereum/go-ethereum/core/conero.nativeWithdrawSpec {
    github.com/ethereum/go-ethereum/common.Address Recipient;
    uint64 WithdrawAmount;
    github.com/ethereum/go-ethereum/core/conero.OutputNoteSpec *Change;
}
type = struct github.com/ethereum/go-ethereum/core/conero.OutputNoteSpec {
    [32]uint8 TxPublicKey;
    [32]uint8 PublicKey;
    [32]uint8 RecipientViewKey;
    [32]uint8 RecipientSpendKey;
    uint64 Amount;
}

### analysis: 5.1 Ring encoding from `parseRings`

Disassemble the ring parser: Two checks appear immediately: the first byte is a ring count, and it must be between 1 and 16 each ring begins with a ring size, also between 1 and 16 More importantly, the parser computes the size of each ring record as: That is a strong structural clue. Expanding the arithmetic gives: 0x01 byte ring size 0x08 bytes amount 0x20 * ringSize bytes member public keys 0x20 bytes key image 0x20 bytes challenge0 0x20 * ringSize bytes responses So the ring portion of a wit

```bash
objdump -d --demangle --disassemble='github.com/ethereum/go-ethereum/core/conero.parseRings' src/geth | sed -n '1,360p'
```

**Expected:** 0x49 + 0x40 * ringSize
...
ringCount: u8
repeat ringCount times:
  ringSize: u8
  amount: u64 little-endian
  members: [32] * ringSize
  keyImage: [32]
  challenge0: [32]
  responses: [32] * ringSize

### analysis: 5.2 Withdraw-specific fields from `parseWithdrawData`

After the rings are parsed, parseWithdrawData handles the recipient and optional change output: The crucial observation is that once parseRings returns, the code checks for one of two exact remaining lengths: 0x1d = 29 bytes for a withdraw with no change 0x65 = 101 bytes for a withdraw with change Those lengths decode cleanly as: 20 bytes recipient address 8 bytes withdraw amount 1 byte hasChange if hasChange == 1, then an extra 32 + 32 + 8 bytes That gives the full withdraw suffix: One detail h

```bash
objdump -d --demangle --disassemble='github.com/ethereum/go-ethereum/core/conero.parseWithdrawData' src/geth | sed -n '1,320p'
```

**Expected:** recipient: 20 bytes
withdrawAmount: u64 little-endian
hasChange: u8
if hasChange == 1:
  changeTxPublicKey: [32]
  changePublicKey: [32]
  changeAmount: u64 little-endian
...
0x04
ringCount
rings...
recipient20
withdrawAmountLE8
hasChange
optionalChangeFields

### analysis: 6.1 Note commitment

Disassemble noteCommitment: The disassembly shows a simple sequence: 1. reset a SHA-256 state 2. write the domain string conero/note-commitment 3. write the 32-byte note public key 4. write the 8-byte little-endian amount So the note commitment is:

```bash
objdump -d --demangle --disassemble='github.com/ethereum/go-ethereum/core/conero.noteCommitment' src/geth | sed -n '1,120p'
```

**Expected:** SHA256("conero/note-commitment" || publicKey || amountLE8)

### analysis: 6.2 Hash-to-point

Disassemble hashToPoint: The function uses two separate scalar derivations: conero/hash-to-point/scalar-1 conero/hash-to-point/scalar-2 and two separately derived bases: conero/hash-to-point/base-1 conero/hash-to-point/base-2 It then computes: That is the point used to derive key images from note public keys. Because the key image is built from H_p(P) rather than the normal Ed25519 basepoint, reproducing this helper correctly is mandatory. Without it, our signatures would look structurally corre

```bash
objdump -d --demangle --disassemble='github.com/ethereum/go-ethereum/core/conero.hashToPoint' src/geth | sed -n '1,260p'
```

**Expected:** H_p(P) = B1 * s1 + B2 * s2

### analysis: 7.1 What the code intended to do

Disassemble canonicalKeyImage: The behavior is very clear from the calls and the error branches: it compares against the Ed25519 identity point and rejects it it multiplies the point by the cofactor it checks whether the result behaves like a prime-order point it returns ErrIdentityKeyImage or ErrKeyImageNotPrimeOrder when the checks fail So the author knew that key images needed subgroup validation. That function exists specifically to prevent malformed key images and torsion abuse.

```bash
objdump -d --demangle --disassemble='github.com/ethereum/go-ethereum/core/conero.canonicalKeyImage' src/geth | sed -n '1,240p'
```

**Expected:** returns ErrIdentityKeyImage or ErrKeyImageNotPrimeOrder when the checks fail So the author knew that key images needed subgroup validation.

**Fallback:** when the checks fail So the author knew that key images needed subgroup validation.

## Source

- Repository: `CloudTronUSA/codegate2026-writeups`
- Path: `blockchain/conero.md`
- Commit: `03a808133c21b217d4b56d02616ff70ae5d966ab`
- URL: https://github.com/CloudTronUSA/codegate2026-writeups/blob/03a808133c21b217d4b56d02616ff70ae5d966ab/blockchain/conero.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
