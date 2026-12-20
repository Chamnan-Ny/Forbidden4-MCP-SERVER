# LE Secure Connections writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17BEF0785EF14C69`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: challenges/misc/lesc/writeup/lesc.md
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/misc/lesc/writeup/lesc.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

Public nns ctf 2025 write-up for LE Secure Connections writeup.

## Concept

Public nns ctf 2025 write-up for LE Secure Connections writeup.

## Objective

Reproduce the documented solution for LE Secure Connections writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** 10113a0000000000000000000000eb571d87351689a7747383b5a75dfde1e1ccda4a0242d07ddbc72ea8c6ab2ed5f87ccda096551c7286ae3f67dcafe596bc434512962b0000000022884018d0a1b68eda89f4f55c58910e0000000003000000

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** 10113a0000000000000000000000e415f9c67e0ec3765266ad876bc713d5e1ccda4a0242d07ddbc72ea8c6ab2ed53c30739c1975a8b660723cbd1e965ba918b6a0f4d1dc00000000ebb06761ee146a61050f8e7098a1cb410000000004000000

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
struct bt_keys {
	uint8_t id;
	bt_addr_le_t addr;
	uint8_t state;
	uint8_t storage_start[0] __aligned(sizeof(void *));
	uint8_t enc_size;
	uint8_t flags;
	uint16_t keys;
	struct bt_ltk ltk;
	struct bt_irk irk;
#if defined(CONFIG_BT_SIGNING)
	struct bt_csrk local_csrk;
	struct bt_csrk remote_csrk;
#endif /* BT_SIGNING */
#if !defined(CONFIG_BT_SMP_SC_PAIR_ONLY)
	struct bt_ltk periph_ltk;
#endif /* CONFIG_BT_SMP_SC_PAIR_ONLY */
#if (defined(CONFIG_BT_KEYS_OVERWRITE_OLDEST))
	uint32_t aging_counter;
#endif /* CONFIG_BT_KEYS_OVERWRITE_OLDEST */
};
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
struct bt_ltk {
	uint8_t rand[8];
	uint8_t ediv[2];
	uint8_t val[16];
};

struct bt_irk {
	uint8_t val[16];
	/* Cache for `bt_keys_find_irk`. Not reliable as "current RPA"! */
	bt_addr_t rpa;
};
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
enc_size: 10
flags: 11
keys: 3a00
ltk:
    rand: 0000000000000000
    ediv: 0000
    val: e415f9c67e0ec3765266ad876bc713d5
irk:
    val: e1ccda4a0242d07ddbc72ea8c6ab2ed5
    rpa: 3c30739c1975

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `challenges/misc/lesc/writeup/lesc.md`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/misc/lesc/writeup/lesc.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
