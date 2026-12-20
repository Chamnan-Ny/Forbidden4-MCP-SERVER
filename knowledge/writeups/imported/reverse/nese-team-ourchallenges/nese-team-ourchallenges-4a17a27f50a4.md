# damnV

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43D1FBB35A2FCA0C`
> Repository: NeSE-Team/OurChallenges
> Original path: XNUCA2019Qualifier/Reverse/damnV/README.md
> Source: https://github.com/NeSE-Team/OurChallenges/blob/c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f/XNUCA2019Qualifier/Reverse/damnV/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** XNUCA 2019 Qualifier
**Difficulty:** 

## Description

这题的考点其实是kvm逆向，其他一些算法其实都是点缀，所以也没有弄很难，目的是传达一个思想 通过VMM trap可以修改vcpu的寄存器，从而更改vm的执行流 当中主要通过一个结构体储存check fragment的信息，包括输入长度，check函数，checkdata这3个数据 在vm启动后，会通过vmcall触发vm_exit，最后根据当前check fragment的数据更改rip的值跳转到不同的check函数 最后再通过hlt再次触发vm_exit，读取check函数的返回结果 4种check函数分别为crc32、fibnacci、改table的base64、xorstring mian函数上一共233轮check，每一次check结束对check fragment进行打乱，再次进行check 其实本题并不难，就是编译开了-O2看起来可能没那么方便

## Concept

这题的考点其实是kvm逆向，其他一些算法其实都是点缀，所以也没有弄很难，目的是传达一个思想 通过VMM trap可以修改vcpu的寄存器，从而更改vm的执行流 当中主要通过一个结构体储存check fragment的信息，包括输入长度，check函数，checkdata这3个数据 在vm启动后，会通过vmcall触发vm_exit，最后根据当前check fragment的数据更改rip的值跳转到不同的check函数 最后再通过hlt再次触发vm_exit，读取check函数的返回结果 4种check函数分别为crc32、fibnacci、改table的base64、xorstring mian函数上一共233轮check，每一次check结束对check fragment进行打乱，再次进行check 其实本题并不难，就是编译开了-O2看起来可能没那么方便

## Objective

Reproduce the documented solution for damnV and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- solution

## Phases

### exploitation: solution

这题的考点其实是kvm逆向，其他一些算法其实都是点缀，所以也没有弄很难，目的是传达一个思想 通过VMM trap可以修改vcpu的寄存器，从而更改vm的执行流 当中主要通过一个结构体储存check fragment的信息，包括输入长度，check函数，checkdata这3个数据 在vm启动后，会通过vmcall触发vm_exit，最后根据当前check fragment的数据更改rip的值跳转到不同的check函数 最后再通过hlt再次触发vm_exit，读取check函数的返回结果 4种check函数分别为crc32、fibnacci、改table的base64、xorstring mian函数上一共233轮check，每一次check结束对check fragment进行打乱，再次进行check 其实本题并不难，就是编译开了-O2看起来可能没那么方便

## Source

- Repository: `NeSE-Team/OurChallenges`
- Path: `XNUCA2019Qualifier/Reverse/damnV/README.md`
- Commit: `c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f`
- URL: https://github.com/NeSE-Team/OurChallenges/blob/c7c2c3b5e377fc9f9c9ac5dfefa72630d6b4307f/XNUCA2019Qualifier/Reverse/damnV/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
