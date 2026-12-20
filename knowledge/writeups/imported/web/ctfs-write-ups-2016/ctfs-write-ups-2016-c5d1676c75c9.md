# Cyber Security Challenge 2016: Tap dat ass part 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5FA80CCB5C65578C`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Web Security/Tap-dat-ass-Part2/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Web%20Security/Tap-dat-ass-Part2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `sql_injection`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Web Security Points: 80 Challenge designer: Tom Van Goethem Description: The second part will be slightly harder. We know that one of the hard-working PhD students from the University of Leuven wanted to test the challenge. However, the idiot registered with the second flag in his nickname. Hopefully your 31337 h4x0r sk1llz are sufficient to retrieve this flag! Note: this challenge is built with some of the latest and coolest HTML features. If it does not work in your browser, try using the latest Chrome version. File Here Hint: WebSockets are so much fun! You should try it out for yourself!

## Concept

Category: Web Security Points: 80 Challenge designer: Tom Van Goethem Description: The second part will be slightly harder. We know that one of the hard-working PhD students from the University of Leuven wanted to test the challenge. However, the idiot registered with the second flag in his nickname. Hopefully your 31337 h4x0r sk1llz are sufficient to retrieve this flag! Note: this challenge is built with some of the latest and coolest HTML features. If it does not work in your browser, try using the latest Chrome version. File Here Hint: WebSockets are so much fun! You should try it out for yourself!

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: Tap dat ass part 2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

strings, file

## Phases

### analysis: Write-up

Looking at the queries that are being made, we see that there is one that sort-of stands out since it's the only one that uses a user-defined escape function (escapeStr): Looking at the escapeStr definition, we can see that it removes certain characters from the input, including quotes. This means that we can't escape the string sequence for playerId. However, since the program expects the param.difficulty to be numerical, it did not encode the value with strings. This means that we should injec

```js
connection.query('UPDATE difficulties SET difficulty = ' + escapeStr(param.difficulty) + " WHERE playerId = '" + escapeStr(param.playerId + "'"), function(err, result) {
    console.log('Updated difficulty for ' + param.playerId + ' to ' + param.difficulty);
    connection.release();
});
```

**Expected:** we see that there is one that sort-of stands out since it's the only one that uses a user-defined escape function (escapeStr): Looking at the escapeStr definition, we can see that it removes certain characters from the input, including quotes.

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Web Security/Tap-dat-ass-Part2/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Web%20Security/Tap-dat-ass-Part2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
