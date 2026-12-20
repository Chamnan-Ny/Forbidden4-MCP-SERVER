# n3&emsp;Misc, 955 points

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C3B4A0C38543B14`
> Repository: pwning/public-writeup
> Original path: codegate2023/n^3/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2023/n^3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Codegate 2023
**Difficulty:** 

## Description

Public codegate 2023 write-up for n3&emsp;Misc, 955 points.

## Concept

Public codegate 2023 write-up for n3&emsp;Misc, 955 points.

## Objective

Reproduce the documented solution for n3&emsp;Misc, 955 points and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
rounded_input = round(input) # element-wise
deltas = rounded_input - input # element-wise
net_delta = sqrt(sum(deltas ** 2))
if net_delta >= 0.001:
	fail
else:
	go to next level

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
W_1 = (weight tensor from Conv)
slice_1 = normalize(input[:, :, :, :256], 0, 1) # i.e. remap to [0, 1]

conv_top = sum(slice_1)
conv_bottom = dot(slice_1, W_1)

if abs(conv_top - conv_bottom) < 300 and 32300 < conv_top < 32500:
	go to next level
else:
	fail

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```py
W_1 = np.load("W_1.npy")
part1 = W_1
part1_img = (part1 * 255).astype(np.int8).squeeze(0).transpose(1, 2, 0)
Image.fromarray(part1_img, "RGB").save("part1.png")
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
offset_2 = (weight tensor from Add)
tgt_2 = (weight tensor from Concat)
W_2 = (weight tensor from Conv)

slice_2 = normalize(input[:, :, :, 256:448], 0, 255)

# simplified from the Mul -> Div -> Floor -> Mul -> Sub chain
remapped = ((slice_2 + offset_2) * 137) % 257

concatted = concat(remapped, tgt_2, axis=1)
if sum(conv(concatted, W_2) ** 2) < 0.001:
	go to next level
else:
	fail

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** [
	[
		[[1]],
		[[0]],
		[[0]],
		[[-1]],
		[[0]],
		[[0]]
	],
	[
		[[0]],
		[[1]],
		[[0]],
		[[0]],
		[[-1]],
		[[0]]
	],
	[
		[[0]],
		[[0]],
		[[1]],
		[[0]],
		[[0]],
		[[-1]]
	]
]

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```py
offset_2 = np.load("offset_2.npy")
tgt_2 = np.load("tgt_2.npy")

fwd = [x * 137 % 257 for x in range(257)]
bwd = [0]*257
for i in range(257):
    bwd[fwd[i]] = i

part2 = (np.vectorize(lambda x: bwd[int(x)])(tgt_2) - offset_2) % 257 / 255
part2_img = (part2 * 255).astype(np.int8).squeeze(0).transpose(1, 2, 0)
Image.fromarray(part2_img, "RGB").save("part2.png")
```

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2023/n^3/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2023/n^3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
