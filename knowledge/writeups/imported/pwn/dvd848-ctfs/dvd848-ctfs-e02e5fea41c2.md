# Yet Another Security Service+

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D4FEAA1A63A8A3C`
> Repository: Dvd848/CTFs
> Original path: 2024_BSidesTLV/Yet_Another_Security_Service+.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_BSidesTLV/Yet_Another_Security_Service+.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** 2024 BSidesTLV
**Difficulty:** 

## Description

Welcome to our new security services! You can trust us to keep your secrets safely on our online vault. Click to expand source code Contents of challenge.h: Contents of challenge.c:

## Concept

Welcome to our new security services! You can trust us to keep your secrets safely on our online vault. Click to expand source code Contents of challenge.h: Contents of challenge.c:

## Objective

Reproduce the documented solution for Yet Another Security Service+ and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, pwntools, file

## Phases

### exploitation: Solution

The attached program implements a *Secrets Service*, allowing users to store and read back secrets based on a *Secret ID*. This is the second of three challenges which share the same source code, and therefore the program contains multiple bugs. In this writeup, we'll focus on the bug that's relevant for the second challenge, and explore the other bugs in the other writeups. Quick reminder: In the previous challenge we found out that we can leak Secret IDs of existing entries by exploiting incor

```python
secret = <REDACTED_SECRET>"null")
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/bsides/Yet_Another_Security_Service+]
└─$ python3 exploit.py
[+] Opening connection to 0.cloud.chals.io on port 23242: Done
[*] Setting secret b's0' data to: b'....................................................................................................'
[*] Getting secret b's0' data
[*] Secret #s0 read back: ....................................................................................................
[*] Setting secret b's1' data to: b'....................................................................................................'
[*] Getting secret b's1' data
[*] Secret #s1 read back: ....................................................................................................
[*] Setting secret b's2' data to: b'....................................................................................................'
[*] Getting secret b's2' data
[*] Secret #s2 read back: .............................................................
...
┌──(user@kali)-[/media/sf_CTFs/bsides/Yet_Another_Security_Service+]
└─$ python3 exploit.py DEBUG
[+] Opening connection to 0.cloud.chals.io on port 23242: Done
[*] Getting secret b'null' data
[D

### exploitation: Solution (command 2)

The attached program implements a *Secrets Service*, allowing users to store and read back secrets based on a *Secret ID*. This is the second of three challenges which share the same source code, and therefore the program contains multiple bugs. In this writeup, we'll focus on the bug that's relevant for the second challenge, and explore the other bugs in the other writeups. Quick reminder: In the previous challenge we found out that we can leak Secret IDs of existing entries by exploiting incor

```c
int idx = get_secret_index_from_list(secret_id);
	int secret_len = 0;

	if (idx == ERROR)
	{
		idx = get_free_secret_index();
	}

	// copy secret_id (bytes)
	memcpy(context.secret_list[idx].secret_id, secret_id, SECRET_ID_LEN);
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/bsides/Yet_Another_Security_Service+]
└─$ python3 exploit.py
[+] Opening connection to 0.cloud.chals.io on port 23242: Done
[*] Setting secret b's0' data to: b'....................................................................................................'
[*] Getting secret b's0' data
[*] Secret #s0 read back: ....................................................................................................
[*] Setting secret b's1' data to: b'....................................................................................................'
[*] Getting secret b's1' data
[*] Secret #s1 read back: ....................................................................................................
[*] Setting secret b's2' data to: b'....................................................................................................'
[*] Getting secret b's2' data
[*] Secret #s2 read back: .............................................................
...
┌──(user@kali)-[/media/sf_CTFs/bsides/Yet_Another_Security_Service+]
└─$ python3 exploit.py DEBUG
[+] Opening connection to 0.cloud.chals.io on port 23242: Done
[*] Getting secret b'null' data
[D

### exploitation: Solution (command 3)

The attached program implements a *Secrets Service*, allowing users to store and read back secrets based on a *Secret ID*. This is the second of three challenges which share the same source code, and therefore the program contains multiple bugs. In this writeup, we'll focus on the bug that's relevant for the second challenge, and explore the other bugs in the other writeups. Quick reminder: In the previous challenge we found out that we can leak Secret IDs of existing entries by exploiting incor

```c
static int get_free_secret_index()
{
	for (int i = 0; i < MAX_SECRETS; i++)
	{
		if(context.meta_data[i].is_valid == 0)
			return i;
	}
	return ERROR;
}
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/bsides/Yet_Another_Security_Service+]
└─$ python3 exploit.py
[+] Opening connection to 0.cloud.chals.io on port 23242: Done
[*] Setting secret b's0' data to: b'....................................................................................................'
[*] Getting secret b's0' data
[*] Secret #s0 read back: ....................................................................................................
[*] Setting secret b's1' data to: b'....................................................................................................'
[*] Getting secret b's1' data
[*] Secret #s1 read back: ....................................................................................................
[*] Setting secret b's2' data to: b'....................................................................................................'
[*] Getting secret b's2' data
[*] Secret #s2 read back: .............................................................
...
┌──(user@kali)-[/media/sf_CTFs/bsides/Yet_Another_Security_Service+]
└─$ python3 exploit.py DEBUG
[+] Opening connection to 0.cloud.chals.io on port 23242: Done
[*] Getting secret b'null' data
[D

### exploitation: Solution

The attached program implements a *Secrets Service*, allowing users to store and read back secrets based on a *Secret ID*. This is the first of three challenges which share the same source code, and therefore the program contains multiple bugs. In this writeup, we'll focus on the bug that's relevant for the first challenge, and explore the other bugs in the following writeups. In our case, we will exploit a bug in the set_secret function. The function receives the secret data from the user, and

```c
// copy secret content (string)
	secret_len = strnlen((char *)secret_data, SECRET_DATA_LEN);
	memcpy((char *)context.secret_list[idx].secret_data,
		(char *)secret_data,
		secret_len);
	if (secret_len < SECRET_DATA_LEN)
		context.secret_list[idx].secret_data[secret_len] = '\0';
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/bsides/Yet_Another_Security_Service]
└─$ python3 exploit.py
[+] Opening connection to 0.cloud.chals.io on port 18734: Done
[*] Setting secret 's0' data to: ....................................................................................................
[*] Getting secret 's0' data
[*] Secret #s0 read back: ....................................................................................................
[*] Setting secret 's1' data to: ....................................................................................................
[*] Getting secret 's1' data
[*] Secret #s1 read back: ....................................................................................................
[*] Setting secret 's2' data to: ....................................................................................................
[*] Getting secret 's2' data
[*] Secret #s2 read back: .............................................................................

### exploitation: Solution (command 2)

The attached program implements a *Secrets Service*, allowing users to store and read back secrets based on a *Secret ID*. This is the first of three challenges which share the same source code, and therefore the program contains multiple bugs. In this writeup, we'll focus on the bug that's relevant for the first challenge, and explore the other bugs in the following writeups. In our case, we will exploit a bug in the set_secret function. The function receives the secret data from the user, and

```c
snprintf(res->msg, RES_MSG_LEN, "%s", context.secret_list[idx].secret_data);
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/bsides/Yet_Another_Security_Service]
└─$ python3 exploit.py
[+] Opening connection to 0.cloud.chals.io on port 18734: Done
[*] Setting secret 's0' data to: ....................................................................................................
[*] Getting secret 's0' data
[*] Secret #s0 read back: ....................................................................................................
[*] Setting secret 's1' data to: ....................................................................................................
[*] Getting secret 's1' data
[*] Secret #s1 read back: ....................................................................................................
[*] Setting secret 's2' data to: ....................................................................................................
[*] Getting secret 's2' data
[*] Secret #s2 read back: .............................................................................

### exploitation: Solution (command 3)

The attached program implements a *Secrets Service*, allowing users to store and read back secrets based on a *Secret ID*. This is the first of three challenges which share the same source code, and therefore the program contains multiple bugs. In this writeup, we'll focus on the bug that's relevant for the first challenge, and explore the other bugs in the following writeups. In our case, we will exploit a bug in the set_secret function. The function receives the secret data from the user, and

```c
struct PACKED context_t
{
	char reserved[10]; // meta meta data :) we'll maybe use that later
	struct meta meta_data[MAX_SECRETS];
	struct secret secret_list[MAX_SECRETS];
};

struct PACKED secret
{
	uint8_t secret_id[SECRET_ID_LEN];
	uint32_t reserved;
	uint8_t secret_data[SECRET_DATA_LEN];
};
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/bsides/Yet_Another_Security_Service]
└─$ python3 exploit.py
[+] Opening connection to 0.cloud.chals.io on port 18734: Done
[*] Setting secret 's0' data to: ....................................................................................................
[*] Getting secret 's0' data
[*] Secret #s0 read back: ....................................................................................................
[*] Setting secret 's1' data to: ....................................................................................................
[*] Getting secret 's1' data
[*] Secret #s1 read back: ....................................................................................................
[*] Setting secret 's2' data to: ....................................................................................................
[*] Getting secret 's2' data
[*] Secret #s2 read back: .............................................................................

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_BSidesTLV/Yet_Another_Security_Service+.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_BSidesTLV/Yet_Another_Security_Service+.md
- Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_BSidesTLV/Yet_Another_Security_Service.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
