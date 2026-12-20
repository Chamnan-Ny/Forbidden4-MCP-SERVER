# Cubeguessr

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0F141AFA82FF177B`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/misc/Cubeguessr/Iku-toppene/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/misc/Cubeguessr/Iku-toppene/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

In this CTF challenge, we are given a challenge link for a Geoguessr style game in Minecraft. Upon entering the game, we are met with an introductory info-message detailing how to play the game and what the goal is. The remote instance streams block-data from a real Minecraft server to our browser. The goal is to identify exactly where in the $30,0000,000 \times 30,0000,000$ block world you are. The flag is given by scoring a perfect 5000 in all five rounds, for at total of 25,000 points. The Minecraft server runs on the newest 1.21.4 version of Minecraft by default, but the server version can actually be adjusted in the game settings

## Concept

In this CTF challenge, we are given a challenge link for a Geoguessr style game in Minecraft. Upon entering the game, we are met with an introductory info-message detailing how to play the game and what the goal is. The remote instance streams block-data from a real Minecraft server to our browser. The goal is to identify exactly where in the $30,0000,000 \times 30,0000,000$ block world you are. The flag is given by scoring a perfect 5000 in all five rounds, for at total of 25,000 points. The Minecraft server runs on the newest 1.21.4 version of Minecraft by default, but the server version can actually be adjusted in the game settings

## Objective

Reproduce the documented solution for Cubeguessr and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Team: Iku-toppene 🐮
- Minecraft's randomness
- Extracting y-level 4
- Extracting y-level 4 (command 2)

## Tools

python

## Phases

### analysis: Team: Iku-toppene 🐮

Author: Zukane, jole

**Expected:** I heard normal Geoguessr has turned too easy. After all, it is the same old world every time that we all have visited before. I heard that if you get a 5k score there might also be a flag or something.

### analysis: Minecraft's randomness

Minecraft is a procedurally generated game, where the world is generated using terrain generation algorithms based on PRNG seeds. A lot of players may be familiar with Minecraft's world seed, which is used for terrain generation among other things. There exists many different methods and strategies for cracking the Minecraft world seed based on how different blocks and structures are generated. Trees, flowers, the rotation/direction of blocks, etc. However, the goal of this challenge is not to f

```java
long state = (chunkX * 341873128712L + chunkZ * 132897987541L) ^ 0x5DEECE66DL;
```

### exfiltration: Extracting y-level 4

As mentioned before, the challenge service runs a Minecraft server on the remote instance and streams block-data from the game and into our browser. The bedrock.c program works best when the 16x16 bedrock layer is for a full chunk. We can create a web-socket to connect to the instance, and parse a chunk's block data on the loadChunk event. We look at all block with y-coordinate 4 in the chunk, and check the block ID against id 7, which is Minecraft's block ID for bedrock. It is important to note

```js
import { io } from "socket.io-client";

import Vec3 from "vec3";
import createChunk from "prismarine-chunk";

const ChunkColumn = createChunk("1.12.2");

const socket = io("https://ikutoppene-REDACTED-web.ept.gg", {
  transports: ["websocket"],
});

socket.on("connect", () => {
  console.log("Connected to server");
  socket.emit("startGame", {
    viewDistance: 2,
    minecraftVersion: "1.12.2",
  });
});

socket.on("disconnect", () => {
  console.log("Disconnected from server");
});

socket.on("loadChunk", (data) => {
  const chunk_pos = new Vec3(data.x, 0, data.z);
  let ch = ChunkColumn.fromJson(data.chunk)

  const p = new Vec3(0, 4, 0) // y-level 4
  let line = "";
  for (p.z = 0; p.z < 16; p.z++) {
    for (p.x = 0; p.x < 16; p.x++) {
      let block = ch.getBlock(p);
      if (block.type != 7) {
        line += "0,";
        continue;
      }
      line += "1,";
    }
    line += "\n";
  }
  console.log(line);
});
```

### exfiltration: Extracting y-level 4 (command 2)

As mentioned before, the challenge service runs a Minecraft server on the remote instance and streams block-data from the game and into our browser. The bedrock.c program works best when the 16x16 bedrock layer is for a full chunk. We can create a web-socket to connect to the instance, and parse a chunk's block data on the loadChunk event. We look at all block with y-coordinate 4 in the chunk, and check the block ID against id 7, which is Minecraft's block ID for bedrock. It is important to note

Documented artifact:
0,1,0,0,0,0,0,0,1,1,0,0,0,0,0,0,
0,1,0,0,1,0,0,0,0,0,0,1,1,1,0,0,
0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,
0,1,1,1,0,0,0,0,0,0,0,0,1,1,0,0,
0,1,0,0,0,0,0,0,0,0,1,0,1,0,1,0,
1,1,0,0,0,0,0,0,1,0,0,0,0,1,0,1,
0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
1,0,1,0,0,0,0,0,0,0,0,1,0,0,0,1,
0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,
0,1,1,0,1,1,0,0,0,0,0,0,0,0,1,0,
0,0,0,1,0,0,1,0,0,0,0,0,0,0,0,0,
1,0,1,0,0,0,0,0,0,1,1,0,0,0,0,0,
1,1,0,0,1,0,0,0,0,0,0,0,0,1,0,0,
0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,0,
1,0,0,0,0,0,0,0,0,0,1,1,1,1,0,0,
1,1,0,0,0,0,0,0,1,0,0,0,0,0,0,0,

### analysis: Cracking the chunk coordinates

With the y-level 4 bedrock pattern parsed to an array, we can compile and run the bedrock.c program. However, there is a small problem. With a world-size of $30,0000,000 \times 30,0000,000$ blocks, there are $1.875.000 \times 1.875.000 = {target_ip}.000$ chunks to search. Running a single process on one pc will simply take too long. The bedrock.c program iterates over 1.875.000 "rings" starting from the world center, but allows specifying a start- and endpoint for the rings. We made a python s

```python
import subprocess
import argparse

def run_bedrock_parallel(n, start, end, bedrock="./bedrock"):
    procs = []

    for i in range(n):
        cmd = [bedrock, "full", str(i), str(n), str(start), str(end)]
        print("Starting:", " ".join(cmd))
        p = subprocess.Popen(cmd)
        procs.append((i, p))

    print(f"\nLaunched {n} processes. Waiting for them to finish...\n")

    for i, p in procs:
        rc = p.wait()
        print(f"{bedrock} full {i} {n} {start} {end} finished with exit code {rc}")

    print("\nAll processes completed.")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(
        description="Launch bedrock search in parallel across N shards."
    )
    ap.add_argument("N", type=int, help="number of parallel processes / shards")
    ap.add_argument("--start", type=int, default=0, help="ring start (chunks from spawn)")
    ap.add_argument("--end", type=int, default=1875000, help="ring end (chunks from spawn)")
    ap.add_argument("--bedrock", default="./bedrock", help="path to bedrock binary")
    args = ap.parse_args()

    if args.N < 1:
        raise SystemExit("Error: N must be a positive integer.")

    run_bedrock_parallel(args.N, args.start, args.end, args.bedrock)
```

### analysis: Cracking the chunk coordinates (command 2)

With the y-level 4 bedrock pattern parsed to an array, we can compile and run the bedrock.c program. However, there is a small problem. With a world-size of $30,0000,000 \times 30,0000,000$ blocks, there are $1.875.000 \times 1.875.000 = {target_ip}.000$ chunks to search. Running a single process on one pc will simply take too long. The bedrock.c program iterates over 1.875.000 "rings" starting from the world center, but allows specifying a start- and endpoint for the rings. We made a python s

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/misc/Cubeguessr/Iku-toppene/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/misc/Cubeguessr/Iku-toppene/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
