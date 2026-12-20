# Ticket Master Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8617B140F24EE825`
> Repository: project-sekai-ctf/sekaictf-2025
> Original path: blockchains/ticket-master/solution/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2025/blob/683dd81ae520581add40ec21c4819866e28cbde4/blockchains/ticket-master/solution/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Sekaictf 2025
**Difficulty:** 

## Description

Public sekaictf 2025 write-up for Ticket Master Writeup.

## Concept

Public sekaictf 2025 write-up for Ticket Master Writeup.

## Objective

Reproduce the documented solution for Ticket Master Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** throw_if(error::invalid_target, equal_slices_bits(recipient, account::coin_minter));

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
slice response_address = account_owner;
cell forward_payload = null();
if payload.cell_null?() {
    forward_payload = begin_cell()
        .store_op(op::message)
        .store_slice("Successfully exchanged the item")
        .store_uint(item_id, ITEM_ID_SIZE)
        .end_cell();
} else {
    slice payload = payload.begin_parse();
    response_address = payload~load_msg_addr();
    forward_payload = payload~load_ref();
}

## Source

- Repository: `project-sekai-ctf/sekaictf-2025`
- Path: `blockchains/ticket-master/solution/README.md`
- Commit: `683dd81ae520581add40ec21c4819866e28cbde4`
- URL: https://github.com/project-sekai-ctf/sekaictf-2025/blob/683dd81ae520581add40ec21c4819866e28cbde4/blockchains/ticket-master/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
