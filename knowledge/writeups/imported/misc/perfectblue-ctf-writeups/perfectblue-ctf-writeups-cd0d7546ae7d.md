# IdleGame

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B4E780DBB5D37CA1`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/BalsnCTF/IdleGame/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/BalsnCTF/IdleGame/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2020
**Difficulty:** 

## Description

IdleGame ============ 857 points - 4 Solves I first started by performing source code review on Tokens.sol. It implements multiple contract definitions such as ERC20 , FlashERC20, and ContinuousToken. The interesting part here is ContinuousToken, which are tokens that are managed by bonding curve contracts. In short, the prices of such token are calculated continously. Few properties of that are tokens can be minted limitlessly, the buy and sell prices of tokens are dependent on the token minted, and has instant liquidity. The ContinuousToken creates an object for Bancor Bonding Curve as shown as the line below The contract for BancorBondingCurve is deployed on ropsten on address 0xF88212805fE6e37181DE56440CF350817FF87130. Next thing, I did was to pull off the source code of the uploaded contract file from the ropsten chain. BancorBondingCurve is a mathematical curve which defines the re

## Concept

IdleGame ============ 857 points - 4 Solves I first started by performing source code review on Tokens.sol. It implements multiple contract definitions such as ERC20 , FlashERC20, and ContinuousToken. The interesting part here is ContinuousToken, which are tokens that are managed by bonding curve contracts. In short, the prices of such token are calculated continously. Few properties of that are tokens can be minted limitlessly, the buy and sell prices of tokens are dependent on the token minted, and has instant liquidity. The ContinuousToken creates an object for Bancor Bonding Curve as shown as the line below The contract for BancorBondingCurve is deployed on ropsten on address 0xF88212805fE6e37181DE56440CF350817FF87130. Next thing, I did was to pull off the source code of the uploaded contract file from the ropsten chain. BancorBondingCurve is a mathematical curve which defines the re

## Objective

Reproduce the documented solution for IdleGame and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
BancorBondingCurve public constant BBC = BancorBondingCurve(0xF88212805fE6e37181DE56440CF350817FF87130);

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Reserve Ratio = Reserve Token Balance / (Continuous Token Supply x Continuous Token Price)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
function giveMeMoney() public {                                         // It can provide us 1 BSN
        require(balanceOf(msg.sender) == 0, "BalsnToken: you're too greedy");
        _mint(msg.sender, 1);

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
constructor() public {
        uint initialValue = 15000000 * (10 ** 18);                   
        BSN = new BalsnToken(initialValue);                          // // 15,000,000 BSN Cap
        IDL = new IdleGame(address(BSN), 999000);                   // ReserveRatio is 999000
        BSN.approve(address(IDL), uint(-1));                        // BSN can be used to mint IDL tokens
                                                                    //uint(-1) is infinity allowance
        IDL.buyGamePoints(initialValue);
    }

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
constructor (address BSNAddr, uint32 reserveRatio) public ContinuousToken(reserveRatio) ERC20("IdleGame", "IDL") {
        owner = msg.sender;                                     // Deployer is the owner of the token
        BSN = BalsnToken(BSNAddr);                              // IDL can be purchased using BSN
        _mint(msg.sender, 0x9453 * scale);                      // 37971 IDL Tokens
    }

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
function buyGamePoints(uint amount) public returns (uint) {
        uint bought = _continuousMint(amount);                          // How much IDL will I get from BSN
        BSN.transferFrom(msg.sender, address(this), amount);            // BSN coins can be converted to IDL 
        _mint(msg.sender, bought);                                      // You will get IDL
        return bought;
    }
    
    function sellGamePoints(uint amount) public returns (uint) {        // Accepts Amount in IDL 
        uint bought = _continuousBurn(amount);
        _burn(msg.sender, amount);
        BSN.transfer(msg.sender, bought);
        return bought;
    }

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/BalsnCTF/IdleGame/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/BalsnCTF/IdleGame/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
