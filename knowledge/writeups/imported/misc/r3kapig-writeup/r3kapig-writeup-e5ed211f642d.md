# BroadcastTest

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C9A79782EF80E011`
> Repository: r3kapig/writeup
> Original path: 20200507-De1taCTF-BroadcastTest/README.md
> Source: https://github.com/r3kapig/writeup/blob/619a9df412a98292627d4be46010065fe09f50b5/20200507-De1taCTF-BroadcastTest/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 20200507 De 1 TaCTF BroadcastTest
**Difficulty:** 

## Description

We reverse the apk and find out that we only have 4 classes: MainActivity$Message, Receiver1-3. and MainActivity$Message implement from Parcelable class. Receiver1 is exported. It receive global broadcast and send the bundle to Receiver2. Receiver2 and Recevier3 isn't exported, so they can only receive broadcasts from this apk. The procedure is 1. Receiver1 receive the data from broadcast, and decode it by base64, then marshall it to a bundle, and send it as a broadcast to Receiver2. 2. Receiver2 check the "command", assert value != 'getflag', then send it to Receiver3. 3. Receiver3 check the "command", assert value == 'getflag. I search the parcel and bundle then find this article and CVE-2

## Concept

We reverse the apk and find out that we only have 4 classes: MainActivity$Message, Receiver1-3. and MainActivity$Message implement from Parcelable class. Receiver1 is exported. It receive global broadcast and send the bundle to Receiver2. Receiver2 and Recevier3 isn't exported, so they can only receive broadcasts from this apk. The procedure is 1. Receiver1 receive the data from broadcast, and decode it by base64, then marshall it to a bundle, and send it as a broadcast to Receiver2. 2. Receiver2 check the "command", assert value != 'getflag', then send it to Receiver3. 3. Receiver3 check the "command", assert value == 'getflag. I search the parcel and bundle then find this article and CVE-2

## Objective

Reproduce the documented solution for BroadcastTest and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- theory
- theory (command 2)
- theory (command 3)

## Phases

### analysis: theory

Android can marshal an object by implementing from Parceable. The class must implement writeToParcel and readFromParcel method to describe how to marshal and unmarshal. Parcelable object needs to be taken by Bundle, which is a hashmap. Bundle can be put key-value by PutExtra(key, value). The type of value can be int, Boolean, String or Parcelable object etc. // Keep in sync with frameworks/native/include/private/binder/ParcelValTypes.h. private static final int VAL_NULL = -1; private static fina

Documented artifact:

`writeString`will put '\0' to the end of string. 
PAD_SIZE will make the length of unit be the multipiles of 4.

### Exploit
`MainActivity$Message` is a class implementing from `Parceable`.
There are two type-difference:
1.

**Expected:** It will write len of total, magic number, and key-value pairs. 
From `BaseBundle.writeToParcelInner`:
...
`pacel.writeArrayMapInternal` will write the number of hashmap, then key and value.
...
`writeValue` will write the type and value. If the type is Parceable, writing will call `writeParcelable` method, which call `writeToParcel` in `Parcelable` object.
...
We can use this code to get the bytes from marshal.
...
2.
...
### Other
I use this payload1 in match:
...
For validating my suppose, I use payload3:
...
So I think the value of hash is important to pwn the vulnerability.
The value of hash of key is `-1841832101`, so we just need to find a key with lower hash.
...
[This](./gen_payload.zip) is a project of AndroidStudio which can generate the exploit payload.

### analysis: theory (command 2)

Android can marshal an object by implementing from Parceable. The class must implement writeToParcel and readFromParcel method to describe how to marshal and unmarshal. Parcelable object needs to be taken by Bundle, which is a hashmap. Bundle can be put key-value by PutExtra(key, value). The type of value can be int, Boolean, String or Parcelable object etc. // Keep in sync with frameworks/native/include/private/binder/ParcelValTypes.h. private static final int VAL_NULL = -1; private static fina

Documented artifact:
Through test I found that the first type-difference which in byte and int will not create influence, because of PAD_SIZE.
So the second type-difference will cover 4 bytes after `Message` object every times `readFromParcel` and `writeToParcel`.

The intent of this challenge is to hide a key-value pair `'command'='getflag'`, and expose it when it reads again.

The order of bundle is 'length of key, content of key, type of value, length of value, content of value'.

It means that the writing will cover `length of key` and make the first 4 bytes of origin `content of key` the new `length of key`.

So we can construct this payload:

|Message|len_key|content_key|type_value|len_value|content_value|
|--|--|--|--|--|--|
|pad|15 00 00 00|07 00 00 00 "command" 00 00 00 00 00 00 07 00 00 00 "getflag" 00 00| 00 00 00 00|03 00 00 00| "pad" |
|pad 15 00 00 00|07 00 00 00| "command" 00 00|00 00 00 00|07 00 00 00|"getflag" 00 00|

The format of string is UTF-16, two bytes every c

**Expected:** It will write len of total, magic number, and key-value pairs. 
From `BaseBundle.writeToParcelInner`:
...
`pacel.writeArrayMapInternal` will write the number of hashmap, then key and value.
...
`writeValue` will write the type and value. If the type is Parceable, writing will call `writeParcelable` method, which call `writeToParcel` in `Parcelable` object.
...
We can use this code to get the bytes from marshal.
...
2.
...
### Other
I use this payload1 in match:
...
For validating my suppose, I use payload3:
...
So I think the value of hash is important to pwn the vulnerability.
The value of hash of key is `-1841832101`, so we just need to find a key with lower hash.
...
[This](./gen_payload.zip) is a project of AndroidStudio which can generate the exploit payload.

### analysis: theory (command 3)

Android can marshal an object by implementing from Parceable. The class must implement writeToParcel and readFromParcel method to describe how to marshal and unmarshal. Parcelable object needs to be taken by Bundle, which is a hashmap. Bundle can be put key-value by PutExtra(key, value). The type of value can be int, Boolean, String or Parcelable object etc. // Keep in sync with frameworks/native/include/private/binder/ParcelValTypes.h. private static final int VAL_NULL = -1; private static fina

Documented artifact:
But marshaling shows that fake_key contains 3 zero char after 'getflag'. It costs 6 bytes.
I search it and find that `writeString` method will put '\0' to the end of string, then pad size.

But if I remove the zero, `writeString("\7\0command\0\0\0\7\0getflag")`, the end zero will be at the end. It costs 44 bytes without padding.
The structure is 

|Message|len_key|content_key|type_value|len_value|content_value|len_key2|content_key2|type_value2|len_value2|content_value2|
|--|--|--|--|--|--|--|--|--|--|--|
|pad|15 00 00 00|07 00 00 00 "command" 00 00 00 00 00 00 07 00 00 00 "getflag" 00 00| 00 00 00 00|01 00 00 00| "1" | 07 00 00 00 | "command" | 00 00 00 00| 00 00 00 00 | null|
|pad 15 00 00 00|07 00 00 00| "command" 00 00|00 00 00 00|07 00 00 00|"getflag" 00 00 | 00 00 00 00 | 01 00 00 00 | "1" | 07 00 00 00 | "command"|

We can find the `type_value2` is error.
So we need to construct `fake_value1=""`.

|Message|len_key|content_key|type_value|len_value|content_va

**Expected:** It will write len of total, magic number, and key-value pairs. 
From `BaseBundle.writeToParcelInner`:
...
`pacel.writeArrayMapInternal` will write the number of hashmap, then key and value.
...
`writeValue` will write the type and value. If the type is Parceable, writing will call `writeParcelable` method, which call `writeToParcel` in `Parcelable` object.
...
We can use this code to get the bytes from marshal.
...
2.
...
### Other
I use this payload1 in match:
...
For validating my suppose, I use payload3:
...
So I think the value of hash is important to pwn the vulnerability.
The value of hash of key is `-1841832101`, so we just need to find a key with lower hash.
...
[This](./gen_payload.zip) is a project of AndroidStudio which can generate the exploit payload.

## Source

- Repository: `r3kapig/writeup`
- Path: `20200507-De1taCTF-BroadcastTest/README.md`
- Commit: `619a9df412a98292627d4be46010065fe09f50b5`
- URL: https://github.com/r3kapig/writeup/blob/619a9df412a98292627d4be46010065fe09f50b5/20200507-De1taCTF-BroadcastTest/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
