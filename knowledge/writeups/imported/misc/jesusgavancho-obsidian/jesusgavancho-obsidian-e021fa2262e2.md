# alles

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-906139E38B78A798`
> Repository: jesusgavancho/obsidian
> Original path: writeups/2020/alles/README.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/writeups/2020/alles/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

In this challenge we are given an APK. To know what the app does, we can install it on our phone/emulator using adb. It is a platformer in which we walk around as a dinosaur and hit bricks to change their colours. I will not focus much towards the actual game as I solved this challenge outside of the game, however you can solve it by hitting the bricks in a certain order within the game as well. We can decompile this Android app using jadx. After browsing through the source files for a while, we can see that the core game logic can be found in com.alles.platformer.MyPlatformer.java In this file there are a few important methods that I have surmised below: create(): sets up the stage for the

## Concept

In this challenge we are given an APK. To know what the app does, we can install it on our phone/emulator using adb. It is a platformer in which we walk around as a dinosaur and hit bricks to change their colours. I will not focus much towards the actual game as I solved this challenge outside of the game, however you can solve it by hitting the bricks in a certain order within the game as well. We can decompile this Android app using jadx. After browsing through the source files for a while, we can see that the core game logic can be found in com.alles.platformer.MyPlatformer.java In this file there are a few important methods that I have surmised below: create(): sets up the stage for the

## Objective

Reproduce the documented solution for alles and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- prehistoric mario
- prehistoric mario (command 2)
- prehistoric mario (command 3)

## Tools

file, jadx

## Phases

### analysis: prehistoric mario

In this challenge we are given an APK. To know what the app does, we can install it on our phone/emulator using adb. It is a platformer in which we walk around as a dinosaur and hit bricks to change their colours. I will not focus much towards the actual game as I solved this challenge outside of the game, however you can solve it by hitting the bricks in a certain order within the game as well. We can decompile this Android app using jadx. After browsing through the source files for a while, we

```bash
jadx prehistoric-mario.apk
cd prehistoric-mario/sources/com/alles/platformer
vi MyPlatformer.java
```

**Expected:** $ adb install prehistoric-mario.apk
...
$ javac brute.java
$ java brute
21 0 97 37 21 37 37 97 97 37 21

### analysis: prehistoric mario (command 2)

In this challenge we are given an APK. To know what the app does, we can install it on our phone/emulator using adb. It is a platformer in which we walk around as a dinosaur and hit bricks to change their colours. I will not focus much towards the actual game as I solved this challenge outside of the game, however you can solve it by hitting the bricks in a certain order within the game as well. We can decompile this Android app using jadx. After browsing through the source files for a while, we

```java
int intValue = ((Integer) cell2.getTile().getProperties().get("questionmarkType")).intValue();
if (intValue == 1337) {
    new Array();
    checkFlag();
} else {
    if (intValue == 0) {
        intValue = 21;
    } else if (intValue == 21) {
        intValue = 97;
    } else if (intValue == 97) {
        intValue = 37;
    } else if (intValue == 37) {
...
```

**Expected:** $ adb install prehistoric-mario.apk
...
$ javac brute.java
$ java brute
21 0 97 37 21 37 37 97 97 37 21

### analysis: prehistoric mario (command 3)

In this challenge we are given an APK. To know what the app does, we can install it on our phone/emulator using adb. It is a platformer in which we walk around as a dinosaur and hit bricks to change their colours. I will not focus much towards the actual game as I solved this challenge outside of the game, however you can solve it by hitting the bricks in a certain order within the game as well. We can decompile this Android app using jadx. After browsing through the source files for a while, we

```java
private void checkFlag() {
    MessageDigest messageDigest;
    int intValue;
    byte[] bArr = {0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0};
    TiledMapTileLayer tiledMapTileLayer = (TiledMapTileLayer) this.map.getLayers().get("questionmarks");
    int i = 0;
    int i2 = 0;
    while (i < 100) {
        int i3 = i2;
        for (int i4 = 0; i4 < 100; i4++) {
            TiledMapTileLayer.Cell cell = tiledMapTileLayer.getCell(i, i4);
            if (!(cell == null || !cell.getTile().getProperties().containsKey("questionmarkType") || (intValue = ((Integer) cell.getTile().getProperties().get("questionmarkType")).intValue()) == 1337)) {
                bArr[i3] = (byte) intValue;
                i3++;
            }
        }
        i++;
        i2 = i3;
    }
...
```

**Expected:** $ adb install prehistoric-mario.apk
...
$ javac brute.java
$ java brute
21 0 97 37 21 37 37 97 97 37 21

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `writeups/2020/alles/README.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/writeups/2020/alles/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
