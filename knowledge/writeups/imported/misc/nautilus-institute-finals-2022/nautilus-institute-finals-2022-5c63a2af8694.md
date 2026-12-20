# sha512

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E531D34AC76AD72`
> Repository: Nautilus-Institute/finals-2022
> Original path: NautilusRand/sha512.c
> Source: https://github.com/Nautilus-Institute/finals-2022/blob/105a488841f4a22d3eef023622a3e2521923569d/NautilusRand/sha512.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Finals 2022
**Difficulty:** 

## Description

* @file sha512.c
 * @brief SHA-512 (Secure Hash Algorithm 512)
 *
 * @section License
 *
 * SPDX-License-Identifier: GPL-2.0-or-later
 *
 * Copyright (C) 2010-2022 Oryx Embedded SARL. All rights reserved.
 *
 * This file is part of CycloneCRYPTO Open.
 *
 * This program is free software; you can redistribute it and/or
 * modify it under the terms of the GNU General Public License
 * as published by the Free Software Foundation; either version 2
 * of the License, or (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program; if not, write to the Free Software Foundatio

## Concept

* @file sha512.c
 * @brief SHA-512 (Secure Hash Algorithm 512)
 *
 * @section License
 *
 * SPDX-License-Identifier: GPL-2.0-or-later
 *
 * Copyright (C) 2010-2022 Oryx Embedded SARL. All rights reserved.
 *
 * This file is part of CycloneCRYPTO Open.
 *
 * This program is free software; you can redistribute it and/or
 * modify it under the terms of the GNU General Public License
 * as published by the Free Software Foundation; either version 2
 * of the License, or (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program; if not, write to the Free Software Foundatio

## Objective

Use the documented sha512 script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- sha512
- miscellaneous

## Tools

file

## Phases

### analysis: Review the documented script

* @file sha512.c
 * @brief SHA-512 (Secure Hash Algorithm 512)
 *
 * @section License
 *
 * SPDX-License-Identifier: GPL-2.0-or-later
 *
 * Copyright (C) 2010-2022 Oryx Embedded SARL. All rights reserved.
 *
 * This file is part of CycloneCRYPTO Open.
 *
 * This program is free software; you can redistribute it and/or
 * modify it under the terms of the GNU General Public License
 * as published by the Free Software Foundation; either version 2
 * of the License, or (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program; if not, write to the Free Software Foundatio

**Expected:** The script's inputs and assumptions match the target.

### exploitation: sha512

Run the documented sha512 script with challenge-specific values.

```c
/**
 * @file sha512.c
 * @brief SHA-512 (Secure Hash Algorithm 512)
 *
 * @section License
 *
 * SPDX-License-Identifier: GPL-2.0-or-later
 *
 * Copyright (C) 2010-2022 Oryx Embedded SARL. All rights reserved.
 *
 * This file is part of CycloneCRYPTO Open.
 *
 * This program is free software; you can redistribute it and/or
 * modify it under the terms of the GNU General Public License
 * as published by the Free Software Foundation; either version 2
 * of the License, or (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program; if not, write to the Free Software Foundation,
 * Inc., 51 Franklin Street, Fifth Floor, Boston, MA  02110-1301, USA.
 *
 * @section Description
 *
 * SHA-512 is a secure hash algorithm for computing a condensed representation
 * of an electronic message. Refer to FIPS 180-4 for more details
 *
 * @author Oryx Embedded SARL (www.oryx-embedded.com)
 * @version 2.1.4
 **/

#include "sha512.h"
#include 

#define __weak_func

#define ROR64(x, y) (((x) >> y) | ((x) > y)
#define osMemcpy(x,y,z) memcpy(x,y,z)
#define betoh64(x) __builtin_bswap64(x)
#define htobe64(x) __builtin_bswap64(x)
#define MIN(x,y) ((x) h[0] = 0x6A09E667F3BCC908;
	context->h[1] = 0xBB67AE8584CAA73B;
	context->h[2] = 0x3C6EF372FE94F82B;
	context->h[3] = 0xA54FF53A5F1D36F1;
	context->h[4] = 0x510E527FADE682D1;
	context->h[5] = 0x9B05688C2B3E6C1F;
	context->h[6] = 0x1F83D9ABFB41BD6B;
	context->h[7] = 0x5BE0CD19137E2179;

	//Number of bytes in the buffer
	context->size = 0;
	//Total length of the message
	context->totalSize = 0;
}

/**
 * @brief Update the SHA-512 context with a portion of the message being hashed
 * @param[in] context Pointer to the SHA-512 context
 * @param[in] data Pointer to the buffer being hashed
 * @param[in] length Length of the buffer
 **/

__weak_func void sha512Update(Sha512Context *context, const void *data, size_t length)
{
	size_t n;

	//Process the incoming data
	while(length > 0)
	{
		//The buffer can hold at most 128 bytes
		n = MIN(length, 128 - context->size);

		//Copy the data to the buffer
		osMemcpy(context->buffer + context->size, data, n);

		//Update the SHA-512 context
		context->size += n;
		context->totalSize += n;
		//Advance the data pointer
		data = (uint8_t *) data + n;
		//Remaining bytes to process
		length -= n;

		//Process message in 16-word blocks
		if(context->size == 128)
		{
			//Transform the 16-word block
			sha512ProcessBlock(context);
			//Empty the buffer
			context->size = 0;
		}
	}
}

/**
 * @brief Finish the SHA-512 message digest
 * @param[in] context Pointer to the SHA-512 context
 * @param[out] digest Calculated digest (optional parameter)
 **/

__weak_func void sha512Final(Sha512Context *context, uint8_t *digest)
{
	uint8_t i;
	size_t paddingSize;
	uint64_t totalSize;

	//Length of the original message (before padding)
	totalSize = context->totalSize * 8;

	//Pad the message so that its length is congruent to 112 modulo 128
	if(context->size size;
	}
	else
	{
		paddingSize = 128 + 112 - context->size;
	}

	//Append padding
	sha512Update(context, padding, paddingSize);

	//Append the length of the original message
	context->w[14] = 0;
	context->w[15] = htobe64(totalSize);

	//Calculate the message digest
	sha512ProcessBlock(context);

	//Convert from host byte order to big-endian byte order
	for(i = 0; i h[i] = htobe64(context->h[i]);
	}

	//Copy the resulting digest
	if(digest != NULL)
	{
		osMemcpy(digest, context->digest, SHA512_DIGEST_SIZE);
	}
}

/**
 * @brief Process message in 16-word blocks
 * @param[in] context Pointer to the SHA-512 context
 **/

__weak_func void sha512ProcessBlock(Sha512Context *context)
{
	uint8_t t;
	uint64_t temp1;
	uint64_t temp2;

	//Initialize the 8 working registers
	uint64_t a = context->h[0];
	uint64_t b = context->h[1];
	uint64_t c = context->h[2];
	uint64_t d = context->h[3];
	uint64_t e = context->h[4];
	uint64_t f = context->h[5];
	uint64_t g = context->h[6];
	uint64_t h = context->h[7];

	//Process message in 16-word blocks
	uint64_t *w = context->w;

	//Convert from big-endian byte order to host byte order
	for(t = 0; t = 16)
		{
			W(t) += SIGMA4(W(t + 14)) + W(t + 9) + SIGMA3(W(t + 1));
		}

		//Calculate T1 and T2
		temp1 = h + SIGMA2(e) + CH(e, f, g) + k[t] + W(t);
		temp2 = SIGMA1(a) + MAJ(a, b, c);

		//Update the working registers
		h = g;
		g = f;
		f = e;
		e = d + temp1;
		d = c;
		c = b;
		b = a;
		a = temp1 + temp2;
	}

	//Update the hash value
	context->h[0] += a;
	context->h[1] += b;
	context->h[2] += c;
	context->h[3] += d;
	context->h[4] += e;
	context->h[5] += f;
	context->h[6] += g;
	context->h[7] += h;
}

void sha512Hash(const void *data, size_t length, uint8_t *digest)
{
	Sha512Context context;

	//Initialize the SHA-512 context
	sha512Init(&context);
	//Digest the message
	sha512Update(&context, data, length);
	//Finalize the SHA-512 message digest
	sha512Final(&context, digest);

	explicit_bzero(&context, sizeof(context));
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `Nautilus-Institute/finals-2022`
- Path: `NautilusRand/sha512.c`
- Commit: `105a488841f4a22d3eef023622a3e2521923569d`
- URL: https://github.com/Nautilus-Institute/finals-2022/blob/105a488841f4a22d3eef023622a3e2521923569d/NautilusRand/sha512.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
