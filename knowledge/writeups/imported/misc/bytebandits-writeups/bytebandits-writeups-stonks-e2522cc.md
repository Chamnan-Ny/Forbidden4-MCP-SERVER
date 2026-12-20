# Stonks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-29C4D5CA4EEFD0C8`
> Repository: ByteBandits/writeups
> Original path: csaw-quals-2023/misc/stonk/gjain-7/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-quals-2023/misc/stonk/gjain-7/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** , one has 2000 balance and needs 9000 to buy the flag.
**Difficulty:** 

## Description

If we pay attention to the threadTransact method, we can notice that first the s1 gets deducted from our portfolio then the trade pushed onto the TRADING_POST, which will add s2 into the portfolio. However if the number requests exceed a certain rate, portfolio is backed up (so we are at the previous state), but the TRADING_POST is not cleared, which is the gap. Now when the TRADING_POST gets processed, extra stocks get added into the portfolio. We exploit this by creating two threads: 1. One will just buy and sell the same stock, to throttled the requests. 2. Another one will be to trade between two securties, this is where we get extra stocks from.

## Concept

Reproduce the documented solution for Stonks and recover the flag.

## Objective

Reproduce the documented solution for Stonks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Finding gap

## Tools

python

## Phases

### analysis: Finding gap

If we pay attention to the threadTransact method, we can notice that first the s1 gets deducted from our portfolio then the trade pushed onto the TRADING_POST, which will add s2 into the portfolio. However if the number requests exceed a certain rate, portfolio is backed up (so we are at the previous state), but the TRADING_POST is not cleared, which is the gap. Now when the TRADING_POST gets processed, extra stocks get added into the portfolio. We exploit this by creating two threads: 1. One wi

```py
def threadTransact():
    global QUEUE
    global TRADEPOST
    bkup = dict()
    while True:
        if QUEUE:
            key, action, s1, s2 = QUEUE.popleft()
            p = DB.getInstance().getUser(key)
            #process trading by posting trade request
            #onto the classified
            if action == 3:
                if(postTrade(key, s1)):
                    TRADEPOST.append((key, s1, s2))
            #money related actions is very costly to the server,
            #throttle if the user has more than 1 requests per second
            #over 10 second survey period
            if p.requests > 10:
                #Throttling, ignore request and attempts to restore
                if key in bkup:
                    p = DB.getInstance().getUser(key)
                    p.balance = bkup[key].balance
                    p.requests = bkup[key].requests
                    p.portfolio = bkup[key].portfolio
                continue
            bkup[key] = Portfolio.bkup(key, p.portfolio, p.balance, p.requests)
            if action == 1:
                buyDB(key, s1)
            elif action == 2:
                sellDB(key, s1)
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `csaw-quals-2023/misc/stonk/gjain-7/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-quals-2023/misc/stonk/gjain-7/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
