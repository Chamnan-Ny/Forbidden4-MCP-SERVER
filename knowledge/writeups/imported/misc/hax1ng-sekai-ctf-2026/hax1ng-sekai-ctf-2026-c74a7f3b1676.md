# Outer Stellar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F87FAC1B957669B`
> Repository: hax1ng/Sekai-CTF-2026
> Original path: blockchain/outer-stellar/README.md
> Source: https://github.com/hax1ng/Sekai-CTF-2026/blob/d9eb9564e1d098e3a45fd91d3ca91440300b73c6/blockchain/outer-stellar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** s on each chain, signs an Ed25519 attestation, and submits the matching complete_* call on the destination chain. An automated "honest player" bot continuously bridges its funds back and forth; every completed bridge charges a 12.5% fee.
**Difficulty:** 

## Description

A two-chain token bridge. There is a Stellar / Soroban contract, a Sui / Move contract, and a Python relayer sitting between them. The relayer watches deposit events on each chain, signs an Ed25519 attestation, and submits the matching complete_* call on the destination chain. An automated "honest player" bot continuously bridges its funds back and forth; every completed bridge charges a 12.5% fee. The only documented flavor text is: "honest player is bridging their funds ..." The win condition is served by the instancer (server.py): The player can only *claim* 100 SEKAI on Stellar and 100 SEKAI on Sui, and the Stellar side enforces a per-recipient receive cap of 100. So bridging everything honestly nets at most ~200 — short of 250. The extra value has to come from stealing the honest player's bridge fees and from abusing bridge accounting bugs to bypass the receive cap. The official cha

## Concept

Reproduce the documented solution for Outer Stellar and recover the flag.

## Objective

Reproduce the documented solution for Outer Stellar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 6/6 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Bug 1 — `fee_recipient` is not part of the signed message
- Bug 4 — Stellar buffer replay bypasses the 100 receive cap (the key accounting bug)

## Tools

python, docker

## Phases

### analysis: Initial Analysis

Both bridge contracts expose the same surface: claim — one-time 100 SEKAI airdrop to an allow-listed user. deposit_to_sui / deposit_to_stellar — lock tokens on the source chain, emit a DepositEvent. complete_from_sui / complete_from_stellar — release tokens on the destination chain against a relayer Ed25519 attestation, taking amount / 8 (12.5%) as a fee. The instancer also exposes read-only relayer state over HTTP: The relayer deliberately delays before submitting completions: During those wind

```bash
/stellar//pending_transactions
/stellar//attestations
/sui//attestations
```

**Fallback:** If the Sui RPC is down during the relayer's 20-second SUI_COMPLETION_DELAY, the relayer gives up and records the attestation as failed — which is then exposed on /sui//attestations.

### analysis: Initial Analysis (command 2)

Both bridge contracts expose the same surface: claim — one-time 100 SEKAI airdrop to an allow-listed user. deposit_to_sui / deposit_to_stellar — lock tokens on the source chain, emit a DepositEvent. complete_from_sui / complete_from_stellar — release tokens on the destination chain against a relayer Ed25519 attestation, taking amount / 8 (12.5%) as a fee. The instancer also exposes read-only relayer state over HTTP: The relayer deliberately delays before submitting completions: During those wind

```python
STELLAR_MEMPOOL_DELAY   = 15.0   # publishes a "pending" Stellar tx, waits, then submits
SUI_COMPLETION_DELAY    = 20.0   # waits before submitting the Sui completion
```

**Fallback:** If the Sui RPC is down during the relayer's 20-second SUI_COMPLETION_DELAY, the relayer gives up and records the attestation as failed — which is then exposed on /sui//attestations.

### analysis: Bug 1 — `fee_recipient` is not part of the signed message

Both completion functions accept a fee_recipient argument, but the attestation only covers recipient || amount || message_id. Sui (bridge.move): Stellar (stellar_bridge.rs) has the identical shape: msg = recipient || amount.to_le_bytes() || message_id, but fee_recipient is caller-controlled and unsigned. So anyone who possesses a valid attestation can submit it and redirect the fee to themselves. The signature stays valid; the fee recipient was simply never bound.

Documented artifact:
public entry fun complete_from_stellar(
    bridge: &mut Bridge,
    recipient: address,
    amount: u64,
    message_id: vector,
    attestation: vector,
    fee_recipient: address,        //  0) {
        let fee_coin = coin::from_balance(bridge.pool.split(fee), ctx);
        transfer::public_transfer(fee_coin, fee_recipient);   // fee goes wherever the caller says
    };
}

### exploitation: Bug 4 — Stellar buffer replay bypasses the 100 receive cap (the key accounting bug)

complete_from_sui limits how much a recipient can ever receive: If the recipient has no SEKAI trustline yet, the contract buffers the release and returns early — *without marking the message as processed*: buffer_release increases ReleaseBuffer(recipient) by amount each time. Since the message is never marked processed while un-trustlined, the same valid attestation can be replayed repeatedly, inflating the buffer without bound. When the real transfer finally succeeds (after the trustline exists

```rust
const STELLAR_RECEIVE_CAP: i128 = 100;
...
if received + amount > STELLAR_RECEIVE_CAP + buffered {
    return Err(BridgeError::ReceiveCapExceeded);
}
```

**Expected:** returns early — *without marking the message as processed*: buffer_release increases ReleaseBuffer(recipient) by amount each time.

### exploitation: Bug 4 — Stellar buffer replay bypasses the 100 receive cap (the key accounting bug) (command 2)

complete_from_sui limits how much a recipient can ever receive: If the recipient has no SEKAI trustline yet, the contract buffers the release and returns early — *without marking the message as processed*: buffer_release increases ReleaseBuffer(recipient) by amount each time. Since the message is never marked processed while un-trustlined, the same valid attestation can be replayed repeatedly, inflating the buffer without bound. When the real transfer finally succeeds (after the trustline exists

```rust
if !matches!(
    token:, &token_id).try_authorized(&recipient),
    Ok(Ok(true))
) {
    buffer_release(&env, &recipient, &message_id, amount, buffered);
    return Ok(());     // <-- returns before setting Processed(message_id)
}
```

**Expected:** returns early — *without marking the message as processed*: buffer_release increases ReleaseBuffer(recipient) by amount each time.

### exploitation: Bug 4 — Stellar buffer replay bypasses the 100 receive cap (the key accounting bug) (command 3)

complete_from_sui limits how much a recipient can ever receive: If the recipient has no SEKAI trustline yet, the contract buffers the release and returns early — *without marking the message as processed*: buffer_release increases ReleaseBuffer(recipient) by amount each time. Since the message is never marked processed while un-trustlined, the same valid attestation can be replayed repeatedly, inflating the buffer without bound. When the real transfer finally succeeds (after the trustline exists

```rust
if message_buffer > 0 {
    let consumed = min_i128(message_buffer, amount);
    env.storage().persistent().set(&buffer_key, &(buffered - consumed));
    ...
}
```

**Expected:** returns early — *without marking the message as processed*: buffer_release increases ReleaseBuffer(recipient) by amount each time.

### exploitation: Exploitation

The full exploit is in solve.py. It drives the stellar CLI for Soroban calls, raw Sui JSON-RPC (unsafe_moveCall / unsafe_splitCoin / unsafe_mergeCoins) for building transactions, and sui keytool sign for offline Sui signing. Run it inside the challenge Docker image so the stellar and sui CLI versions match. 1. Bootstrap. Fetch /info for the player's Stellar/Sui secrets, the Stellar contract id, and the Sui package/bridge object ids; import both keys into throwaway CLI config dirs (wait_instance,

```python
self.sui_move("claim", [self.bridge["sui_bridge_object_id"]])
```

### exploitation: Exploitation (command 2)

The full exploit is in solve.py. It drives the stellar CLI for Soroban calls, raw Sui JSON-RPC (unsafe_moveCall / unsafe_splitCoin / unsafe_mergeCoins) for building transactions, and sui keytool sign for offline Sui signing. Run it inside the challenge Docker image so the stellar and sui CLI versions match. 1. Bootstrap. Fetch /info for the player's Stellar/Sui secrets, the Stellar contract id, and the Sui package/bridge object ids; import both keys into throwaway CLI config dirs (wait_instance,

```python
self.deposit_all_sui_to_stellar()             # 100 Sui SEKAI -> Stellar
pending = self.wait_for_player_pending()       # read the relayer's pending completion
for i in range(3):
    self.complete_on_stellar(pending)          # replay: buffer 100 -> 400, no trustline yet
self.create_stellar_trustline()
self.complete_on_stellar(pending)              # real payout: player +100, buffer drops
self.claim_stellar()                           # normal 100 airdrop; now at ~200 Stellar
```

### exploitation: Exploitation (command 3)

The full exploit is in solve.py. It drives the stellar CLI for Soroban calls, raw Sui JSON-RPC (unsafe_moveCall / unsafe_splitCoin / unsafe_mergeCoins) for building transactions, and sui keytool sign for offline Sui signing. Run it inside the challenge Docker image so the stellar and sui CLI versions match. 1. Bootstrap. Fetch /info for the player's Stellar/Sui secrets, the Stellar contract id, and the Sui package/bridge object ids; import both keys into throwaway CLI config dirs (wait_instance,

```python
fee = amount // 8
self.stolen_stellar += fee
log(f"stole Stellar-side bridge fee {fee} from pending amount={amount}")
```

### flag_recovery: Flag

Run (inside the challenge container):

```bash
docker compose up -d --build
docker cp solve.py :/tmp/solve.py
docker exec  python3 /tmp/solve.py --base  --reset
```

**Expected:** [+] value now total=253 stellar=253 sui=0 stolen_stellar=25 stolen_sui=33
[+] solved with Stellar balance 253

## Lessons Learned

- Sign every security-critical field. fee_recipient was user-controlled but excluded from the attestation, so a valid signature was replayable to redirect fees. Signed-message construction must cover *all* value-routing parameters.
- Public relayer/mempool state is exploitable. Pending and failed attestations were readable before or after use, turning the relayer into an oracle for reusable, already-signed completions.
- Early returns must still mark messages processed. The Stellar buffer branch returned Ok(()) without setting Processed(message_id), enabling unbounded replay that inflated the receive cap.
- Operational behavior becomes an exploit primitive. Deterministic Sui checkpoint/restart made relayer failures schedulable, converting invisible honest transfers into publicly replayable failed attestations.

## Source

- Repository: `hax1ng/Sekai-CTF-2026`
- Path: `blockchain/outer-stellar/README.md`
- Commit: `d9eb9564e1d098e3a45fd91d3ca91440300b73c6`
- URL: https://github.com/hax1ng/Sekai-CTF-2026/blob/d9eb9564e1d098e3a45fd91d3ca91440300b73c6/blockchain/outer-stellar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
