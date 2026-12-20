# Flag of Clairvoyance

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-343791699DB2D68B`
> Repository: hax1ng/DefCamp-CTF-2026
> Original path: misc/flag-of-clairvoyance/README.md
> Source: https://github.com/hax1ng/DefCamp-CTF-2026/blob/e869771548e364c54f3876143b34763f25339cdf/misc/flag-of-clairvoyance/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** DefCamp CTF 2026
**Difficulty:** 

## Description

The prompt hinted that “not all is as it seems.” The supplied browser game rendered its world in a canvas, so DOM inspection alone could not reveal hidden text.

## Concept

Reproduce the documented solution for Flag of Clairvoyance and recover the flag.

## Objective

Reproduce the documented solution for Flag of Clairvoyance and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- The short version
- First look at the game
- Watching what the canvas draws
- Watching what the canvas draws (command 2)

## Tools

strings

## Phases

### analysis: The short version

The challenge is a small pirate MMO rendered inside an HTML canvas. The flag is split into two pieces: 1. The game occasionally broadcasts this message: The waves whisper: <REDACTED_FLAG> Putting the two parts together gives: In normal English, the flag says “wallhacking is so meta”. That is a pretty good summary of the solution!

**Expected:** <REDACTED_FLAG>

### analysis: First look at the game

Opening the site presents what looks like a real multiplayer pirate game. We can choose a randomly generated pirate name, sail around, shoot other ships, collect treasure, and appear on a leaderboard. At first I looked through the page source for the usual easy wins: hidden HTML comments, JavaScript variables, API responses, and strings containing DCTF. That did not reveal the flag. The important reason is that almost the entire game is implemented in WebAssembly and drawn onto one HTML . For a

**Expected:** draw this image here
draw this rectangle there
draw this text on top

### analysis: Watching what the canvas draws

The browser exposes its text-drawing function as: JavaScript lets us replace that function with a wrapper. Our wrapper records every piece of text and then calls the real function so the game continues normally. I installed the following hook before pressing Play: This is like placing a security camera immediately before the game's paintbrush. Even if another object covers the text one millisecond later, the hook has already saved it.

```javascript
CanvasRenderingContext2D.prototype.fillText
```

### analysis: Watching what the canvas draws (command 2)

The browser exposes its text-drawing function as: JavaScript lets us replace that function with a wrapper. Our wrapper records every piece of text and then calls the real function so the game continues normally. I installed the following hook before pressing Play: This is like placing a security camera immediately before the game's paintbrush. Even if another object covers the text one millisecond later, the hook has already saved it.

```javascript
(() => {
    window.drawnText = [];

    const realFillText = CanvasRenderingContext2D.prototype.fillText;

    CanvasRenderingContext2D.prototype.fillText = function (text, x, y, ...rest) {
        const transform = this.getTransform();
        const point = transform.transformPoint(new DOMPoint(x, y));

        const entry = {
            text: String(text),
            x: point.x,
            y: point.y,
            font: this.font,
            fill: String(this.fillStyle)
        };

        window.drawnText.push(entry);

        if (entry.text.includes("DCTF") ||
            entry.text === "WALL" ||
            entry.font.includes("46px")) {
            console.log(entry);
        }

        return realFillText.call(this, text, x, y, ...rest);
    };
})();
```

### analysis: The first half

After joining a game and sailing for a little while, the hook caught this global notification: To make sure this was not a browser-rendering mistake, I also checked the underlying binary WebSocket message. Its relevant bytes were: The ASCII portion decodes exactly to: There was no closing brace and no remaining text in that packet. This was therefore only the beginning of the flag, not the entire answer.

**Expected:** The waves whisper: <REDACTED_FLAG>
...
84 01 09 22 21 54 68 65 20 77 61 76 65 73 20 77 68 69
73 70 65 72 3a 20 44 43 54 46 7b 57 34 6c 6c 68 34 63
6b 31
...
The waves whisper: <REDACTED_FLAG>

### analysis: Lying about the size of our screen

The game uses a WebSocket connection to exchange compact binary messages with the server. One of the client messages tells the server the size of our viewport. The format is: For example, a 1280 by 757 viewport is sent as: The server uses that size to decide which nearby objects should be sent to the browser. This is a normal optimization: there is no reason to send a player objects that are thousands of pixels outside their screen. However, the server trusted the dimensions supplied by the clie

```javascript
(() => {
    const RealWebSocket = window.WebSocket;

    window.WebSocket = class extends RealWebSocket {
        constructor(...args) {
            super(...args);
            window.gameSocket = this;
        }
    };
})();
```

**Expected:** 04  
...
04 00 05 f5 02

### analysis: Lying about the size of our screen (command 2)

The game uses a WebSocket connection to exchange compact binary messages with the server. One of the client messages tells the server the size of our viewport. The format is: For example, a 1280 by 757 viewport is sent as: The server uses that size to decide which nearby objects should be sent to the browser. This is a normal optimization: there is no reason to send a player objects that are thousands of pixels outside their screen. However, the server trusted the dimensions supplied by the clie

```javascript
gameSocket.send(Uint8Array.of(
    0x04,             // viewport message
    0xff, 0xff,       // width  = 65535
    0xff, 0xff        // height = 65535
));
```

**Expected:** 04  
...
04 00 05 f5 02

### analysis: The text behind the wall

Among the newly received objects were unusually large individual characters. They used this font: The characters were not sent as one convenient string. Each was its own world object with a position. I filtered the captured fillText calls, removed the duplicate shadow/glow pass, grouped characters with roughly the same Y coordinate, and sorted each group from left to right. Conceptually, the extraction looks like this: There were several decoy groups spelling: The real group was placed around wo

```javascript
const interesting = drawnText
    .filter(x => x.font.includes("900 46px"))
    .sort((a, b) => a.y - b.y || a.x - b.x);

console.table(interesting);
```

**Expected:** 900 46px ui-monospace, monospace
...
TRY HARDER!
...
N6_1s_s0_m3Ta}

### flag_recovery: Building the flag

The broadcast gave us: The hidden characters behind the wall gave us: Concatenating them without adding or removing anything produces: Reading the leetspeak makes the joke clear:

**Expected:** <REDACTED_FLAG>
...
<REDACTED_FLAG>
...
W4llh4ck1N6  -> WALLHACKING
1s           -> IS
s0           -> SO
m3Ta         -> META

### flag_recovery: Flag

Perform the documented Flag step.

**Expected:** <REDACTED_FLAG>

## Lessons Learned

- A canvas hides its contents from the normal HTML inspector, but its drawing functions can still be hooked.
- Something being invisible in the final frame does not mean it was never rendered.
- Multiplayer clients should not be trusted when they report values such as viewport size.
- When a partial flag is missing its closing brace, it may genuinely be only one piece of a larger puzzle.
- Decoys saying TRY HARDER! are annoying, but they are also a good sign that you are looking in the intended place.

## Source

- Repository: `hax1ng/DefCamp-CTF-2026`
- Path: `misc/flag-of-clairvoyance/README.md`
- Commit: `e869771548e364c54f3876143b34763f25339cdf`
- URL: https://github.com/hax1ng/DefCamp-CTF-2026/blob/e869771548e364c54f3876143b34763f25339cdf/misc/flag-of-clairvoyance/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
