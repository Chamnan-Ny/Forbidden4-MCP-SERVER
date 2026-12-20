---
id: challenge-baby-breaking-grad-38b9fd
name: baby breaking grad
description: Public ctf 11 write-up for baby breaking grad.
category: web
triggers: [baby breaking grad, general, ctf 11, baby, breaking, grad]
tools: [python, john]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-372f55ce6b15
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# baby breaking grad

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-372f55ce6b15.json` (`TECH-14436BAEB9E7A10E`)
**Source validation:** `imported`

## When to use

- baby breaking grad
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: http://{target_ip}:58093/api/calculate req: {"name":"Jack Purvis"} res: {"pass":"no00000o0o0pe"}

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: SyntaxError: Unexpected string in JSON at position 17 at JSON.parse () at parse (/app/node_modules/body-parser/lib/types/json.js:89:19) at /app/node_modules/body-parser/lib/read.js:121:18 at invokeCallback (/app/node_modules/raw-body/index.js:224:16) at done (/app/node_modules/raw-body/index.js:213:7) at IncomingMessage.onEnd (/app/node_modules/raw-body/index.js:273:7) at IncomingMessage.emit (events.js:327:22) at endReadableNT (_stream_readable.js:1221:12) at processTicksAndRejections (internal/process/task_queues.js:84:21)

### 3. Documented command 3

Run the documented command 3 and inspect its output.

```bash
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

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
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

### 5. Documented command 5

Run the documented command 5 and inspect its output.

```bash
if (StudentHelper.isDumb(student.name) || !StudentHelper.hasPassed(student, formula)) {
    return res.send({
        'pass': 'n' + randomize('?', 10, {chars: 'o0'}) + 'pe'
    });
}
```

### 6. Documented command 6

Run the documented command 6 and inspect its output.

```bash
isDumb(name){
    return (name.includes('Baker') || name.includes('Purvis'));
}
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
