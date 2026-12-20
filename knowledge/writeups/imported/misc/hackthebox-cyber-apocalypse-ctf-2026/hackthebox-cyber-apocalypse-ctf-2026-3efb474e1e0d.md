# Caldrin's Day Away

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A9997CFC839AEC99`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: blockchain/Caldrin's Day Away/README.md
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/blockchain/Caldrin's%20Day%20Away/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** easy

## Description

Caldrin leaves his chapel desk for a quiet morning at the market, but the quay is already in disorder. Sailors argue over claim-marks, merchants blame bad luck, and Verrin Goldhand, a broker tied to Damas Marrowcairn’s trade offices, is always nearby when fortunes turn strange. At a small dockside Sharehouse, Caldrin finds several suspicious marks sealed with the same pale wax, turning his day off into the start of a deeper investigation.

## Concept

The vulnerable path is: The stamped order is approved once during setup. But the value returned by the order depends on the current market reserve. So the plan is: 1. get a small valid claim-mark, 2. borrow a large amount of CROWN, 3. trade the borrowed CROWN into the market, 4. make the Sharehouse recount while the reserve is high, 5. redeem the claim-mark, 6. swap enough SALT back to CROWN, 7. repay the loan. After that, the Sharehouse has paid out too much.

## Objective

Reproduce the documented solution for Caldrin's Day Away and recover the flag.

## Prerequisites

- Setup.sol creates the whole challenge. It deploys: CROWN, the main coin SALT, the second market token the market the flash lender the stamp desk the Sharehouse Important values: The player can call takeTravelPurse() one time. This gives the player 10_000e6 CROWN, and also gives them permission to deposit that much into the Sharehouse. Setup.sol also approves one stamped recount order: That order c

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reading Solidity contracts
- Understanding ERC20-style token transfers and approvals
- Understanding simple AMM pricing
- Understanding flash-loan style callbacks
- Following accounting logic across multiple contracts
- Writing a small exploit contract

## Tools

curl, python, docker

## Phases

### exploitation: Analyzing the Source Code

The main files are in challenge/backend/contracts/. The important contracts are: Setup.sol DocksideSharehouse.sol DocksideMarket.sol GoldhandCredit.sol PublicStampDesk.sol TradeToken.sol The goal is not to get rich in the player's wallet. The goal is to make Setup.isSolved() return true. So we only need to drain the Sharehouse below 150_000e6 CROWN.

Documented artifact:
function isSolved() external view returns (bool) {
    return crownCoin.balanceOf(address(sharehouse)) < SOLVE_THRESHOLD;
}

**Expected:** return true.

### analysis: `Setup.sol`

Setup.sol creates the whole challenge. It deploys: CROWN, the main coin SALT, the second market token the market the flash lender the stamp desk the Sharehouse Important values: The player can call takeTravelPurse() one time. This gives the player 10_000e6 CROWN, and also gives them permission to deposit that much into the Sharehouse. Setup.sol also approves one stamped recount order: That order calls the market: This matters because the Sharehouse will later trust the result.

Documented artifact:
uint256 public constant MARKET_SEED = 1_000_000e6;
uint256 public constant SHAREHOUSE_HOLDINGS = 1_000_000e6;
uint256 public constant GOLHAND_LIQUIDITY = 90_000_000e6;
uint256 public constant SAILOR_CLAIM_MARKS = 990_000 ether;
uint256 public constant TRAVEL_PURSE = 10_000e6;
uint256 public constant SOLVE_THRESHOLD = 150_000e6;

### analysis: `Setup.sol` (command 2)

Setup.sol creates the whole challenge. It deploys: CROWN, the main coin SALT, the second market token the market the flash lender the stamp desk the Sharehouse Important values: The player can call takeTravelPurse() one time. This gives the player 10_000e6 CROWN, and also gives them permission to deposit that much into the Sharehouse. Setup.sol also approves one stamped recount order: That order calls the market: This matters because the Sharehouse will later trust the result.

Documented artifact:
function takeTravelPurse() external {
    require(!travelPurseTaken, "PURSE_ALREADY_TAKEN");

    travelPurseTaken = true;

    crownCoin.mint(msg.sender, TRAVEL_PURSE);

    sharehouse.creditTravelPurse(msg.sender, TRAVEL_PURSE);
}

### analysis: `Setup.sol` (command 3)

Setup.sol creates the whole challenge. It deploys: CROWN, the main coin SALT, the second market token the market the flash lender the stamp desk the Sharehouse Important values: The player can call takeTravelPurse() one time. This gives the player 10_000e6 CROWN, and also gives them permission to deposit that much into the Sharehouse. Setup.sol also approves one stamped recount order: That order calls the market: This matters because the Sharehouse will later trust the result.

Documented artifact:
stampDesk.approveReading(buildPublicRecountOrder());

### analysis: `DocksideSharehouse.sol`

This is where the main bug becomes useful. When a user deposits CROWN, they receive claim-marks. The Sharehouse starts with: 1_000_000e6 recorded holdings 990_000 ether claim-marks already owned by an old sailor address If the player deposits their 10_000e6, they get about 9_900 ether claim-marks. That is small. By itself, it is not enough to drain anything. The dangerous function is recountHoldings(). Anyone can call it. The Sharehouse only checks that the stamped order is approved. It does not

Documented artifact:
claimMarkAmount = (crownCoinAmount * totalClaimMarks) / recordedHoldings;

### analysis: `DocksideSharehouse.sol` (command 2)

This is where the main bug becomes useful. When a user deposits CROWN, they receive claim-marks. The Sharehouse starts with: 1_000_000e6 recorded holdings 990_000 ether claim-marks already owned by an old sailor address If the player deposits their 10_000e6, they get about 9_900 ether claim-marks. That is small. By itself, it is not enough to drain anything. The dangerous function is recountHoldings(). Anyone can call it. The Sharehouse only checks that the stamped order is approved. It does not

Documented artifact:
function recountHoldings(bytes calldata stampedOrder) external {
    bytes memory result = stampDesk.readStampedOrder(stampedOrder);

    uint256 newHoldings = abi.decode(result, (uint256));

    recordedHoldings = newHoldings;
}

### analysis: `DocksideSharehouse.sol` (command 3)

This is where the main bug becomes useful. When a user deposits CROWN, they receive claim-marks. The Sharehouse starts with: 1_000_000e6 recorded holdings 990_000 ether claim-marks already owned by an old sailor address If the player deposits their 10_000e6, they get about 9_900 ether claim-marks. That is small. By itself, it is not enough to drain anything. The dangerous function is recountHoldings(). Anyone can call it. The Sharehouse only checks that the stamped order is approved. It does not

Documented artifact:
uint256 crownCoinAmount = (claimMarkAmount * recordedHoldings) / totalClaimMarks;

### analysis: `DocksideMarket.sol`

The market has two reserves: crownReserve saltReserve The stamped Sharehouse order reads this function: For this challenge: So the return value is basically the current crownReserve. This is the key point: If we increase the market's crownReserve, then the Sharehouse recount records a bigger value. The market trade function lets us do that: Trading from CROWN to SALT adds CROWN into the market and removes some SALT. That raises crownReserve.

Documented artifact:
function valueCargoAsOneGood(uint256 cargoMarkAmount, int128 good)
    external
    view
    returns (uint256)
{
    uint256 reserve = good == 0 ? crownReserve : saltReserve;

    return (cargoMarkAmount * reserve) / totalCargoMarks;
}

**Expected:** return value is basically the current crownReserve.

### analysis: `DocksideMarket.sol` (command 2)

The market has two reserves: crownReserve saltReserve The stamped Sharehouse order reads this function: For this challenge: So the return value is basically the current crownReserve. This is the key point: If we increase the market's crownReserve, then the Sharehouse recount records a bigger value. The market trade function lets us do that: Trading from CROWN to SALT adds CROWN into the market and removes some SALT. That raises crownReserve.

Documented artifact:
cargoMarkAmount = 1_000_000e6
totalCargoMarks = 1_000_000e6

**Expected:** return value is basically the current crownReserve.

### analysis: `DocksideMarket.sol` (command 3)

The market has two reserves: crownReserve saltReserve The stamped Sharehouse order reads this function: For this challenge: So the return value is basically the current crownReserve. This is the key point: If we increase the market's crownReserve, then the Sharehouse recount records a bigger value. The market trade function lets us do that: Trading from CROWN to SALT adds CROWN into the market and removes some SALT. That raises crownReserve.

Documented artifact:
quayMarket.trade(0, 1, amount, 0);

**Expected:** return value is basically the current crownReserve.

### analysis: `GoldhandCredit.sol`

This is the flash lender. The lender sends CROWN, calls our contract, and then checks that the money came back. There is no fee. This gives us a large temporary amount of CROWN. We use that temporary CROWN to push the market reserve before calling the Sharehouse recount.

Documented artifact:
function borrowForOneCall(uint256 amount, bytes calldata data) external {
    uint256 balanceBefore = coin.balanceOf(address(this));

    require(coin.transfer(msg.sender, amount), "LOAN_FAILED");

    activeBorrower = msg.sender;
    IQuayBorrower(msg.sender).onQuayLoan(amount, data);
    activeBorrower = address(0);

    require(coin.balanceOf(address(this)) >= balanceBefore, "DEBT_NOT_RETURNED");
}

**Expected:** gives us a large temporary amount of CROWN.

### analysis: `PublicStampDesk.sol`

The stamp desk approves exact call data. This looks safe at first. The target and calldata must be approved. But the approved call reads a live market reserve. The call is approved, but the reserve can still change. That is the mistake.

Documented artifact:
function readStampedOrder(bytes calldata stampedOrder)
    external
    view
    returns (bytes memory result)
{
    (address target, bytes memory callData) =
        abi.decode(stampedOrder, (address, bytes));

    require(approvedReading[keccak256(stampedOrder)], "STAMP_NOT_ACCEPTED");

    (bool ok, bytes memory returnedData) = target.staticcall(callData);

    return returnedData;
}

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `blockchain/Caldrin's Day Away/README.md`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/blockchain/Caldrin's%20Day%20Away/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
