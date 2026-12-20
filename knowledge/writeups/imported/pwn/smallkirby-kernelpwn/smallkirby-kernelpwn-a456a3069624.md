# Start Kernel Pwning

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-925E792600F8A870`
> Repository: smallkirby/kernelpwn
> Original path: start-kernel-pwning/README.md
> Source: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/start-kernel-pwning/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Unknown
**Difficulty:** 

## Description

This dir contains how to start kernel-pwn mainly for beginners including me.

## Concept

This dir contains how to start kernel-pwn mainly for beginners including me.

## Objective

Reproduce the documented solution for Start Kernel Pwning and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- View kernel
- View kernel (command 2)
- run kernel

## Tools

python, file

## Phases

### analysis: View kernel

I explore kernel on vscode with ms-vscode.cpptools-extension-pack + Vim + CTag + CScope + C/C++ Intellisence. For better experience, I recommend to follow below instructions: Compile your kernel. make menuconfig # or, just make defconfig make -j8 Generate compile_commands.json. Edit config for C/C++ Extensions. Config file is c_cpp_properties.json. The config file would look like below. Make sure that /arch/x86/ is your target arch. { "configurations": [ { "name": "Linux", "includePath": [ "${wo

```bash
python3 ./scripts/clang-tools/gen_compile_commands.py
```

### analysis: View kernel (command 2)

I explore kernel on vscode with ms-vscode.cpptools-extension-pack + Vim + CTag + CScope + C/C++ Intellisence. For better experience, I recommend to follow below instructions: Compile your kernel. make menuconfig # or, just make defconfig make -j8 Generate compile_commands.json. Edit config for C/C++ Extensions. Config file is c_cpp_properties.json. The config file would look like below. Make sure that /arch/x86/ is your target arch. { "configurations": [ { "name": "Linux", "includePath": [ "${wo

```bash
make clean
```

### analysis: run kernel

Sample QEMU run script is here.

Documented artifact:
qemu-system-x86_64 \
  -kernel ./bzImage \
  -initrd ./rootfs.cpio \
  -nographic \
  -monitor none \
  -cpu qemu64 \
  -append "console=ttyS0 nokaslr panic=1" \
  -no-reboot \
  -s \
  -m 256M

## Source

- Repository: `smallkirby/kernelpwn`
- Path: `start-kernel-pwning/README.md`
- Commit: `bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9`
- URL: https://github.com/smallkirby/kernelpwn/blob/bed42900b3d5ad8c2e26dff11a73a3bedca7b1f9/start-kernel-pwning/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
