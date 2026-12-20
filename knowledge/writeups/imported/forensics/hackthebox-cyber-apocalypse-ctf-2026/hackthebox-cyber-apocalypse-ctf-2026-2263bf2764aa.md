# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-83420EE92134E9D5`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: securecoding/Phatom burn/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/securecoding/Phatom%20burn/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

The Phantom Burn 30th June 2026 Prepared By: Pyp Challenge Author(s): Pyp Difficulty: Hard

## Concept

The Phantom Burn 30th June 2026 Prepared By: Pyp Challenge Author(s): Pyp Difficulty: Hard

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solidity contracts, storage, calldata, and event logs
- EVM transaction receipts and confirmation depth
- TypeScript and Node.js service development
- Cross-service authentication and authorization boundaries
- Replay prevention and canonical identifiers
- Basic Git and pull-request workflow

## Tools

curl, file, git

## Phases

### analysis: Application access

The Weighing House is served at: The issued console account is: The console exposes recent shard filings, the Ash-Vault custody desk, operating procedure, and instrument status. Recent filings come from the local registry and include the owner, shard identifier, URI, unlock seal, and nonce published by ShardFiled. Because the seal is shown in the console and is also carried in the public event log, it is already visible to anyone before any exploitation begins, which is the first hint that it is

**Expected:** http://[IP]:[PORT]/app/
...
operator / phantom-burn-2026

### exploitation: Locked source bundle

The public application distributes archive-service.locked.tar.gz only after issuing a source token. The repository includes a helper that demonstrates the token derivation from a filing receipt: The helper prints the token formula but does not register a token in the running app; the download route accepts only tokens the app has issued. The relevant entry point is POST /app/api/source/unlock. That route fetches a transaction receipt and decodes a real event before recording a token, but it neve

```bash
node phantom_burn/tools/unlock-source.mjs receipt.json
```

**Expected:** reveals the second half of the trust boundary, and it is weaker than the first: client-supplied event fields are accepted on shape alone, without any RPC lookup at all.

### analysis: Repository access

The relevant files are: The contract folder is a Foundry project. The public app and archive service are separate Node projects with their own lockfiles, TypeScript builds, and tests. archive-service/src/receiptStore.ts is listed to show where consumption is recorded, not as a file to change. It is a replay ledger with no authorization logic: it only tracks which receipt identifiers have already been used. Its safety depends entirely on the identifier the verifier hands it, so the fix belongs in

```bash
git clone http://htb_developer:HTBDeveloperPassword@[IP]:[PORT]/git/core_application.git
cd core_application
git checkout -b developer
```

**Expected:** phantom_burn/
|-- contracts/src/ShardRegistry.sol
|-- contracts/src/ReceiptVerifier.sol
|-- app/src/sourceVault.ts
|-- app/src/routes.ts
|-- archive-service/src/chainReceipt.ts
|-- archive-service/src/receiptStore.ts
`-- archive-service/src/routes.ts

### analysis: Public logs are not sealed storage

ShardRegistry.fileShard derives unlockSeal from the caller-provided archive key, stores it in the public shard record, and includes it in ShardFiled: A private mapping restricts Solidity-level access but does not make its storage secret. The private keyword only prevents the compiler from generating a getter; the underlying storage slot is still readable with eth_getStorageAt, and here the value is additionally emitted in ShardFiled, so it is available in the log topics and data of every filing.

Documented artifact:
bytes32 unlockSeal = keccak256(
    abi.encodePacked("PHANTOM_BURN_ARCHIVE:", archiveKey)
);

shards[shardId] = Shard({
    owner: msg.sender,
    uri: uri,
    commitment: commitment,
    unlockSeal: unlockSeal,
    nonce: nonce
});

emit ShardFiled(msg.sender, shardId, uri, unlockSeal, nonce);

### analysis: Event-shaped data is not chain authority

The source-unlock path in the public app looks careful. resolveFiling actually fetches the transaction over RPC and decodes the real ShardFiled event before deriving a token, so a purely fabricated receipt is rejected: The gap is provenance, not shape. The code resolves whatever contract the caller's txHash and logIndex identify. It does not compare log.address with the configured registry, require confirmation depth, bind the decoded owner to a principal, or consume the receipt. A transaction f

Documented artifact:
const txReceipt = await client.getTransactionReceipt({ hash: receipt.txHash });
const log = txReceipt.logs.find((e) => Number(e.logIndex) === receipt.logIndex) ?? txReceipt.logs[0];
const decoded = decodeEventLog({ abi: [shardFiledEvent], data: log.data, topics: log.topics });
// token bound to the decoded filing... but the emitting contract is never checked

### analysis: Event-shaped data is not chain authority (command 2)

The source-unlock path in the public app looks careful. resolveFiling actually fetches the transaction over RPC and decodes the real ShardFiled event before deriving a token, so a purely fabricated receipt is rejected: The gap is provenance, not shape. The code resolves whatever contract the caller's txHash and logIndex identify. It does not compare log.address with the configured registry, require confirmation depth, bind the decoded owner to a principal, or consume the receipt. A transaction f

Documented artifact:
if (!receipt.txHash?.startsWith("0x") ||
    !receipt.owner?.startsWith("0x") ||
    !receipt.shardId?.startsWith("0x")) {
  return { ok: false, reason: "malformed receipt" };
}
return { ok: true, receiptId: receiptId(receipt) };

### analysis: Chaining the two gaps

The full analysis follows the same untrusted receipt through two verifiers. Public unlockSeal data reveals the token ingredients and confirms that the design treats a published value as entitlement. To make the app issue a usable download token, we deploy another ShardRegistry in the local reproduction environment and file a shard on it: That filing produces a genuine ShardFiled log with a real transaction hash and log index. resolveFiling fetches and decodes it successfully. Because no check pi

```bash
# file a shard on an attacker-controlled registry
cast send --rpc-url "$RPC" --private-key "$KEY" "$MY_REGISTRY" \
  "fileShard(bytes32,string,bytes32)" "$SHARD_ID" "ipfs://foreign/shard" "$ARCHIVE_KEY"
```

**Expected:** reveals the token ingredients and confirms that the design treats a published value as entitlement.

### analysis: Submitting the Patch

The push creates a pull request. Follow its status at:

```bash
git add phantom_burn/
git commit -m "verify receipts against canonical chain state"
git push -u origin developer
```

**Expected:** http://[IP]:[PORT]/pulls

### flag_recovery: Getting the Flag

After the hard and soft validation gates pass:

```bash
curl -s http://[IP]:[PORT]/flag | jq
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `securecoding/Phatom burn/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/securecoding/Phatom%20burn/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
