# pwn d8

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D18E30381E6CC89F`
> Repository: google/google-ctf
> Original path: 2022/quals/pwn-d8/solution/solution.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2022/quals/pwn-d8/solution/solution.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** 2022
**Difficulty:** 

## Description

Solution for d8 ==================================== This year I made the pwn challenge "d8" in Google CTF 2022. d8 allows you to upload and run a piece of v8 code cache. The goal is crafting the code cache to achieve arbitrary code execution. v8 code cache is a format to serialize the v8 heap and can be deserialized back to the v8 heap. This improves the JS loading time when the same piece of code is reused. The format of v8 code cache is quite interesting. It doesn't directly serialize the v8 objects in the heap, but uses a bytecode to describe how to reconstruct those v8 objects. There is a series of blog posts by PT SWARM about how it works and it's definitely worth to read. When studying the v8 code cache, I realized there is neither the boundary check in the deserializer, nor a validator to verify if the constructed v8 objects are legal, which gives me the idea of this pwn challeng

## Concept

Solution for d8 ==================================== This year I made the pwn challenge "d8" in Google CTF 2022. d8 allows you to upload and run a piece of v8 code cache. The goal is crafting the code cache to achieve arbitrary code execution. v8 code cache is a format to serialize the v8 heap and can be deserialized back to the v8 heap. This improves the JS loading time when the same piece of code is reused. The format of v8 code cache is quite interesting. It doesn't directly serialize the v8 objects in the heap, but uses a bytecode to describe how to reconstruct those v8 objects. There is a series of blog posts by PT SWARM about how it works and it's definitely worth to read. When studying the v8 code cache, I realized there is neither the boundary check in the deserializer, nor a validator to verify if the constructed v8 objects are legal, which gives me the idea of this pwn challeng

## Objective

Reproduce the documented solution for pwn d8 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Constructing the malformed JSArray
- Constructing the malformed JSArray (command 2)
- Exploiting with the crafted JSArray

## Tools

ghidra, git

## Phases

### analysis: Constructing the malformed JSArray

To get the power of arbitrary read/write, we want to have a JSArray which has its length limit larger than its actual allocated buffer. I want to first point out a difference between the FixedArray and JSArray objects in v8. When you serialize a piece of JS code like: 1. A piece of bytecode creates the heap object FixedArray([0.1, 0.2, 0.3]) 2. A piece of Ignition bytecode (v8's JS bytecode) defines the function foo, which contains a statement CreateArrayLiteral [0], [0] The FixedArray([0.1, 0.2

```javascript
function foo() {
  return [0.1, 0.2, 0.3];
}
```

### analysis: Constructing the malformed JSArray (command 2)

To get the power of arbitrary read/write, we want to have a JSArray which has its length limit larger than its actual allocated buffer. I want to first point out a difference between the FixedArray and JSArray objects in v8. When you serialize a piece of JS code like: 1. A piece of bytecode creates the heap object FixedArray([0.1, 0.2, 0.3]) 2. A piece of Ignition bytecode (v8's JS bytecode) defines the function foo, which contains a statement CreateArrayLiteral [0], [0] The FixedArray([0.1, 0.2

Documented artifact:
struct JSArray {
  map: Map,
  properties_or_hash: Object,
  elements: Object,
  length: Number,
}

### exploitation: Exploiting with the crafted JSArray

I craft 3 JSArray in my solution. After the code cache is deserialized, they look like below in the v8 heap: These objects are in the v8 OldSpace heap and the offsets between them are stable. The JS code in the code cache then uses them to achieve code execution: 1. Put a WASM object and an ArrayBuffer object to the array z. 2. Use array x to read the address of the WASM and the ArrayBuffer object from the array z. 3. Use array x to modify the elements field of array y and point it to the addres

Documented artifact:
0x900:  Fake map object for double array
0x950:  Fake map object for object array
0x1000: x = JSArray(map=0x900, elements=0x1010, length=0x2000, type=double array)
0x1010: FixedArray(length=0x4)
0x1100: y = JSArray(map=0x900, elements=0x1110, length=0x2000, type=double array)
0x1110: FixedArray(length=0x4)
0x1200: z = JSArray(map=0x950, elements=0x1210, length=0x2000, type=object array)
0x1210: FixedArray(length=0x10)

## Source

- Repository: `google/google-ctf`
- Path: `2022/quals/pwn-d8/solution/solution.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2022/quals/pwn-d8/solution/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
