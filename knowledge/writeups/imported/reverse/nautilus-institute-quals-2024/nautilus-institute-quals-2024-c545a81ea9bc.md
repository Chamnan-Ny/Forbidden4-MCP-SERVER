# amib

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26F510FBAA7146F7`
> Repository: Nautilus-Institute/quals-2024
> Original path: amib/README.md
> Source: https://github.com/Nautilus-Institute/quals-2024/blob/5e15c5e1a2cb100f86c22e759536327e23af5bf8/amib/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Quals 2024
**Difficulty:** 

## Description

This challenge mimics dumb shareware registration mechanisms from early-2000s. amib implements a registration key checker. The program generates a machine code based on the "name of the motherboard" (who knows what that means). The user provides a user name. The registration key satisfies the following equation: decrypt(reg_key) == MD5(username + "|" + machinecode). The challenge will send all information to our server for verification, and once verification succeeds, the server sends down some binary code that is unencrypted. The challenge decrypts the binary code and runs it, which will extract the second flag on the stack. How about the first flag? If the user fails registration for 4096

## Concept

This challenge mimics dumb shareware registration mechanisms from early-2000s. amib implements a registration key checker. The program generates a machine code based on the "name of the motherboard" (who knows what that means). The user provides a user name. The registration key satisfies the following equation: decrypt(reg_key) == MD5(username + "|" + machinecode). The challenge will send all information to our server for verification, and once verification succeeds, the server sends down some binary code that is unencrypted. The challenge decrypts the binary code and runs it, which will extract the second flag on the stack. How about the first flag? If the user fails registration for 4096

## Objective

Reproduce the documented solution for amib and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Introducing Amib 2000: The Ultimate Text Editing Solution!

Unlock your productivity with Amib 2000, the text editor designed for enthusiasts and professionals alike!
Whether you're coding, crafting reports, or jotting down your next big idea, Amib 2000 offers unparalleled features at an unbeatable price.

Special Offer: Only $50 per User per Machine - Offer Ends 5/6!

Key Features:

    Advanced Editing Tools: Streamline your workflow with customizable syntax highlighting, text manipulation tools, and multiple document interfaces.
    User-Friendly Interface: Enjoy a clean, intuitive interface that lets you focus on your writing without the clutter.
    Compatibility and Support: Works seamlessly on all Windows platforms. Reliable support with regular updates keeps your software on the cutting edge.

Don't miss out on the efficiency and simplicity of Amib 2000.

There is an Easter egg in this new version that is just released. Try your luck and find the egg, ideally in the dark!

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
Introducing Amib 2000: The Ultimate Text Editing Solution!

Unlock your productivity with Amib 2000, the text editor designed for enthusiasts and professionals alike!
Whether you're coding, crafting reports, or jotting down your next big idea, Amib 2000 offers unparalleled features at an unbeatable price.

Special Offer: Only $50 per User per Machine - Offer Ends 5/6!

Key Features:

    Advanced Editing Tools: Streamline your workflow with customizable syntax highlighting, text manipulation tools, and multiple document interfaces.
    User-Friendly Interface: Enjoy a clean, intuitive interface that lets you focus on your writing without the clutter.
    Compatibility and Support: Works seamlessly on all Windows platforms. Reliable support with regular updates keeps your software on the cutting edge.

Don't miss out on the efficiency and simplicity of Amib 2000.
Elevate your text editing experience now for just $50 — this special pricing is only available until May 6th!

Register Amib 2000 today and experience its unique power!

## Source

- Repository: `Nautilus-Institute/quals-2024`
- Path: `amib/README.md`
- Commit: `5e15c5e1a2cb100f86c22e759536327e23af5bf8`
- URL: https://github.com/Nautilus-Institute/quals-2024/blob/5e15c5e1a2cb100f86c22e759536327e23af5bf8/amib/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
