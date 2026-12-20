# Bobles and Narnes Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-85BA44C28F2CD5CC`
> Repository: hax1ng/LACTF2026
> Original path: web/bobles_and_narnes/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/web/bobles_and_narnes/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

We're given a bookstore web app built with Bun (a Node.js alternative). You register an account with $1,000 balance and can buy books. One of the books is called "Flag" and costs... $1,000,000. Obviously we can't afford it. There's also a "sample" system - if you add a book as a sample (is_sample: 1), it's free but you only get a preview file. The flag sample just contains <REDACTED_FLAG>

## Concept

Here's where it gets spicy. The app uses Bun's built-in SQL with template literals: I spent hours trying different type coercion tricks. Stuff like 0.5, "0x1", null, empty strings... nothing worked for the core exploit. Then I discovered something beautiful: Bun SQL is case-insensitive when mapping object properties to columns. JavaScript property access is case-sensitive: But when Bun SQL inserts this object, it matches IS_SAMPLE to the is_sample column because it doesn't care about case!

## Objective

Reproduce the documented solution for Bobles and Narnes Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Understanding the Code
- Understanding the Code (command 2)
- The Vulnerability
- The Vulnerability (command 2)

## Tools

python, strings, file

## Phases

### analysis: Understanding the Code

Here's the important part. When you add items to your cart: And when you checkout: So the logic is: 1. Add time: If is_sample is truthy, skip the price calculation 2. Checkout time: If is_sample is truthy, give the sample file; otherwise give the full file Simple enough. We need is_sample to be truthy when adding (to avoid paying) but falsy when checking out (to get the full file). Seems impossible since it's stored in a database, right?

```javascript
// server.js - /cart/add endpoint
const cartEntries = products
    .filter((product) => books.some((book) => book.id === product.book_id))
    .filter((product) => !+product.is_sample)  //  {
    if (entry.is_sample) return acc;  // Samples are free
    const book = books.find((book) => book.id === entry.book_id);
    return acc + book.price;
}, 0);
```

### analysis: Understanding the Code (command 2)

Here's the important part. When you add items to your cart: And when you checkout: So the logic is: 1. Add time: If is_sample is truthy, skip the price calculation 2. Checkout time: If is_sample is truthy, give the sample file; otherwise give the full file Simple enough. We need is_sample to be truthy when adding (to avoid paying) but falsy when checking out (to get the full file). Seems impossible since it's stored in a database, right?

```javascript
// server.js - /cart/checkout endpoint
const filePath = path.join(
    __dirname,
    "books",
    item.is_sample ? book.file.replace(/\.([^.]+)$/, "_sample.$1") : book.file
);
```

### analysis: The Vulnerability

Here's where it gets spicy. The app uses Bun's built-in SQL with template literals: I spent hours trying different type coercion tricks. Stuff like 0.5, "0x1", null, empty strings... nothing worked for the core exploit. Then I discovered something beautiful: Bun SQL is case-insensitive when mapping object properties to columns. JavaScript property access is case-sensitive: But when Bun SQL inserts this object, it matches IS_SAMPLE to the is_sample column because it doesn't care about case!

```javascript
await db`INSERT INTO cart_items ${db(cartEntries)}`;
```

### analysis: The Vulnerability (command 2)

Here's where it gets spicy. The app uses Bun's built-in SQL with template literals: I spent hours trying different type coercion tricks. Stuff like 0.5, "0x1", null, empty strings... nothing worked for the core exploit. Then I discovered something beautiful: Bun SQL is case-insensitive when mapping object properties to columns. JavaScript property access is case-sensitive: But when Bun SQL inserts this object, it matches IS_SAMPLE to the is_sample column because it doesn't care about case!

```javascript
const obj = { IS_SAMPLE: 0, is_sample: 1 };
console.log(obj.is_sample);  // 1 (reads lowercase)
```

### exploitation: The Exploit

Send a product with BOTH keys: What happens: 1. JavaScript filter reads product.is_sample → gets 1 (truthy) → skips price calculation 2. Bun SQL insert sees IS_SAMPLE: 0 → stores 0 in the is_sample column 3. At checkout reads item.is_sample from DB → gets 0 (falsy) → returns full flag.txt! We bypassed the $1,000,000 price check and got the full flag file. Our balance goes negative (-$999,000) but who cares, we got the flag!

Documented artifact:
{
    "book_id": "2a16e349fb9045fa",
    "IS_SAMPLE": 0,
    "is_sample": 1
}

**Expected:** returns full flag.

## Lessons Learned

- Bun isn't Node.js - it has its own SQL implementation with different behaviors.
- Case sensitivity assumptions are dangerous.
- JavaScript is case-sensitive, but not everything it talks to is.
- Always test locally first (as the hint suggested).
- The case sensitivity behavior was much easier to discover by experimenting with a local instance.
- This was a really clever challenge that required understanding the subtle differences between how JavaScript and Bun SQL handle object properties.

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `web/bobles_and_narnes/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/web/bobles_and_narnes/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
