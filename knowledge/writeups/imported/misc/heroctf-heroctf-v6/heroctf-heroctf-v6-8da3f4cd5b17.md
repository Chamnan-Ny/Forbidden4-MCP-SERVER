# Data Science

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-965AF45A931B0F3D`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Prog/data-science/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Prog/data-science/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

Here is a database of sells on a online marketplace. Your job as a data analyst is to answer the following questions : 1. If at 2019-12-31 (at the beginning) every person has 10000$, who has the most money by 2023-01-01 (transaction of that day excluded)? 2. By 2023-01-01 (transaction of that day excluded) how much money was spared through discounts? 3. By 2023-01-01 (transaction of that day excluded) how many people have a negative balance? Here are some information about the database fields: Additionally, you should know that Buyers and Sellers are reprensted by a unique ID and are correlated. Buyer 163564 is the same person as Seller 163564. Prices should be floored to the nearest integer, but only at the final stage of the calculation. e.g. If there are two discounts bringing prices down from 10 and 5 to 8.64 and 4.32 respectively, the amount of money spared is 10 + 5 - 8.64 - 4.32 =

## Concept

Here is a database of sells on a online marketplace. Your job as a data analyst is to answer the following questions : 1. If at 2019-12-31 (at the beginning) every person has 10000$, who has the most money by 2023-01-01 (transaction of that day excluded)? 2. By 2023-01-01 (transaction of that day excluded) how much money was spared through discounts? 3. By 2023-01-01 (transaction of that day excluded) how many people have a negative balance? Here are some information about the database fields: Additionally, you should know that Buyers and Sellers are reprensted by a unique ID and are correlated. Buyer 163564 is the same person as Seller 163564. Prices should be floored to the nearest integer, but only at the final stage of the calculation. e.g. If there are two discounts bringing prices down from 10 and 5 to 8.64 and 4.32 respectively, the amount of money spared is 10 + 5 - 8.64 - 4.32 =

## Objective

Reproduce the documented solution for Data Science and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up

## Tools

python, file

## Phases

### analysis: Write Up

This is a rather easy problem to solve, the trick is going about it methodically. Here is a step by step guide to solve this problem: 1. Parse the input file 2. Filter out the time period of interest 3. Calculate the price after discount for each transaction 4. Initialize the balance of each person to 10000 5. Update the balance of each person after each transaction 6. Calculate the 3 end values we need Here is a python script that does just that:

```python
import pandas as pd
pd.options.mode.chained_assignment = None 

# Load file
FILENAME = "orders.csv"
orders_df = pd.read_csv(FILENAME)

# Filter out transactions before 2023-01-01
orders_df['date'] = pd.to_datetime(orders_df['date'])
filtered_orders = orders_df[orders_df['date'] < '2023-01-01']

# Calculate price after discount
filtered_orders['effective_price'] = filtered_orders['price'] * (1 - filtered_orders['discount'] / 100)
filtered_orders['effective_price'] = filtered_orders['effective_price']

# Initialize balances
initial_balance = 10000
unique_ids = set(filtered_orders['buyer_id']).union(set(filtered_orders['seller_id']))
balances = {uid: initial_balance for uid in unique_ids}

# Update balances based on transactions
for index, row in filtered_orders.iterrows():
    buyer_id = row['buyer_id']
    seller_id = row['seller_id']
    effective_price = row['effective_price']

    balances[buyer_id] -= effective_price
    balances[seller_id] += effective_price

# Calculate total spared through discounts
total_discount = int((filtered_orders['price'] - filtered_orders['effective_price']).sum())

# Count negative balances
negative_balances_count = sum(1 for balance in balances.values() if balance < 0)

# Person with the highest balance
wealthiest_person = max(balances, key=balances.get)
highest_balance = balances[wealthiest_person]

print(f"<REDACTED_FLAG>_{total_discount}_{negative_balances_count}}}")
```

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Prog/data-science/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Prog/data-science/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
