# baby breaking grad

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-14436BAEB9E7A10E`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Challenges/Web/baby breaking grad/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Web/baby%20breaking%20grad/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** easy

## Description

Public ctf 11 write-up for baby breaking grad.

## Concept

Public ctf 11 write-up for baby breaking grad.

## Objective

Reproduce the documented solution for baby breaking grad and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, john

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
http://{target_ip}:58093/api/calculate

req: {"name":"Jack Purvis"}
res: {"pass":"no00000o0o0pe"}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
SyntaxError: Unexpected string in JSON at position 17
    at JSON.parse ()
    at parse (/app/node_modules/body-parser/lib/types/json.js:89:19)
    at /app/node_modules/body-parser/lib/read.js:121:18
    at invokeCallback (/app/node_modules/raw-body/index.js:224:16)
    at done (/app/node_modules/raw-body/index.js:213:7)
    at IncomingMessage.onEnd (/app/node_modules/raw-body/index.js:273:7)
    at IncomingMessage.emit (events.js:327:22)
    at endReadableNT (_stream_readable.js:1221:12)
    at processTicksAndRejections (internal/process/task_queues.js:84:21)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```javascript
router.post('/api/calculate', (req, res) => {
    let student = req.body;

    if (student.name === undefined) {
        return res.send({
            error: 'Specify student name'
        })
    }

    let formula = student.formula || '[0.20 * assignment + 0.25 * exam + 0.25 * paper]';

    if (StudentHelper.isDumb(student.name) || !StudentHelper.hasPassed(student, formula)) {
        return res.send({
            'pass': 'n' + randomize('?', 10, {chars: 'o0'}) + 'pe'
        });
    }

    return res.send({
        'pass': 'Passed'
    });
});
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```javascript
const evaluate = require('static-eval');
const parse = require('esprima').parse;

module.exports = {
    isDumb(name){
        return (name.includes('Baker') || name.includes('Purvis'));
    },

    hasPassed({exam, paper, assignment}, formula) {
        let ast = parse(formula).body[0].expression;
        let weight = evaluate(ast, { exam, paper, assignment});

        return parseFloat(weight) >= parseFloat(10.5);
    }
};
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```javascript
if (StudentHelper.isDumb(student.name) || !StudentHelper.hasPassed(student, formula)) {
    return res.send({
        'pass': 'n' + randomize('?', 10, {chars: 'o0'}) + 'pe'
    });
}
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```javascript
isDumb(name){
    return (name.includes('Baker') || name.includes('Purvis'));
}
```

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Challenges/Web/baby breaking grad/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Web/baby%20breaking%20grad/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
