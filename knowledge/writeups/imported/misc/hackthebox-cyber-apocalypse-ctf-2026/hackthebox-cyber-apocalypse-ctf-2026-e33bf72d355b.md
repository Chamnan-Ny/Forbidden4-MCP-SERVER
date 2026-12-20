# Second Stamp

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C75BF88EF90FDD67`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: blockchain/Second Stamp/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/blockchain/Second%20Stamp/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** medium

## Description

The pale wax leads Caldrin to a larger Sharehouse in the old quarter, recently renewed with stricter rules and newer claim-marks. Yet one disputed mark has passed every inspection. A strange pattern beneath its fresh groove does not match the current design, while a thin gold fleck links it to travel claims. Verrin’s delivery papers point beyond the city, and Caldrin begins to suspect that some claims are being judged by entirely different rules.

## Concept

The vulnerability is the combination of three independent-looking behaviors: 1. versioned::assert_supported is backward-compatible instead of exact-version or migration-aware. 2. v1::accounting::refresh_aum can still write sharehouse.last_aum using old counter-only valuation. 3. v3::withdraw::new_withdraw_cert trusts LP supply ratios and pays out from all current sharehouse value sources. The exploit is therefore not a single faulty arithmetic line. It is a state-machine break across package versions: old valuation can be paired with new redemption. Step 1: shrink the stale denominator. Use v2::flash::flash_loan_base to remove 20_000_000_000_000_000 base units from the sharehouse buffer. The

## Objective

Reproduce the documented solution for Second Stamp and recover the flag.

## Prerequisites

- Purpose. Creates the challenge object, mints sharehouse seed marks, mints the player's starting marks, and exposes the solve predicate. Why this is the first file to check. The solve predicate tells us what must be drained. It does not check the player's final balance. It checks whether the player has claimed the starting marks and whether every supplied live balance is below its residual limit. I Install: pip install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Sui Move package and upgrade-lineage analysis
- Understanding Sui objects, shared objects, dynamic object fields, and upgraded packages
- Programmable Transaction Block composition with chained return values
- DeFi accounting review: AUM, LP minting, withdrawal shares, and flash-loan repayment
- Move resource-flow auditing, especially non-droppable receipts
- Integer rounding and fixed-decimal valuation analysis
- Sui SDK or CLI automation for local challenge testing

## Tools

python, file

## Phases

### exploitation: `sources/setup.move`

Purpose. Creates the challenge object, mints sharehouse seed marks, mints the player's starting marks, and exposes the solve predicate. Why this is the first file to check. The solve predicate tells us what must be drained. It does not check the player's final balance. It checks whether the player has claimed the starting marks and whether every supplied live balance is below its residual limit. Important implication. The exploit must reduce all tracked locations: sharehouse buffer, protocol fee

Documented artifact:
const OLD_COUNTER_SEED_WAX: u64 = 1_000_000_000_000_000_000;
const OLD_COUNTER_SEED_GOLD: u64 = 2_500_000_000;
const TRAVEL_COUNTER_SEED_WAX: u64 = 14_000_000_000_000_000_000;
const TRAVEL_COUNTER_SEED_GOLD: u64 = 55_000_000_000;
const SHAREHOUSE_BUFFER_WAX: u64 = 20_000_000_000_000_000;
const SHAREHOUSE_BUFFER_GOLD: u64 = 1_000_000;
const PLAYER_START_WAX: u64 = 1_000_000_000_000_000;
const PLAYER_START_GOLD: u64 = 1_000_000;
const RESIDUAL_LIMIT_A: u64 = 25_000_000_000_000_000;
const RESIDUAL_LIMIT_B: u64 = 100_000_000;

### exploitation: `sources/setup.move` (command 2)

Purpose. Creates the challenge object, mints sharehouse seed marks, mints the player's starting marks, and exposes the solve predicate. Why this is the first file to check. The solve predicate tells us what must be drained. It does not check the player's final balance. It checks whether the player has claimed the starting marks and whether every supplied live balance is below its residual limit. Important implication. The exploit must reduce all tracked locations: sharehouse buffer, protocol fee

Documented artifact:
public fun is_solved(
    challenge: &DisputedMark,
    buffer_a: u64,
    buffer_b: u64,
    fee_a: u64,
    fee_b: u64,
    old_counter_a: u64,
    old_counter_b: u64,
    travel_counter_a: u64,
    travel_counter_b: u64,
    ctx: &TxContext,
): bool {
    ctx.sender() == challenge.player
        && challenge.claimed
        && within_residual_a(buffer_a)
        && within_residual_b(buffer_b)
        && within_residual_a(fee_a)
        && within_residual_b(fee_b)
        && within_residual_a(old_counter_a)
        && within_residual_b(old_counter_b)
        && within_residual_a(travel_counter_a)
        && within_residual_b(travel_counter_b)
}

### exploitation: `v1/sources/versioned.move`, `v2/sources/versioned.move`, `v3/sources/versioned.move`

Purpose. Defines the protocol version gate used by accounting, flash loans, and withdrawals. Version design. new always initializes version to 1. v1 has SUPPORTED_VERSION = 1. v2 has SUPPORTED_VERSION = 2. v3 has SUPPORTED_VERSION = 3. assert_supported accepts any version less than or equal to the package's supported version. Vulnerability. A Versioned { version: 1 } object passes v1, v2, and v3 checks. That lets a transaction mix old valuation, newer flash-loan functionality, and newest withdra

Documented artifact:
public fun new(ctx: &mut TxContext): Versioned {
    Versioned { id: object::new(ctx), version: 1 }
}

public fun assert_supported(versioned: &Versioned) {
    assert!(versioned.version <= SUPPORTED_VERSION, EUnsupportedVersion);
}

### exploitation: `v1/sources/sharehouse/accounting.move`

Purpose. Calculates AUM from the original old counter-only sharehouse and mints LP based on sharehouse.last_aum. Old accounting path. calculate_aum only reads the old counter position and sharehouse buffer. It has no travel counter component because travel counter support is introduced later. It uses old_counter::pool::quote_bin_from_price, which maps the default price to bin 101. The seeded old counter position range is [100, 100], so v1 treats it as out of range. Out-of-range accounting collap

Documented artifact:
let selected_bin = old_counter::pool::quote_bin_from_price(price);
old_counter::pool::refresh_position_info_v1(old_counter_pool, sharehouse::old_counter_position_mut(sharehouse), price);
let (position_base, position_quote) = old_counter::pool::last_amounts(sharehouse::old_counter_position(sharehouse));
let (buffer_base, buffer_quote) = sharehouse::buffer_amounts(sharehouse);
math::base_value_in_quote(position_base + buffer_base, price) + ((position_quote + buffer_quote) as u128)

**Expected:** last_aum = ((1_000_000_000_000 / 1_000_000_000_000) * 2_500_000_000 / 1_000_000)
         + 1
         + 1_000_000
         = 1_002_501

### exploitation: `v1/sources/sharehouse/accounting.move` (command 2)

Purpose. Calculates AUM from the original old counter-only sharehouse and mints LP based on sharehouse.last_aum. Old accounting path. calculate_aum only reads the old counter position and sharehouse buffer. It has no travel counter component because travel counter support is introduced later. It uses old_counter::pool::quote_bin_from_price, which maps the default price to bin 101. The seeded old counter position range is [100, 100], so v1 treats it as out of range. Out-of-range accounting collap

Documented artifact:
public fun deposit(
    sharehouse: &mut Sharehouse,
    config: &GlobalConfig,
    versioned: &Versioned,
    base_payment: Coin,
    quote_payment: Coin,
    ctx: &mut TxContext,
): Coin {
    versioned::assert_supported(versioned);
    let denominator = sharehouse::last_aum(sharehouse);
    deposit_with_denominator(sharehouse, config, base_payment, quote_payment, denominator, 1, ctx)
}

**Expected:** last_aum = ((1_000_000_000_000 / 1_000_000_000_000) * 2_500_000_000 / 1_000_000)
         + 1
         + 1_000_000
         = 1_002_501

### exploitation: `v2/sources/sharehouse/flash.move`

Purpose. Adds a base-asset flash-loan facility. Key behavior. The loan amount must equal 20_000_000_000_000_000 base units. The function removes that amount from the sharehouse base buffer. It returns a non-droppable FlashLoanReceipt. Repayment must include principal plus a 9 bps fee. Important implication. The flash loan is not the broken primitive. It is useful because it empties the base buffer before the stale v1 AUM refresh and provides enough temporary base value to mint almost all LP shar

Documented artifact:
const FLASH_LOAN_FACILITY_BASE: u64 = 20_000_000_000_000_000;
const FLASH_LOAN_FEE_BPS: u64 = 9;

public fun flash_loan_base(
    sharehouse: &mut Sharehouse,
    config: &GlobalConfig,
    versioned: &Versioned,
    amount: u64,
    ctx: &mut TxContext,
): (Coin, FlashLoanReceipt) {
    versioned::assert_supported(versioned);
    config::check_keeper(config, ctx.sender());
    assert!(amount == FLASH_LOAN_FACILITY_BASE, EInvalidLoanAmount);
    let (buffer_base, _) = sharehouse::buffer_amounts(sharehouse);
    assert!(amount > 0 && amount <= buffer_base, EInvalidLoan);
    let (fee_base, required_repayment_base) = quote_flash_loan_base_repayment(amount);
    let receipt = FlashLoanReceipt {
        sharehouse_id: sharehouse::sharehouse_id(sharehouse),
        principal_base: amount,
        fee_base,
        required_repayment_base,
    };
    sharehouse::increase_outstanding_flash_base(sharehouse, required_repayment_base);
    (coin::from_balance(sharehouse::sp

**Expected:** returns a non-droppable FlashLoanReceipt.

### exploitation: `v3/sources/sharehouse.move`

Purpose. Extends the old sharehouse object with a travel counter position stored as a dynamic object field. Important implication. The travel counter position is real sharehouse-owned state, but v1 accounting cannot see this dynamic child. This creates a mismatch between what old accounting prices and what new withdrawals redeem.

Documented artifact:
const TRAVEL_COUNTER_POSITION_KEY: vector = b"TRAVEL_COUNTER_POSITION";

public fun attach_travel_counter_position(sharehouse: &mut Sharehouse, position: travel_counter::pool::Position) {
    assert!(!dynamic_object_field::exists_with_type, travel_counter::pool::Position>(&sharehouse.id, TRAVEL_COUNTER_POSITION_KEY), ETravelCounterAlreadyAttached);
    dynamic_object_field::add(&mut sharehouse.id, TRAVEL_COUNTER_POSITION_KEY, position);
}

public(package) fun travel_counter_position_mut(sharehouse: &mut Sharehouse): &mut travel_counter::pool::Position {
    dynamic_object_field::borrow_mut, travel_counter::pool::Position>(&mut sharehouse.id, TRAVEL_COUNTER_POSITION_KEY)
}

### exploitation: `v3/sources/sharehouse/withdraw.move`

Purpose. Adds certificate-style withdrawals that can drain both the old counter leg and the new travel counter leg. Certificate withdrawal path. new_withdraw_cert creates a withdrawal receipt with withdrawal_profile = 3. collect_position_fees collects and shares both old counter and travel counter fees. collect_position_rewards collects and shares both old counter and travel counter rewards. process_old_counter removes the user's share from the old counter pool. withdraw_travel_counter removes t

Documented artifact:
public fun new_withdraw_cert(
    sharehouse: &mut Sharehouse,
    config: &GlobalConfig,
    versioned: &Versioned,
    lp: Coin,
): WithdrawReceipt {
    versioned::assert_supported(versioned);
    new_receipt(sharehouse, config, lp, 3)
}

public fun withdraw_travel_counter(
    sharehouse: &mut Sharehouse,
    receipt: &mut WithdrawReceipt,
    pool: &mut travel_counter::pool::Pool,
    ctx: &mut TxContext,
) {
    assert_receipt(sharehouse, receipt);
    assert!(receipt.withdrawal_profile == 3, EUnsupportedWithdrawalProfile);
    let (base_coin, quote_coin) = travel_counter::pool::remove_share(
        pool,
        sharehouse::travel_counter_position_mut(sharehouse),
        receipt.user_lp_amount,
        receipt.total_lp_amount,
        ctx,
    );
    receipt.assets_base.join(base_coin.into_balance());
    receipt.assets_quote.join(quote_coin.into_balance());
    receipt.secondary_done = true;
}

**Expected:** returns the accumulated base and quote coins.

### exploitation: `old_counter/sources/pool.move`

Purpose. Simulates the old counter pool and its accounting profiles. Relevant behavior. quote_bin_from_price maps the default oracle price to bin 101. The seeded position range is [100, 100]. v1 accounting therefore treats the position as out of range. Out-of-range accounting overwrites accounted_a and accounted_b with maintenance margins.

Documented artifact:
const MAINTENANCE_MARGIN_A: u64 = 1_000_000_000_000;
const MAINTENANCE_MARGIN_B: u64 = 1;

fun apply_accounting(position: &mut Position, selected_bin: u32, accounting_profile: u64) {
    if (selected_bin > position.upper_bin) {
        position.accounted_a = MAINTENANCE_MARGIN_A;
        position.accounted_b = MAINTENANCE_MARGIN_B;
    } else if (selected_bin < position.lower_bin) {
        position.accounted_a = MAINTENANCE_MARGIN_A;
        position.accounted_b = MAINTENANCE_MARGIN_B;
    } else {
        position.accounted_a = position.principal_a + ACCRUED_FEE_A;
        position.accounted_b = position.principal_b + ACCRUED_FEE_B;
    };
}

### analysis: Finding the Vulnerability

The vulnerability is the combination of three independent-looking behaviors: 1. versioned::assert_supported is backward-compatible instead of exact-version or migration-aware. 2. v1::accounting::refresh_aum can still write sharehouse.last_aum using old counter-only valuation. 3. v3::withdraw::new_withdraw_cert trusts LP supply ratios and pays out from all current sharehouse value sources. The exploit is therefore not a single faulty arithmetic line. It is a state-machine break across package ver

**Expected:** lp_amount = total_lp_supply * deposit_value_quote / last_aum
...
collect_position_fees
collect_position_rewards
process_old_counter
withdraw_travel_counter
process_buffer
complete_withdraw

### exploitation: The Exploit Flow

1. Inspect sources/setup.move and identify that is_solved checks residual balances for buffer, fees, old counter, and travel counter. 2. Claim the player's starting base and quote coins via setup::claim. 3. Load the shared objects needed by the PTB: sharehouse, config, versioned, oracle, price info, old counter pool, travel counter pool, and Clock. 4. First PTB: borrow the fixed base amount with v2::flash::flash_loan_base, merge it with the player's starting base coin, call witness_oracle::oracl

**Expected:** round 1: flash-loan-backed LP inflation and repayment
round 2: recycle withdrawn marks to finish the residual drain

### exploitation: `htb/solver/solver.py` — Integer model

Before sending transactions, the solver mirrors the Move arithmetic so it knows exactly how many rounds are needed. Line-by-line breakdown. model_accounted_base_after_v1_refresh and model_accounted_quote_after_v1_refresh mirror the old counter maintenance margins after the v1 refresh. model_buffer_base is reduced by the flash-loan principal during the first model round. model_last_aum mirrors v1's stale AUM denominator. model_deposit_value mirrors v1's old quote-value conversion. model_inflated_

```python
model_last_aum = (
    (
        (model_accounted_base_after_v1_refresh + model_buffer_base)
        // base_decimal_factor
    )
    * oracle_price_e6
    // quote_price_scale
    + model_accounted_quote_after_v1_refresh
    + model_buffer_quote
)
model_deposit_value = (
    model_attacker_base // base_decimal_factor
) * oracle_price_e6 // quote_price_scale + model_attacker_quote
model_inflated_lp = model_lp_supply * model_deposit_value // model_last_aum
```

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `blockchain/Second Stamp/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/blockchain/Second%20Stamp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
