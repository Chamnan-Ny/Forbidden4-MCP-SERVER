# ALLES! CTF 2021

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B3247985EF154DD`
> Repository: balsn/ctf_writeup
> Original path: 20210904-allesctf/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20210904-allesctf/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `padding_oracle`
**Platform:** 20210904 Allesctf
**Difficulty:** 

## Description

Jonah1005 (@jonah1005w) This challenge is solved after the CTF ends. Legit Bank seems to be a simple defi system with five entrypoints. Users can deposit into the bank and receive the interest. Since there's no on-chain borrowing in the bank, it seems to be some undercollaterized defi protocol like maple finance, TrueFi, etc.

## Concept

Jonah1005 (@jonah1005w) This challenge is solved after the CTF ends. Legit Bank seems to be a simple defi system with five entrypoints. Users can deposit into the bank and receive the interest. Since there's no on-chain borrowing in the bank, it seems to be some undercollaterized defi protocol like maple finance, TrueFi, etc.

## Objective

Reproduce the documented solution for ALLES! CTF 2021 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Issue
- Issue (command 2)
- Issue (command 3)

## Phases

### analysis: Issue

Bank manager would call invest to send the funds to a receiver. The vulnerability lies in the function invest The program would check whether the bank_manager is signed. Here's how the problem is. The program reads the address of bank_manager from the bank. Since the bank is provieded by the user, an attacker can provide a fake bank and replace the bank_manger with his own address. I simply create a new function in the program to clone a bank and replace the bank_manager. /// See struct BankInst

```rust
/// See struct BankInstruction for docs
fn invest(_program_id: &Pubkey, accounts: &[AccountInfo], amount: u64) -> ProgramResult {
    let [bank_info, vault_info, vault_authority_info, dest_token_account_info, manager_info, _spl_token_program] =
        array_ref![accounts, 0, 6];
    // verify that manager has approved
    if !manager_info.is_signer {
        return Err(ProgramError::MissingRequiredSignature);
    }

    // verify that manager is correct
    let bank: Bank = Bank::try_from_slice(&bank_info.data.borrow())?;
    if bank.manager_key != manager_info.key.to_bytes() {
        return Err(0xbeefbeef.into());
    }

    // verify that the vault is correct
    if vault_info.key.as_ref() != &bank.vault_key {
        return Err(ProgramError::InvalidArgument);
    }

    // verify that enough money is left in reserve
    let vault = spl_token::state::Account::unpack(&vault_info.data.borrow())?;
    if (vault.amount - amount) * 100 < bank.total_deposit * u64::from(bank.reserve_rate) {
        return Err(0xfeedf00d.into());
    }

    // transfer tokens to manager
    invoke_signed(
        &spl_token::instruction::transfer(
            &spl_token::ID,
            &vault_info.key,
            &dest_token_account_info.key,
            &vault_authority_info.key,
            &[],
            amount,
        )?,
        &[
            vault_info.clone(),
            dest_token_account_info.clone(),
            vault_authority_info.clone(),
        ],
        &[&[vault_info.key.as_ref(), &[bank.vault_authority_seed]]],
    )?;

    Ok(())
}
```

### analysis: Issue (command 2)

Bank manager would call invest to send the funds to a receiver. The vulnerability lies in the function invest The program would check whether the bank_manager is signed. Here's how the problem is. The program reads the address of bank_manager from the bank. Since the bank is provieded by the user, an attacker can provide a fake bank and replace the bank_manger with his own address. I simply create a new function in the program to clone a bank and replace the bank_manager. /// See struct BankInst

Documented artifact:
#### Exploit

1. Create a data account and clone a fake bank
2. Replace `manager_key` in the fake bank. Since the fake bank is created by the attacker, we can replace whatever field we want.
3. Call `invest` with the fake_bank and invest to ourself.  Note: the rest of the parameters should be the same as the token belongs to the vault and authority.

#### Mitigation

Since Solana handles data differently from Ethereum, users would have to specify the data their using and provided info in the transactions. As this breaks dependency between transactions and boosts the network efficiency, developers from the Ethereum community may have some false assumptions of program's storage. [Solend's been hacked](https://twitter.com/solendprotocol/status/1428611597941891082) for the similar issue. [Report](https://docs.google.com/document/d/1-WoQwT1QrPEX-r4N-fDamRQ50LM8DsdsOyq1iTabS3Q/edit) 

The legit bank checks the correctness of bank address in `deposit` and `withdraw`, ho

### analysis: Issue (command 3)

Bank manager would call invest to send the funds to a receiver. The vulnerability lies in the function invest The program would check whether the bank_manager is signed. Here's how the problem is. The program reads the address of bank_manager from the bank. Since the bank is provieded by the user, an attacker can provide a fake bank and replace the bank_manger with his own address. I simply create a new function in the program to clone a bank and replace the bank_manager. /// See struct BankInst

Documented artifact:
Or a more simple way is to check whether the `bank.owner == program_id` as only account's owner can modify its data. 

The flag is:

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20210904-allesctf/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20210904-allesctf/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
