# Blockade

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-429AA711F2D7D387`
> Repository: justcatthefish/ctf-writeups
> Original path: 2023-04-14-PlaidCTF2023/web_blockade/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/web_blockade/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2023 04 14 PlaidCTF 2023
**Difficulty:** 

## Description

I have started by opening the project in Codium (fork of Visual Studio Code) and started analysing the server code. The game seems to have been written rather well, although there are some design choices that I consider really weird. Such as storing the game state in a database. Web challenge, I guess? Thanks to the use of a rather-up-to-date version of a data validation library, as well as widespread usage of immutable types, it allows us to eliminate a lot of places that could contain bugs (and made keeping track of places that change state much easier). Some of the state is also stored outside of the database, which is a bit of a red flag. In particular the round number. If we managed to

## Concept

I have started by opening the project in Codium (fork of Visual Studio Code) and started analysing the server code. The game seems to have been written rather well, although there are some design choices that I consider really weird. Such as storing the game state in a database. Web challenge, I guess? Thanks to the use of a rather-up-to-date version of a data validation library, as well as widespread usage of immutable types, it allows us to eliminate a lot of places that could contain bugs (and made keeping track of places that change state much easier). Some of the state is also stored outside of the database, which is a bit of a red flag. In particular the round number. If we managed to

## Objective

Reproduce the documented solution for Blockade and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reading the code
- Getting closer
- Getting closer (command 2)
- Modifying the communication

## Tools

file

## Phases

### analysis: Reading the code

I have started by opening the project in Codium (fork of Visual Studio Code) and started analysing the server code. The game seems to have been written rather well, although there are some design choices that I consider really weird. Such as storing the game state in a database. Web challenge, I guess? Thanks to the use of a rather-up-to-date version of a data validation library, as well as widespread usage of immutable types, it allows us to eliminate a lot of places that could contain bugs (an

Documented artifact:
Sloop:   HP 10,  HPRegen 6,  RamDmg 5,  CannonDmg 10
Brig:    HP 90,  HPRegen 8,  RamDmg 10, CannonDmg 15
Galleon: HP 120, HPRegen 10, RamDmg 20, CannonDmg 20
Frigate: HP 150, HPRegen 12, RamDmg 20, CannonDmg 20

### analysis: Getting closer

The code handling the round logic looks very sane (with the exception of it using a database). The objects are used carefully, the AI never makes moves at the same time as the player. Seems the code is perfect and there are no bugs. But this can't be the case! Assuming that the objects provided by the client are fully validated against the schemas (which they seem to be), and there is no way to undo rounds (there also seems to be impossible), this means the update logic itself must be flawed som

Documented artifact:
try {
		moveOutcomes = await dataSource.transaction(async (tx) => {
			const ships = await tx.findBy(Ship, { factionId, sunk: false });
			const shipsMap = Map(ships.map((ship) => [ship.id, ship]));
			const shipsWithMoves = shipsMap.map((ship): [Ship, Move] => [ship, moves.get(ship.id) ?? {}]);
			return await asyncBindMap(shipsWithMoves, async ([ship, move]) => (
				executeMove(tx, ship, move)
			));
		});
	} catch (e) {
		// player attempted something invalid, replace all of their moves with empty moves
		moveOutcomes = await dataSource.transaction(async (tx) => {
			const ships = await tx.findBy(Ship, { factionId, sunk: false });
			const shipsMap = Map(ships.map((ship) => [ship.id, ship]));
			return await asyncBindMap(shipsMap, async (ship) => (
				executeMove(tx, ship, {})
			));
		});
	}

### analysis: Getting closer (command 2)

The code handling the round logic looks very sane (with the exception of it using a database). The objects are used carefully, the AI never makes moves at the same time as the player. Seems the code is perfect and there are no bugs. But this can't be the case! Assuming that the objects provided by the client are fully validated against the schemas (which they seem to be), and there is no way to undo rounds (there also seems to be impossible), this means the update logic itself must be flawed som

```bash
export async function asyncBindMap(
	map: Map,
	fn: (value: V1, key: K) => Promise
): Promise> {
	const entries = map.entrySeq().toArray();
	const newEntries = await Promise.all(
		entries.map(async ([key, value]): Promise => {
			const newValue = await fn(value, key);
			return [key, newValue];
		})
	);
	return Map(newEntries);
}
```

### analysis: Modifying the communication

There are several ways to cause the revert. The first one is shooting a cannonball when a ship has none. This is not normally possible to do with the normal client, as it will just not let do this. This can be accompolished in two ways, either by editing the client code and then recompiling it, or by taking over the web socket instance in the existing client. I decided to go for the second way. I edited the index.html file, in order to add a tag that exposes the WebSocket to the Chrome console:

```js
const sockets = [];
const nativeWebSocket = window.WebSocket;
window.WebSocket = function(...args){
    const socket = new nativeWebSocket(...args);
    sockets.push(socket);
    return socket;
};
window.sockets=sockets;
```

**Expected:** shows that a bug related to rollback probably exists.

### analysis: Modifying the communication (command 2)

There are several ways to cause the revert. The first one is shooting a cannonball when a ship has none. This is not normally possible to do with the normal client, as it will just not let do this. This can be accompolished in two ways, either by editing the client code and then recompiling it, or by taking over the web socket instance in the existing client. I decided to go for the second way. I edited the index.html file, in order to add a tag that exposes the WebSocket to the Chrome console:

```js
sockets[sockets.length-1].send('42["setMoves",{"id":2,"moves":[{"token":"Forward","fire":{"left":true}},{"token":"Forward","fire":{"left":true}},{"token":"Forward","fire":{"left":true}},{"token":"Forward","fire":{"left":true}}]}]')
```

**Expected:** shows that a bug related to rollback probably exists.

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2023-04-14-PlaidCTF2023/web_blockade/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2023-04-14-PlaidCTF2023/web_blockade/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
