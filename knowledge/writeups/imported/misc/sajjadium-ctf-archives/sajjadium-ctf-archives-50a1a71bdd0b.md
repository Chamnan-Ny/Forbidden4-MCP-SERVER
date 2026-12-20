# patch

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EA042658E5C34F05`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/InCTF/2019/ateles/patch/Readme.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/InCTF/2019/ateles/patch/Readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

This directory only contains the patch file. For the entire environment with the built browser/js_shell, please download the ateles_handout_large.zip file.

## Concept

This directory only contains the patch file. For the entire environment with the built browser/js_shell, please download the ateles_handout_large.zip file.

## Objective

Reproduce the documented solution for patch and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build instructions
- Build instructions (command 2)
- Build instructions (command 3)

## Tools

netcat, file, docker

## Phases

### analysis: Build instructions

Although both, the built firefox and a built non-debug js shell have been provided in ateles_handout_large.zip, here are the build suggestions in case you still want to compile your own js_shell/ browser. For building a js_shell Please run the js_shell with --no-threads and --ion-offthread-compile=off to make your exploits realiable. Even on the remote server, ion-offthread-compile is set to false and sandbox is disabled. For building the entire browser Enjoy!

```bash
# grab the code
hg clone http://hg.mozilla.org/mozilla-central spidermonkey

# move the patch file into the cloned source
mv patch.diff spidermonkey && cd spidermonkey

# apply the patch
patch -p1 < patch.dif
```

### analysis: Build instructions (command 2)

Although both, the built firefox and a built non-debug js shell have been provided in ateles_handout_large.zip, here are the build suggestions in case you still want to compile your own js_shell/ browser. For building a js_shell Please run the js_shell with --no-threads and --ion-offthread-compile=off to make your exploits realiable. Even on the remote server, ion-offthread-compile is set to false and sandbox is disabled. For building the entire browser Enjoy!

```bash
cd js/src/
cp configure.in configure && autoconf2.13
mkdir build_debug.obj && cd build_debug.obj

# Configuring a debug build.
# For non-debug, switch the `--enable-debug` with `--disable-debug`
../configure --enable-debug --enable-optimize --enable-ion

make -j4

cd dist/bin/
```

### analysis: Build instructions (command 3)

Although both, the built firefox and a built non-debug js shell have been provided in ateles_handout_large.zip, here are the build suggestions in case you still want to compile your own js_shell/ browser. For building a js_shell Please run the js_shell with --no-threads and --ion-offthread-compile=off to make your exploits realiable. Even on the remote server, ion-offthread-compile is set to false and sandbox is disabled. For building the entire browser Enjoy!

```bash
./js --no-threads --ion-offthread-compile=off
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/InCTF/2019/ateles/patch/Readme.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/InCTF/2019/ateles/patch/Readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
