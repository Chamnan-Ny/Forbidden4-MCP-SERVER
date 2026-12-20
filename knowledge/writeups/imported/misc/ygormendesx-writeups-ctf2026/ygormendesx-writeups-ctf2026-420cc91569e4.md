# VISUALIZE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8BF14217601635FA`
> Repository: ygormendesx/Writeups-CTF2026
> Original path: L3m0nCTF/MISC/VISUALIZE.md
> Source: https://github.com/ygormendesx/Writeups-CTF2026/blob/609209c88ca1ea9d714d3062e4ea802796e338b8/L3m0nCTF/MISC/VISUALIZE.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** L 3 M 0 NCTF
**Difficulty:** 

## Description

This was the fourth episode of *The Mentalist*, a connected series of Misc challenges built around a cold-case investigation and evidence from the California Bureau of Investigation (CBI). Unlike standalone CTF tasks, the episodes depended on one another: solving an earlier case supplied evidence and credentials needed to advance to the next. That continuity was one of the surprises of L3m0nCTF 2026 for me, and it made the investigation more engaging. Each answer opened another part of the story instead of simply ending a challenge. In Episode 3, I had identified Miriam Tessaro as the person who altered NB2_P04.TIF and recovered the Integrity Unit's reference. Those findings were not background details: they were the credentials required to begin Episode 4. Visualize then asked me to find out who had instructed her, and what word she had been told to give at the door. The supplied Visual

## Concept

This was the fourth episode of *The Mentalist*, a connected series of Misc challenges built around a cold-case investigation and evidence from the California Bureau of Investigation (CBI). Unlike standalone CTF tasks, the episodes depended on one another: solving an earlier case supplied evidence and credentials needed to advance to the next. That continuity was one of the surprises of L3m0nCTF 2026 for me, and it made the investigation more engaging. Each answer opened another part of the story instead of simply ending a challenge. In Episode 3, I had identified Miriam Tessaro as the person who altered NB2_P04.TIF and recovered the Integrity Unit's reference. Those findings were not background details: they were the credentials required to begin Episode 4. Visualize then asked me to find out who had instructed her, and what word she had been told to give at the door. The supplied Visual

## Objective

Reproduce the documented solution for VISUALIZE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Opening the Professional Standards record
- Following Miriam's mail
- Examining the newsletter
- Recovering the hidden instructions

## Tools

python, strings, file

## Phases

### analysis: Opening the Professional Standards record

The archive contained exactly two files: The first sealed record required two credentials recovered by solving the preceding challenge, Episode 3: Chain of Custody. I had obtained both during that investigation, so I could use them here without guessing or attacking the seal: I used the provided release program, rather than attempting to attack its encryption: The released contents were: The release mechanism matters to the challenge. unseal.py normalizes the two supplied strings, combines them

```bash
python3 unseal.py PS-2026-1182.sealed \
  --seal 7667c0fdbaa8583479e71b5c32b50713 \
  --name 'MIRIAM TESSARO' \
  --out released
```

**Expected:** Visualize.zip
├── unseal.py
└── PS-2026-1182.sealed
...
Integrity finding reference: 7667c0fdbaa8583479e71b5c32b50713
Person named in finding:   MIRIAM TESSARO
...
released/
├── ps_response.txt
├── tessaro_mail_outside.csv
├── circular_71.pdf
└── referral.sealed

### analysis: Following Miriam's mail

The Professional Standards reply identified Miriam as a former Records employee, later in the Imaging Section, and explained that her Bureau mailbox had been searched for non-Bureau correspondence. The decisive entry in tessaro_mail_outside.csv was: The reply called the attachment *The Circular*, Summer 2014, number 71. It also noted that on 11 August 2014, Miriam asked the sender to write to her home address instead. This placed the newsletter shortly before the 2 August 2014 alteration establi

**Expected:** 2014-07-21 06:15,IN,The Circular (external),
The Circular -- Summer 2014,circular_71.pdf,yes

### analysis: Examining the newsletter

The public pages of circular_71.pdf offered useful context that could also lead to the wrong conclusion. The founder, Simon Aldridge, said that Greta Lindqvist had been Director of the Valley Rooms for five years and that members should answer to her. Page 2 listed people responsible for the organization's activities, including: Greta was an obvious candidate, but a public organizational hierarchy was not proof of whom Miriam answered to privately. That distinction was essential to avoiding the

**Expected:** Greta Lindqvist: Director of the Valley Rooms
Judith Cairns: Guide; kept the Lodi Rooms (1998–2007)
                 and the September Quiet Room at the Ridge House
...
42 65 23 75 75 261 149 76 66 32 34 35 21 91 43 58 ...

### exploitation: Recovering the hidden instructions

I extracted the numbered lines from the final two PDF pages and treated each distinct number as a substitution symbol. Instead of assuming number % 26 or a fixed alphabet offset, I built an English-language scoring model. The search used simulated annealing, with assignments scored against character n-gram frequencies and adjusted for expected English letter/space frequencies. I used the readable newsletter pages as part of the language material and inspected the highest-scoring plaintext candid

**Expected:** ... WORD AT DOOR ... EAGLE RUBY ...
... SAY IT AGAIN ... EAGLE RUBY ...

### analysis: Opening the referral

The ps_response.txt instructions for referral.sealed specifically requested: I supplied the recovered pair: The authentication succeeded and released referral.txt. The first lines of the document confirmed the interpretation: This is the challenge's final evidence: the confidential referral names Judith directly and records the door word. Its reference is what must be wrapped in L3m0n{...}.

```bash
python3 unseal.py released/referral.sealed \
  --seal 'EAGLE RUBY' \
  --name 'JUDITH CAIRNS' \
  --out referral
```

**Expected:** The word she was told to give at the door
Name of the person she answered to, as the circular prints it
...
Referral PS-2026-1190

Person      JUDITH CAIRNS, of Visualize (the Valley Rooms). A Guide.
Door word   EAGLE RUBY, as the inner pages gave it to Tessaro.

Referral reference   3c43df8c1215bb123c1a2bdf7e5512bb

### exploitation: Complete exploit

The final reproduction is intentionally focused on the authenticated evidence-release chain. Once the investigation established the correct door word and name, the supplied unseal.py was enough to unlock the referral and recover its reference. A separate exploit framework was not necessary. The script below starts from the original Visualize.zip and replays both release stages. It uses the word and name already recovered during the investigation; it does not perform the homophonic-substitution s

```python
#!/usr/bin/env python3
"""Reproduce the Visualize / The Mentalist Episode 4 release chain."""
from pathlib import Path
from tempfile import TemporaryDirectory
import importlib.util
import re
import zipfile

ARCHIVE = Path(__file__).resolve().parent / "Visualize.zip"
EPISODE3_REF = "7667c0fdbaa8583479e71b5c32b50713"
EPISODE3_NAME = "MIRIAM TESSARO"
DOOR_WORD = "EAGLE RUBY"
GUIDE_NAME = "JUDITH CAIRNS"

def load_release_tool(path):
    spec = importlib.util.spec_from_file_location("cbi_unseal", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def main():
    if not ARCHIVE.is_file():
        raise SystemExit("Place Visualize.zip next to exploit.py")

    with TemporaryDirectory(prefix="visualize_") as temp:
        work = Path(temp)
        with zipfile.ZipFile(ARCHIVE) as archive:
            archive.extract("unseal.py", work)
            archive.extract("PS-2026-1182.sealed", work)

        unseal = load_release_tool(work / "unseal.py")
        first = work / "released"
        second = work / "referral"

        paths = unseal.release(
            (work / "PS-2026-1182.sealed").read_bytes(),
            EPISODE3_REF, EPISODE3_NAME, str(first),
        )
        names = {Path(path).name for path in paths}
        assert {"ps_response.txt", "tessaro_mail_outside.csv",
                "circular_71.pdf", "referral.sealed"} <= names
        print("[PROFESSIONAL STANDARDS] OPENED")
        print("[NEWSLETTER] circular_71.pdf")

        response = (first / "ps_response.txt").read_text()
        assert "MIRIAM TESSARO" in response
        assert "circular_71.pdf" in response

        paths = unseal.release(
            (first / "referral.sealed").read_bytes(),
            DOOR_WORD, GUIDE_NAME, str(second),
        )
        assert any(Path(path).name == "referral.txt" for path in paths)
        print("[REFERRAL] OPENED")

        report = (second / "referral.txt").read_text()
        assert "JUDITH CAIRNS" in report
        assert "EAGLE RUBY" in report
        match = re.search(r"Referral reference\s+([0-9a-f]{32})", report)
        if not match:
            raise RuntimeError("Referral reference not found")

        print("[DOOR WORD]", DOOR_WORD)
        print("[PERSON]", GUIDE_NAME)
        print("[REFERENCE]", match.group(1))
        print("[FLAG]", f"<REDACTED_FLAG>}}")

if __name__ == "__main__":
    main()
```

**Expected:** [PROFESSIONAL STANDARDS] OPENED
[NEWSLETTER] circular_71.pdf
[REFERRAL] OPENED
[DOOR WORD] EAGLE RUBY
[PERSON] JUDITH CAIRNS
[REFERENCE] 3c43df8c1215bb123c1a2bdf7e5512bb
[FLAG] <REDACTED_FLAG>

## Source

- Repository: `ygormendesx/Writeups-CTF2026`
- Path: `L3m0nCTF/MISC/VISUALIZE.md`
- Commit: `609209c88ca1ea9d714d3062e4ea802796e338b8`
- URL: https://github.com/ygormendesx/Writeups-CTF2026/blob/609209c88ca1ea9d714d3062e4ea802796e338b8/L3m0nCTF/MISC/VISUALIZE.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
