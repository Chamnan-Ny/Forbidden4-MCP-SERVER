---
id: challenge-alles-45d7e8
name: alles
description: In this challenge we are given an APK. To know what the app does, we can install it on our phone/emulator using adb. It is a platformer in which we walk around as a dinosaur and hit bricks to change their colours. I will not focus much towards the actual game as I solved this challenge outside of the game, however you can solve it by hitting the bricks in a certain order within the game as well. We can decompile this Android app using jadx. After browsing through the source files for a while, we can see that the core game logic can be found in com.alles.platformer.MyPlatformer.java In this fil
category: misc
triggers: [alles, encoding, unknown]
tools: [file, jadx]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-e021fa2262e2
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# alles

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-e021fa2262e2.json` (`TECH-906139E38B78A798`)
**Source validation:** `imported`

## When to use

- alles
- encoding
- Unknown

## Steps

### 1. prehistoric mario

In this challenge we are given an APK. To know what the app does, we can install it on our phone/emulator using adb. It is a platformer in which we walk around as a dinosaur and hit bricks to change their colours. I will not focus much towards the actual game as I solved this challenge outside of the game, however you can solve it by hitting the bricks in a certain order within the game as well. We can decompile this Android app using jadx. After browsing through the source files for a while, we

```bash
jadx prehistoric-mario.apk
cd prehistoric-mario/sources/com/alles/platformer
vi MyPlatformer.java
```

**Expected:** $ adb install prehistoric-mario.apk ... $ javac brute.java $ java brute 21 0 97 37 21 37 37 97 97 37 21

### 2. prehistoric mario (command 2)

In this challenge we are given an APK. To know what the app does, we can install it on our phone/emulator using adb. It is a platformer in which we walk around as a dinosaur and hit bricks to change their colours. I will not focus much towards the actual game as I solved this challenge outside of the game, however you can solve it by hitting the bricks in a certain order within the game as well. We can decompile this Android app using jadx. After browsing through the source files for a while, we

```bash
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

**Expected:** $ adb install prehistoric-mario.apk ... $ javac brute.java $ java brute 21 0 97 37 21 37 37 97 97 37 21

### 3. prehistoric mario (command 3)

In this challenge we are given an APK. To know what the app does, we can install it on our phone/emulator using adb. It is a platformer in which we walk around as a dinosaur and hit bricks to change their colours. I will not focus much towards the actual game as I solved this challenge outside of the game, however you can solve it by hitting the bricks in a certain order within the game as well. We can decompile this Android app using jadx. After browsing through the source files for a while, we

```bash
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

**Expected:** $ adb install prehistoric-mario.apk ... $ javac brute.java $ java brute 21 0 97 37 21 37 37 97 97 37 21

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
