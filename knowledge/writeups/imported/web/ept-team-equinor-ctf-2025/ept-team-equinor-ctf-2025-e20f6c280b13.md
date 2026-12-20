# SIFI - shop-8

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9FE1178266CF0374`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/web/shop-8/sifi/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/shop-8/sifi/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

By looking through main.py, it's not at first obvious where the vulnerability is. All the SQL queries seem to be parameterized (i.e. not injectable), and the logic seems sound. However, there is one weird quirk with the POST /activity endpoint: If you send a request to it containing both sell and buy values, it will first sell and then buy. Okay, seems harmless enough. What is more concerning is how it handles the variable activity: When we sell an item, it uses the variable activity to iterate over activity. Before the sell, activity is set to an array of tuples like so: But after the for loop, the value of activity is suddenly just the last tuple in the array: If we actually have thhe item

## Concept

By looking through main.py, it's not at first obvious where the vulnerability is. All the SQL queries seem to be parameterized (i.e. not injectable), and the logic seems sound. However, there is one weird quirk with the POST /activity endpoint: If you send a request to it containing both sell and buy values, it will first sell and then buy. Okay, seems harmless enough. What is more concerning is how it handles the variable activity: When we sell an item, it uses the variable activity to iterate over activity. Before the sell, activity is set to an array of tuples like so: But after the for loop, the value of activity is suddenly just the last tuple in the array: If we actually have thhe item

## Objective

Reproduce the documented solution for SIFI - shop-8 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon/initial assessment
- Recon/initial assessment (command 2)
- Recon/initial assessment (command 3)

## Tools

python, strings

## Phases

### recon: Recon/initial assessment

By looking through main.py, it's not at first obvious where the vulnerability is. All the SQL queries seem to be parameterized (i.e. not injectable), and the logic seems sound. However, there is one weird quirk with the POST /activity endpoint: If you send a request to it containing both sell and buy values, it will first sell and then buy. Okay, seems harmless enough. What is more concerning is how it handles the variable activity: When we sell an item, it uses the variable activity to iterate

```python
if "sell" in request.form:
    item_id = request.form.get("sell")
    owned = 0
    for activity in activity:
        if activity[1] == item_id:
            if activity[2] == "buy":
                owned += 1
            elif activity[2] == "sell":
                owned -= 1
    if owned >= 1:
        cursor.execute("INSERT INTO activity (session_id, item_id, type) VALUES (?, ?, 'sell')", (g.session_id, item_id))
        activity = [*activity, (g.session_id, item_id, "sell")]
        db.commit()
    else:
        return redirect("/")
if "buy" in request.form:
    item_id = request.form.get("buy")
    balance = 137
    for activity in activity:
        if activity[2] == "buy":
            balance -= items[activity[1]]
        elif activity[2] == "sell":
            balance += items[activity[1]]
    if balance >= items[item_id]:
        cursor.execute("INSERT INTO activity (session_id, item_id, type) VALUES (?, ?, 'buy')", (g.session_id, item_id))
        activity = [*activity, (g.session_id, item_id, "buy")]
        db.commit()
    else:
        return redirect("/")
```

### recon: Recon/initial assessment (command 2)

By looking through main.py, it's not at first obvious where the vulnerability is. All the SQL queries seem to be parameterized (i.e. not injectable), and the logic seems sound. However, there is one weird quirk with the POST /activity endpoint: If you send a request to it containing both sell and buy values, it will first sell and then buy. Okay, seems harmless enough. What is more concerning is how it handles the variable activity: When we sell an item, it uses the variable activity to iterate

```python
[
    ("session_id_1", "joke", "buy"),
    ("session_id_1", "joke", "sell"),
    ("session_id_1", "joke", "buy")
]
```

### recon: Recon/initial assessment (command 3)

By looking through main.py, it's not at first obvious where the vulnerability is. All the SQL queries seem to be parameterized (i.e. not injectable), and the logic seems sound. However, there is one weird quirk with the POST /activity endpoint: If you send a request to it containing both sell and buy values, it will first sell and then buy. Okay, seems harmless enough. What is more concerning is how it handles the variable activity: When we sell an item, it uses the variable activity to iterate

```python
("session_id_1", "joke", "buy")
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/web/shop-8/sifi/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/shop-8/sifi/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
