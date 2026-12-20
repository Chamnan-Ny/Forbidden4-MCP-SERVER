# Business Logic Errors

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-37C93D6F40F5730A`
> Repository: swisskyrepo/PayloadsAllTheThings
> Original path: Business Logic Errors/README.md
> Source: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Business%20Logic%20Errors/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Methodology Review Feature Testing Discount Code Feature Testing Delivery Fee Manipulation Currency Arbitrage Premium Feature Exploitation Refund Feature Exploitation Cart/Wishlist Exploitation Thread Comment Testing Rounding Error References

## Concept

Methodology Review Feature Testing Discount Code Feature Testing Delivery Fee Manipulation Currency Arbitrage Premium Feature Exploitation Refund Feature Exploitation Cart/Wishlist Exploitation Thread Comment Testing Rounding Error References

## Objective

Reproduce the documented solution for Business Logic Errors and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Premium Feature Exploitation
- Refund Feature Exploitation
- Cart/Wishlist Exploitation

## Tools

burpsuite, file

## Phases

### exploitation: Premium Feature Exploitation

Explore the possibility of accessing premium account-only sections or endpoints without a valid subscription. Purchase a premium feature, cancel it, and see if you can still use it after a refund. Look for true/false values in requests/responses that validate premium access. Use tools like Burp's Match & Replace to alter these values for unauthorized premium access. Review cookies or local storage for variables validating premium access.

### exploitation: Refund Feature Exploitation

Purchase a product, ask for a refund, and see if the product remains accessible. Look for opportunities for currency arbitrage. Submit multiple cancellation requests for a subscription to check the possibility of multiple refunds.

### exploitation: Cart/Wishlist Exploitation

Test the system by adding products in negative quantities, along with other products, to balance the total. Try to add more of a product than is available. Check if a product in your wishlist or cart can be moved to another user's cart or removed from it.

## Source

- Repository: `swisskyrepo/PayloadsAllTheThings`
- Path: `Business Logic Errors/README.md`
- Commit: `08ea40e77db3f42ef8f20c65196f3936a19b6c86`
- URL: https://github.com/swisskyrepo/PayloadsAllTheThings/blob/08ea40e77db3f42ef8f20c65196f3936a19b6c86/Business%20Logic%20Errors/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
