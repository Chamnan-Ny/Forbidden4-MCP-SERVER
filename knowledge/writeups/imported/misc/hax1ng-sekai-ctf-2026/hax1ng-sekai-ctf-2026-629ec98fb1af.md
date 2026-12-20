# Open World

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E824368006DC6EB`
> Repository: hax1ng/Sekai-CTF-2026
> Original path: blockchain/open-world/README.md
> Source: https://github.com/hax1ng/Sekai-CTF-2026/blob/d9eb9564e1d098e3a45fd91d3ca91440300b73c6/blockchain/open-world/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Explore the World A TON blockchain challenge. Each launched instance spins up a private, local TON chain and hands the player: a challenge contract address (Challenge.tolk), an HTTP API v2 endpoint for that chain, a wallet id and a wallet seed (a v3r2 wallet on the masterchain). The player wallet is funded with only 1 TON (PLAYER_INITIAL_BALANCE=1). The solve condition is that the challenge contract's isSolved() getter returns true. Connecting over TLS ncat exposes three actions — new (launch an instance, gated by a SHA-256 proof-of-work), flag (returns the flag if the supplied instance UUID is solved), and kill. The official prompt text was not recorded beyond the tagline above; everything else here is reconstructed from the handed-out source (contracts/) and the instancer (sandbox/server.ts).

## Concept

Reproduce the documented solution for Open World and recover the flag.

## Objective

Reproduce the documented solution for Open World and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Vulnerability / Core Concept
- Exploitation

## Tools

python, file

## Phases

### analysis: Initial Analysis

The target is a jetton (TON fungible token) economy implemented in Tolk. The challenge contract acts as an AMM-of-sorts around a JettonMinter / JettonWallet pair it deploys on setup. Reading contracts/Challenge.tolk, the constants and win condition are: The solve path lives in the TransferNotificationForRecipient handler: when the challenge's own jetton wallet notifies it of an incoming transfer carrying the Solve forward payload, it checks the sender and amount: So we must deliver 100 jettons b

Documented artifact:
const TOKEN_PRICE: coins = ton("2")     // 2 TON per token, both to buy and to sell
const FLAG_PRICE:  coins = 100          // need >= 100 jettons to solve
const BUY_MINT_TON_AMOUNT: coins = ton("0.12")

### analysis: Initial Analysis (command 2)

The target is a jetton (TON fungible token) economy implemented in Tolk. The challenge contract acts as an AMM-of-sorts around a JettonMinter / JettonWallet pair it deploys on setup. Reading contracts/Challenge.tolk, the constants and win condition are: The solve path lives in the TransferNotificationForRecipient handler: when the challenge's own jetton wallet notifies it of an incoming transfer carrying the Solve forward payload, it checks the sender and amount: So we must deliver 100 jettons b

Documented artifact:
Solve => {
    if (msg.transferInitiator != null && storage.player == msg.transferInitiator!) {
        if (msg.jettonAmount >= FLAG_PRICE) {   // >= 100
            storage.isSolved = true;
            storage.save();
        }
    }
}

### analysis: Vulnerability / Core Concept

Two observations combine into the exploit. 1. The "double" bonus is a red herring. The instance ships with remainingPlayerBonus: 2, and each bonus mints FLAG_PRICE / 2 = 50 tokens, so naively two claims should net 100. But the handler decrements the counter before* it decides whether to mint, using a value captured earlier: The logic still gates on hasBonus, and in practice a single instance yields only 50 usable free tokens — enough to get halfway, not to solve. (The counter mechanics are a del

Documented artifact:
PlayerBonus => {
    var storage = lazy ChallengeStorage.load();
    val hasBonus = storage.remainingPlayerBonus != 0;   // read
    storage.remainingPlayerBonus -= 1;                  // then decrement + save
    storage.save();
    if (hasBonus) { ...mint FLAG_PRICE / 2... }
}

**Expected:** returned to it.

### exploitation: Exploitation

The full remote flow is automated by exploits/run-remote.py (PoW solving + session creation + flag retrieval), which drives the on-chain logic in exploits/solve-two-sessions.ts. exploits/run-local.sh is the local-compose equivalent (run with POW_DIFFICULTY=0). Relevant opcodes (from contracts/messages.tolk): Step 1 — launch two instances (target and donor). Connect twice over TLS ncat, choose new, solve the SHA-256 PoW each time, and record the uuid, api v2, challenge contract, wallet id, and se

Documented artifact:
PlayerBonus   = 0x13370002
Buy           = 0x13370003     (body: amount:coins)
Sell          = 0x13370004     (forward payload)
Solve         = 0x13370005     (forward payload)
AskToTransfer = 0x0f8a7ea5     (standard jetton transfer)

**Expected:** returns true, the instancer's flag action releases the flag for the target UUID.

### exploitation: Exploitation (command 2)

The full remote flow is automated by exploits/run-remote.py (PoW solving + session creation + flag retrieval), which drives the on-chain logic in exploits/solve-two-sessions.ts. exploits/run-local.sh is the local-compose equivalent (run with POW_DIFFICULTY=0). Relevant opcodes (from contracts/messages.tolk): Step 1 — launch two instances (target and donor). Connect twice over TLS ncat, choose new, solve the SHA-256 PoW each time, and record the uuid, api v2, challenge contract, wallet id, and se

```bash
python3 exploits/run-remote.py  1337
```

**Expected:** returns true, the instancer's flag action releases the flag for the target UUID.

### exploitation: Exploitation (command 3)

The full remote flow is automated by exploits/run-remote.py (PoW solving + session creation + flag retrieval), which drives the on-chain logic in exploits/solve-two-sessions.ts. exploits/run-local.sh is the local-compose equivalent (run with POW_DIFFICULTY=0). Relevant opcodes (from contracts/messages.tolk): Step 1 — launch two instances (target and donor). Connect twice over TLS ncat, choose new, solve the SHA-256 PoW each time, and record the uuid, api v2, challenge contract, wallet id, and se

Documented artifact:
await ctx.send(ctx.s.challenge, toNano('0.20'),
    beginCell().storeUint(OP_PLAYER_BONUS, 32).endCell(), false);
// each wallet now holds 50 jettons

**Expected:** returns true, the instancer's flag action releases the flag for the target UUID.

### flag_recovery: Flag

Perform the documented Flag step.

Documented artifact:

## Lessons Learned

- Isolation is a security property, not a given. The economics were only
- Read state-mutating logic carefully. The PlayerBonus counter looks like
- Symmetric buy/sell pricing enables round-trips. With buy and sell both at
- TON jetton mechanics. Solving hinges on the AskToTransfer →

## Source

- Repository: `hax1ng/Sekai-CTF-2026`
- Path: `blockchain/open-world/README.md`
- Commit: `d9eb9564e1d098e3a45fd91d3ca91440300b73c6`
- URL: https://github.com/hax1ng/Sekai-CTF-2026/blob/d9eb9564e1d098e3a45fd91d3ca91440300b73c6/blockchain/open-world/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
