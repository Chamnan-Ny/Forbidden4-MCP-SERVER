# 签到

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0626B2073315A4E7`
> Repository: USTC-Hackergame/hackergame2024-writeups
> Original path: players/WesKwong/README.md
> Source: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/WesKwong/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can also find this writeup at my blog.

## Concept

You can also find this writeup at my blog.

## Objective

Reproduce the documented solution for 签到 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Welcome! Here are all the available commands:

=========== Available Commands ===============

about awards banner bing cat cd echo email env github help ls members nvim readme repo sudo sumfetch vi whoami

==============================================

Helpful Tips:
	[tab]: trigger completion.
	[ctrl+l]/clear: clear terminal.
	Type 'sumfetch' to display summary.

Credit: Based on [Cveinnt](https://github.com/Cveinnt)'s awesome [LiveTerm](https://github.com/Cveinnt/LiveTerm).

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
PWD=<REDACTED_SECRET> ARCH=loong-arch NAME=Nebula-Dedicated-High-Performance-Workstation OS=NixOS❄️ FLAG=<REDACTED_FLAG> REQUIREMENTS=1. you must come from USTC; 2. you must be interested in security!
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```javascript
function getCorrectInputs() {
  for (var i = 0; i ');
    }
  }
  submit(state.inputs);
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```javascript
state.values = data.values;
getCorrectInputs();
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```javascript
} else if (seconds <= 0) {
	document.getElementById('dialog').style.display = 'none';
	state.allowInput = true;
	submit(state.inputs); // 在这里调用submit
	updateTimer();
}
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```javascript
// GET /execute - Run commands which are constant and obviously safe.
app.get("/execute", (req, res) => {
  const key = req.query.cmd;
  const cmd = cmds[key];
  res.setHeader("content-type", "text/plain");
  res.send(execSync(cmd).toString());
});
```

## Source

- Repository: `USTC-Hackergame/hackergame2024-writeups`
- Path: `players/WesKwong/README.md`
- Commit: `deb6fa3f906e2d0e905f5de5b12757d89f54f812`
- URL: https://github.com/USTC-Hackergame/hackergame2024-writeups/blob/deb6fa3f906e2d0e905f5de5b12757d89f54f812/players/WesKwong/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
