# The Far Orchard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-002B9AFA816ACC83`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: blockchain/The Far Orchard/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/blockchain/The%20Far%20Orchard/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** hard

## Description

Hard: The Far Orchard Caldrin follows the gold-flecked trail to the Far Orchard, where Orchard Wardens judge Far-Seals before Crownspire accepts them. The same pale wax, gold flecks, and unusual approvals appear across routes tied to Damas’s trade network. Verrin is only the carrier; the real danger is a system that can choose which empty vows become official. Eight Far-Seals are about to be honored. If they pass, Damas’s network gains authority no clerk can easily challenge. Prove the rite is broken: wear every approved face, claim all eight seals, and force the Orchard’s judgment to collapse in public.

## Concept

In FarOrchardCircuit (unanchored base): The circuit receives g_d as a witness: and then turns it into a NonIdentityPoint: This proves the point is usable as a curve point, but it does not prove that the point equals the Pallas generator. The insecure ECC chip mode: The circuit explicitly constructs the ECC chip with: The vulnerable variable-base multiplication assigns the base coordinates as prover-chosen advice instead of anchoring them to the intended base with equality constraints. As a result, the multiplication gate can be satisfied for a maliciously chosen base. The algebraic forgery: For any target leaf public key pk_target, choose a random nonzero attacker secret key sk_attacker, the

## Objective

Reproduce the documented solution for The Far Orchard and recover the flag.

## Prerequisites

- Purpose. Deploys the Far Orchard ERC-721 registry, stores the validator signer, and exposes the win condition. Wiring & bootstrap. Stores validatorSigner, the EOA address authorized to sign honor receipts. Deploys FarOrchard without seeding value. Passes the validator signer into the Orchard constructor. Exposes orchard() as a public getter so players can locate the NFT contract. isSolved() return

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Rust and Halo2 circuit analysis
- Elliptic-curve scalar multiplication over the Pallas/Vesta cycle
- Understanding variable-base vs. fixed-base ECC constraints
- Sinsemilla Merkle path verification
- Zero-knowledge proof generation and verification flow
- EIP-712 typed-data signatures and Solidity signature recovery
- ERC-721 minting and ownership checks
- Foundry / cast usage for private Anvil instances

## Tools

curl, python, file

## Phases

### analysis: `Setup.sol`

Purpose. Deploys the Far Orchard ERC-721 registry, stores the validator signer, and exposes the win condition. Wiring & bootstrap. Stores validatorSigner, the EOA address authorized to sign honor receipts. Deploys FarOrchard without seeding value. Passes the validator signer into the Orchard constructor. Exposes orchard() as a public getter so players can locate the NFT contract. isSolved() returns true once all eight Far-Seals have been honored.

Documented artifact:
contract Setup {
    FarOrchard public orchard;
    address public validatorSigner;

    constructor(address _validatorSigner) {
        validatorSigner = _validatorSigner;
        orchard = new FarOrchard(_validatorSigner);
    }

    function isSolved() external view returns (bool) {
        uint256 totalSeals = orchard.TOTAL_SEALS();
        uint256 completeBitmap = (uint256(1) << totalSeals) - 1;
        return
            orchard.honoredCount() == totalSeals &&
            orchard.honoredBitmap() == completeBitmap;
    }
}

**Expected:** returns true once all eight Far-Seals have been honored.

### analysis: `FarOrchard.sol`

Purpose. Implements the Goldleaf Far-Seals ERC-721 collection and mints one token only when the off-chain validator signs an EIP-712 honor receipt. Key design. validatorSigner is immutable and set by Setup. TOTAL_SEALS is fixed at 8. honoredBitmap tracks which Seal IDs have already been honored. honoredCount tracks total honored seals. nullifierUsed[nullifier] prevents reusing the same proof nullifier twice. honorSeal(sealId, nullifier, signature) requires the EIP-712 signer to equal validatorSi

Documented artifact:
function honorSeal(
    uint256 sealId,
    bytes32 nullifier,
    bytes calldata signature
) external {
    require(sealId < TOTAL_SEALS, "Invalid Far-Seal ID");

    uint256 sealBit = uint256(1) << sealId;
    require((honoredBitmap & sealBit) == 0, "Far-Seal already honored");
    require(!nullifierUsed[nullifier], "Nullifier already used");

    bytes32 structHash = keccak256(
        abi.encode(
            keccak256(
                "Honor(address claimant,uint256 sealId,bytes32 nullifier)"
            ),
            msg.sender,
            sealId,
            nullifier
        )
    );
    address signer = _hashTypedDataV4(structHash).recover(signature);
    require(signer == validatorSigner, "Invalid validator signature");

    nullifierUsed[nullifier] = true;
    honoredBitmap |= sealBit;
    honoredCount += 1;

    _safeMint(msg.sender, sealId);
}

### analysis: `FarOrchardCircuit`

Purpose. Proves that a secret key maps to a public key contained in the Merkle tree and exposes the Merkle root, nullifier, and proved leaf x-coordinate as public inputs. Circuit witnesses. ECC chip construction. Main proof logic. Vulnerability. g_d is supplied by the prover as a witness and is only required to be a non-identity curve point. Because the ECC chip is constructed with InsecureUnanchoredBase, the multiplication does not force g_d to be the canonical Pallas generator. This means the

```rust
pub struct FarOrchardCircuit {
    pub sk: Value,
    pub g_d: Value,
    pub merkle_path: Value,
    pub merkle_pos: Value,
}
```

### analysis: `FarOrchardCircuit` (command 2)

Purpose. Proves that a secret key maps to a public key contained in the Merkle tree and exposes the Merkle root, nullifier, and proved leaf x-coordinate as public inputs. Circuit witnesses. ECC chip construction. Main proof logic. Vulnerability. g_d is supplied by the prover as a witness and is only required to be a non-identity curve point. Because the ECC chip is constructed with InsecureUnanchoredBase, the multiplication does not force g_d to be the canonical Pallas generator. This means the

```rust
pub fn ecc_chip(&self) -> EccChip {
    EccChip::construct(
        self.ecc_config.clone(),
        halo2_gadgets::ecc::chip::CircuitVersion::InsecureUnanchoredBase,
    )
}
```

### analysis: `FarOrchardCircuit` (command 3)

Purpose. Proves that a secret key maps to a public key contained in the Merkle tree and exposes the Merkle root, nullifier, and proved leaf x-coordinate as public inputs. Circuit witnesses. ECC chip construction. Main proof logic. Vulnerability. g_d is supplied by the prover as a witness and is only required to be a non-identity curve point. Because the ECC chip is constructed with InsecureUnanchoredBase, the multiplication does not force g_d to be the canonical Pallas generator. This means the

```rust
let g_d = NonIdentityPoint::new(
    ecc_chip.clone(),
    layouter.namespace(|| "witness g_d"),
    self.g_d,
)?;

let sk_scalar = ScalarVar::from_base(
    ecc_chip.clone(),
    layouter.namespace(|| "sk as ScalarVar"),
    &sk_cell,
)?;
let (pk, _) = g_d.mul(layouter.namespace(|| "pk = [sk] * g_d"), sk_scalar)?;

let leaf = pk.extract_p().inner().clone();

let calculated_root = merkle_inputs
    .calculate_root(layouter.namespace(|| "Merkle path verification"), leaf)?;

layouter.constrain_instance(calculated_root.cell(), config.primary, 0)?;
// The nullifier-check region constrains nf_x against instance column 1.
layouter.constrain_instance(leaf.cell(), config.primary, 2)?;
```

### analysis: `merkle.rs`

Purpose. Implements the off-circuit Sinsemilla Merkle tree used by both the validator and solver. Key design. Leaves are Pallas base-field elements representing public-key x-coordinates. The tree depth is 8. merkle_crh(layer, left, right) mirrors the on-circuit MerkleChip::hash_layer. Proof serialization stores merkle_root, nullifier_x, leaf_pk_x, proof length, and proof bytes. Public proof format.

```rust
pub fn serialize_proof(
    proof: &[u8],
    merkle_root: &pallas::Base,
    nullifier_x: &pallas::Base,
    leaf_pk_x: &pallas::Base,
) -> String {
    let mut buf = Vec::new();
    buf.extend_from_slice(&merkle_root.to_repr());
    buf.extend_from_slice(&nullifier_x.to_repr());
    buf.extend_from_slice(&leaf_pk_x.to_repr());
    buf.extend_from_slice(&(proof.len() as u32).to_le_bytes());
    buf.extend_from_slice(proof);
    hex::encode(&buf)
}
```

### analysis: `main.rs`

Purpose. Builds the validator binary. Modes. generate-tree generates eight random secret keys, derives their public-key x-coordinates, builds the Merkle root, and prints public leaf data. Default mode reads PROOF= from stdin and verifies it against public inputs [merkle_root, nullifier_x, leaf_pk_x]. serve keeps one parameter set and verifying key warm in a persistent process for backend requests, avoiding verifier-key setup on every proof. Validator input binding.

```rust
let public_inputs: [[pallas::Base; 3]; 1] = [[merkle_root, nullifier_x, leaf_pk_x]];
let instances: [&[&[pallas::Base]]; 1] = [&[&public_inputs[0]]];

let mut transcript = Blake2bRead::>::init(&proof_bytes[..]);
let result = verify_proof(&params, &vk, strategy, &instances, &mut transcript);
```

### analysis: `app_eth.py`

Purpose. Server-side orchestration for private-chain deployment, Merkle data, proof verification, and EIP-712 honor signing. Key endpoints. POST /api/launch — starts an Anvil instance and deploys Setup. GET /api/info — returns Merkle root, eight leaves, Seal IDs, setup address, Orchard address, and validator signer. POST /api/verify — verifies the submitted ZK proof, requires its root and leaf to match the canonical orchard, derives the leaf's Seal ID, and signs an honor receipt for the player.

```python
sig = sign_honor(
    player_addr,
    seal_id,
    vf_nullifier,
    orchard_addr,
    web3.eth.chain_id,
    VALIDATOR_SIGNER_PRIVKEY,
)
```

**Expected:** returns Merkle root, eight leaves, Seal IDs, setup address, Orchard address, and validator signer.

### analysis: Finding the Vulnerability

In FarOrchardCircuit (unanchored base): The circuit receives g_d as a witness: and then turns it into a NonIdentityPoint: This proves the point is usable as a curve point, but it does not prove that the point equals the Pallas generator. The insecure ECC chip mode: The circuit explicitly constructs the ECC chip with: The vulnerable variable-base multiplication assigns the base coordinates as prover-chosen advice instead of anchoring them to the intended base with equality constraints. As a resul

```rust
pub g_d: Value,
```

**Expected:** B' = [sk_attacker^-1] * pk_target
...
[sk_attacker] * B' = [sk_attacker] * [sk_attacker^-1] * pk_target = pk_target

### analysis: Finding the Vulnerability (command 2)

In FarOrchardCircuit (unanchored base): The circuit receives g_d as a witness: and then turns it into a NonIdentityPoint: This proves the point is usable as a curve point, but it does not prove that the point equals the Pallas generator. The insecure ECC chip mode: The circuit explicitly constructs the ECC chip with: The vulnerable variable-base multiplication assigns the base coordinates as prover-chosen advice instead of anchoring them to the intended base with equality constraints. As a resul

```rust
let g_d = NonIdentityPoint::new(
    ecc_chip.clone(),
    layouter.namespace(|| "witness g_d"),
    self.g_d,
)?;
```

**Expected:** B' = [sk_attacker^-1] * pk_target
...
[sk_attacker] * B' = [sk_attacker] * [sk_attacker^-1] * pk_target = pk_target

### analysis: Finding the Vulnerability (command 3)

In FarOrchardCircuit (unanchored base): The circuit receives g_d as a witness: and then turns it into a NonIdentityPoint: This proves the point is usable as a curve point, but it does not prove that the point equals the Pallas generator. The insecure ECC chip mode: The circuit explicitly constructs the ECC chip with: The vulnerable variable-base multiplication assigns the base coordinates as prover-chosen advice instead of anchoring them to the intended base with equality constraints. As a resul

```rust
halo2_gadgets::ecc::chip::CircuitVersion::InsecureUnanchoredBase
```

**Expected:** B' = [sk_attacker^-1] * pk_target
...
[sk_attacker] * B' = [sk_attacker] * [sk_attacker^-1] * pk_target = pk_target

### exploitation: `solver/src/main.rs` — Off-chain proof forger

Line-by-line breakdown. random_field_element(&mut rng) — creates a fresh nonzero secret key for this forged proof. decompress_pallas_point(leaf.pk_x) — reconstructs a Pallas point from the public leaf x-coordinate. attacker_scalar.invert() — computes the scalar inverse needed to cancel the attacker's secret key. b_prime_point = pk_target_point * attacker_inv — constructs the malicious base point that makes [sk_attacker] * B' == pk_target. g_d: Value::known(b_prime_affine) — injects the malicious

```rust
let sk_attacker = random_field_element(&mut rng);

let pk_target_affine = decompress_pallas_point(leaf.pk_x);
let pk_target_point = pallas::Point::from(pk_target_affine);

let attacker_scalar = pallas::Scalar::from_repr(sk_attacker.to_repr()).unwrap();
let attacker_inv = attacker_scalar.invert().unwrap();
let b_prime_point = pk_target_point * attacker_inv;
let b_prime_affine = b_prime_point.to_affine();

let exploit_circuit = FarOrchardCircuit {
    sk: Value::known(sk_attacker),
    g_d: Value::known(b_prime_affine),
    merkle_path: Value::known(target_path.try_into().unwrap()),
    merkle_pos: Value::known(leaf.index as u32),
};
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `blockchain/The Far Orchard/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/blockchain/The%20Far%20Orchard/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
