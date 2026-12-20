# Breach The Syntax

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-72B349F865A73349`
> Repository: PWrWhiteHats/BtS-2026-Writeups
> Original path: misc/BreachTheSyntax/solution/README.md
> Source: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/misc/BreachTheSyntax/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Po kilku promptach albo jednej zarwanej nocy, możliwym jest otrzymanie skryptu, który po wklejeniu do konsoli automatycznie przechodzi grę (zwykle). Przykładowy skrypt:

## Concept

Po kilku promptach albo jednej zarwanej nocy, możliwym jest otrzymanie skryptu, który po wklejeniu do konsoli automatycznie przechodzi grę (zwykle). Przykładowy skrypt:

## Objective

Reproduce the documented solution for Breach The Syntax and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Klucz
- a) Autosolver
- 1. The key

## Tools

cyberchef, git

## Phases

### analysis: 1. Klucz

Kod źródłowy strony zawiera

```javascript
const _p1_d = [98, 108, 52, 99, 107].map(c => String.fromCharCode(c)).join('');
const _p2_d = "w4ll";
```

### exploitation: a) Autosolver

Po kilku promptach albo jednej zarwanej nocy, możliwym jest otrzymanie skryptu, który po wklejeniu do konsoli automatycznie przechodzi grę (zwykle). Przykładowy skrypt:

```javascript
(async function runAutosolver() {
    console.log("[Autosolver] Initializing...");

    const sleep = (ms) => new Promise(resolve => setTimeout(resolve, ms));

    const apiCall = async (action, payload = {}, retries = 3) => {
        for(let i = 0; i  (p.getAttribute('d') || '').replace(/[^a-zA-Z]/g, ''))
                        .join('-');
        } catch (e) {
            return "ERROR";
        }
    }

    function parseBoard(html) {
        const doc = new DOMParser().parseFromString(html, 'text/html');
        return Array.from(doc.querySelectorAll('.cell')).map((el) => {
            const bg = el.style.backgroundImage || window.getComputedStyle(el).backgroundImage;
            const orderVal = el.style.order || el.style.getPropertyValue('order');
            const trueIndex = orderVal ? parseInt(orderVal, 10) : 0;
            return { 
                id: el.getAttribute('data-key'), 
                val: getShapeSignature(bg), 
                row: Math.floor(trueIndex / 6), 
                col: trueIndex % 6, 
                active: el.classList.contains('active') 
            };
        });
    }

    function parseSequence(html) {
        const doc = new DOMParser().parseFromString(html, 'text/html');
        return Array.from(doc.body.children).map(el => getShapeSignature(el.style.backgroundImage));
    }

    function parseBuffer(html) {
        const doc = new DOMParser().parseFromString(html, 'text/html');
        return doc.body.children.length || 5; 
    }

    function findPath(board, sequence, maxMoves, isRowInit) {
        let bestPath = null;
        let startCells = board.filter(c => c.active);
        if (startCells.length === 0) startCells = board.filter(c => isRowInit ? c.row === 0 : c.col === 0);

        function dfs(currentCell, visited, pathValues, pathIds, nextIsRow) {
            if (bestPath) return;

            let seqFound = false;
            for (let i = 0; i = maxMoves) return;

            let nextCells = board.filter(c => !visited.has(c.id) && (nextIsRow ? c.row === currentCell.row : c.col === currentCell.col));
            for (let next of nextCells) {
                visited.add(next.id);
                pathValues.push(next.val);
                pathIds.push(next.id);
                dfs(next, visited, pathValues, pathIds, !nextIsRow);
                pathIds.pop();
                pathValues.pop();
                visited.delete(next.id);
            }
        }

        for (let start of startCells) {
            dfs(start, new Set([start.id]), [start.val], [start.id], !isRowInit);
            if (bestPath) return bestPath;
        }
        return null;
    }

    let currentStage = 1;

    while (currentStage <= 3) {
        console.log(`[Autosolver] Starting stage ${currentStage}`);
        let data = await apiCall('init', { stage: currentStage });

        if (data.status === 'fail') {
            console.error("[Autosolver] Initialization failed. Retrying...");
            await sleep(1000);
            continue;
        }

        const board = parseBoard(data.board_html);
        const sequence = parseSequence(data.sequence_html);
        const maxMoves = parseBuffer(data.buffer_html);

        let path = findPath(board, sequence, maxMoves, data.isRow);

        if (!path) {
            console.warn(`[Autosolver] No path found. Restarting stage...`);
            await sleep(500);
            continue;
        }

        console.log(`[Autosolver] Path found (${path.length} moves). Executing...`);

        let stageSuccess = false;
        let token = <REDACTED_SECRET>;

        for (let i = 0; i < path.length; i++) {
            await sleep(150 + Math.floor(M
```

### analysis: 1. The key

Web source code contains

```javascript
const _p1_d = [98, 108, 52, 99, 107].map(c => String.fromCharCode(c)).join('');
const _p2_d = "w4ll";
```

## Source

- Repository: `PWrWhiteHats/BtS-2026-Writeups`
- Path: `misc/BreachTheSyntax/solution/README.md`
- Commit: `64019cc2850bad31610780ce87689b74d3dc3977`
- URL: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/misc/BreachTheSyntax/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
