# Shop 7 - EquinorCTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-24A20BB593A9D68E`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/web/shop-7/synapse_burnout/Shop 7.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/shop-7/synapse_burnout/Shop%207.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

What is an arcade without a retro merch store? We ditched all those fancy new JavaScript frameworks from last year and simply went back to our roots like the good old days! Our shop this year boasts a unique, one of a kind pair of EPT socks that you can claim physically at the admin booth after you have bought the socks in the shop and submitted the flag on the platform!

## Concept

We are presented with a shopping page in which you can buy a Dummy Flag and a pair of EPT socks: As soon as I saw that you can get them in real life I was LOCKED IN I started reading through the source code and didn't find anything that I could exploit. However, I noticed that the user registration looked kinda weird: @app.route("/register", methods=["POST"]) def register(): data = request.json customer = Customer() for key, value in data.items(): setattr(customer, key, value) shop_manager.add_customer(customer) response = redirect("/") response.set_cookie("token", customer.get_token()) return response id: str name: str password: str token: str cash: int = 137 Host: synapseburnout-37916fcc-s

## Objective

Reproduce the documented solution for Shop 7 - EquinorCTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Analysis ----- (command 2)
- Analysis ----- (command 3)

## Tools

python

## Phases

### analysis: ---- Analysis -----

We are presented with a shopping page in which you can buy a Dummy Flag and a pair of EPT socks: As soon as I saw that you can get them in real life I was LOCKED IN I started reading through the source code and didn't find anything that I could exploit. However, I noticed that the user registration looked kinda weird: @app.route("/register", methods=["POST"]) def register(): data = request.json customer = Customer() for key, value in data.items(): setattr(customer, key, value) shop_manager.add_c

**Expected:** - I realized that the **attributes** of the new Customer were being **passed into setattr() without any verification**, meaning we are witnessing a **mass assignment** vulnerability. I can just change the **__cash** attribute to how much money I want my customer to have!

### analysis: ---- Analysis ----- (command 2)

We are presented with a shopping page in which you can buy a Dummy Flag and a pair of EPT socks: As soon as I saw that you can get them in real life I was LOCKED IN I started reading through the source code and didn't find anything that I could exploit. However, I noticed that the user registration looked kinda weird: @app.route("/register", methods=["POST"]) def register(): data = request.json customer = Customer() for key, value in data.items(): setattr(customer, key, value) shop_manager.add_c

Documented artifact:
 

- It didn't work ;(

- But I couldn't give up on the socks! 

- I googled the double underscore prefix and learned about **Python Name Mangling**. Basically, it's functionality that makes it harder to unintentionally access the attributes of a parent class.

### ---- Exploitation -----

- The exploit:
	- In this case __cash is mangled into **_Customer__cash**.
	- So by sending `"_Customer__cash":9999999` in the /register request we are able to call **setattr(customer, _Customer__cash, 999999)**, overwriting the cash default amount.

- Let's send the request:

**Expected:** - I realized that the **attributes** of the new Customer were being **passed into setattr() without any verification**, meaning we are witnessing a **mass assignment** vulnerability. I can just change the **__cash** attribute to how much money I want my customer to have!

### analysis: ---- Analysis ----- (command 3)

We are presented with a shopping page in which you can buy a Dummy Flag and a pair of EPT socks: As soon as I saw that you can get them in real life I was LOCKED IN I started reading through the source code and didn't find anything that I could exploit. However, I noticed that the user registration looked kinda weird: @app.route("/register", methods=["POST"]) def register(): data = request.json customer = Customer() for key, value in data.items(): setattr(customer, key, value) shop_manager.add_c

Documented artifact:
- Our user is created and we have enough cash to buy the socks! 

 
 

- **Flag: <REDACTED_FLAG>**

team: *synapse_burnout*
writeup by *varanda* - 09/11/2025

**Expected:** - I realized that the **attributes** of the new Customer were being **passed into setattr() without any verification**, meaning we are witnessing a **mass assignment** vulnerability. I can just change the **__cash** attribute to how much money I want my customer to have!

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/web/shop-7/synapse_burnout/Shop 7.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/web/shop-7/synapse_burnout/Shop%207.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
