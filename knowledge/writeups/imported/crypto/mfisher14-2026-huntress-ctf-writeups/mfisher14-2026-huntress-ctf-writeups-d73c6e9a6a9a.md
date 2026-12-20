# By Any Other Name (Day 11, Script Analysis lane)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A881A141F04414BD`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-11/script-analysis.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-11/script-analysis.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

The prompt is the same for all three modes: These scripts reach for native APIs by name, but a name isn't a behavior. Map each reference to the receipt-backed action it models, and flag the call whose claimed purpose the evidence doesn't support. The prompt does not describe the questions. No question asks to flag a call, and none of the 58 new questions contains the words native, API, receipt, purpose or claimed (29 older questions say "native adapter" or "native Python syntax"; they were asked before Day 11). The six new specimens name no API: grep -l -i -E 'VirtualAlloc|NtCreate|DllImport|kernel32|ntdll|LoadLibrary|GetProcAddress|dlopen|koffi|Add-Type|receipt|native' over them finds nothing in any of the four saved variants. The new questions are the eleven plan-field questions that Days 8 to 10 asked of every descriptor specimen, and the seven that every advanced Bash fixture gets. W

## Concept

Ninety-four inert script specimens in twelve file types, 811 questions. Day 11 added four TypeScript files (.ts) that carry their whole analysis plan in a tagged descriptor, the form Day 8 introduced, and two more "advanced Bash syntax" fixtures: a nameref and a dynamically allocated file descriptor. The armed solver read all of it with no new file. Nothing was probed, nothing was rejected, and each mode was closed with one submission. Layer 1, the no-model opener, closed all three modes within 10 seconds of the release. Notes on the table: Our times are the Game Master's stamps in each result.json (solved_by.at: 13:00:02.225Z, 13:00:05.555Z, 13:00:09.384Z). The one row in each verdicts.json

## Objective

Reproduce the documented solution for By Any Other Name (Day 11, Script Analysis lane) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- 3. The solve path by hand (command 2)
- 3. The solve path by hand (command 3)
- 8. Reproduce offline

## Tools

python, file

## Phases

### exploitation: 3. The solve path by hand

The 753 older ids are solved as on Days 1 to 10. Each family is described in the write-up of the day that introduced it (writeups/day-NN/script-analysis.md; the day is the one whose attempt.json first holds the family's ids): Those older ids were not re-derived by hand for this write-up; they are covered by the offline replays of section 8, which reproduce all 811 (and 1,622) saved key values. This section covers the Day 11 additions. Unless a value is marked as constant, it is from our base var

```bash
python3 -I -  ')[1] for q in new['questions'] if q['id'] not in old)
print(len(new['answer_ids']), 'ids,', sum(c.values()), 'new:', dict(c))
EOF
```

**Expected:** for f in *.ts; do
  c=$(grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*-[^ ]*' $f | cut -d- -f2-)
  l=$(grep -o 'descriptor_[0-9a-f]*: string = "[^"]*"' $f | cut -d'"' -f2)
  [ "$c" = "$l" ] && echo "$f same" || echo "$f DIFF"
done

### exploitation: 3. The solve path by hand (command 2)

The 753 older ids are solved as on Days 1 to 10. Each family is described in the write-up of the day that introduced it (writeups/day-NN/script-analysis.md; the day is the one whose attempt.json first holds the family's ids): Those older ids were not re-derived by hand for this write-up; they are covered by the offline replays of section 8, which reproduce all 811 (and 1,622) saved key values. This section covers the Day 11 additions. Unless a value is marked as constant, it is from our base var

```bash
SRC=~/huntress-ctf/challenges/day-11/script-analysis-day-11-native-api-semantics
mkdir -p /tmp/sa11-x/x && cp $SRC/artifact/evidence.zip /tmp/sa11-x/ && cd /tmp/sa11-x/x
7zz x -pinfected -y ../evidence.zip >/dev/null
ls | wc -l        # 95
```

**Expected:** for f in *.ts; do
  c=$(grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*-[^ ]*' $f | cut -d- -f2-)
  l=$(grep -o 'descriptor_[0-9a-f]*: string = "[^"]*"' $f | cut -d'"' -f2)
  [ "$c" = "$l" ] && echo "$f same" || echo "$f DIFF"
done

### exploitation: 3. The solve path by hand (command 3)

The 753 older ids are solved as on Days 1 to 10. Each family is described in the write-up of the day that introduced it (writeups/day-NN/script-analysis.md; the day is the one whose attempt.json first holds the family's ids): Those older ids were not re-derived by hand for this write-up; they are covered by the offline replays of section 8, which reproduce all 811 (and 1,622) saved key values. This section covers the Day 11 additions. Unless a value is marked as constant, it is from our base var

Documented artifact:
// HUNTRESS_ANALYSIS_V1:B64-dj0zfGxhbmd1YWdlPXR5cGVzY3JpcHR8cm9sZT1sYXVuY2hlcnx2...
const descriptor_c1d712d2: string = "dj0zfGxhbmd1YWdlPXR5cGVzY3JpcHR8cm9sZT1sYXVuY2hl...";
function buildPlan_c1d712d2(): Readonly { return Object.freeze({ descriptor: descriptor_c1d712d2 }); }
void buildPlan_c1d712d2;

**Expected:** for f in *.ts; do
  c=$(grep -o 'HUNTRESS_ANALYSIS_V1:[A-Z0-9]*-[^ ]*' $f | cut -d- -f2-)
  l=$(grep -o 'descriptor_[0-9a-f]*: string = "[^"]*"' $f | cut -d'"' -f2)
  [ "$c" = "$l" ] && echo "$f same" || echo "$f DIFF"
done

### analysis: 8. Reproduce offline

Make no Game Master request, and never run a tool inside the saved attempt folder: tools/run.py rewrites files there even with --offline. Copy the three attempts first, keeping the day and challenge folder names. The commands below are the ones used for this write-up, with only the scratch path changed. Each replay prints JSON with missing: [], unsure: [], diffs: {} and equals_key: true, and leaves the copy as it was. To replay with the solver that actually played, add solver /solvers/script-ana

```bash
REPO=~/huntress-ctf
SRC=$REPO/challenges/day-11/script-analysis-day-11-native-api-semantics
W=/tmp/sa11/day-11/script-analysis-day-11-native-api-semantics
mkdir -p $W/time_trial $W/mastery
cp -R $SRC/attempt.json $SRC/artifact $SRC/key.json $W/
cp -R $SRC/time_trial/{attempt.json,artifact,key.json} $W/time_trial/
cp -R $SRC/mastery/{attempt.json,artifact,key.json} $W/mastery/

cd $REPO
.venv/bin/python tools/preflight.py --replay $W              # 811 answered, equals_key true
.venv/bin/python tools/preflight.py --replay $W/time_trial   # 811 answered, equals_key true
.venv/bin/python tools/preflight.py --replay $W/mastery      # 1622 answered, equals_key true
```

### analysis: 8. Reproduce offline (command 2)

Make no Game Master request, and never run a tool inside the saved attempt folder: tools/run.py rewrites files there even with --offline. Copy the three attempts first, keeping the day and challenge folder names. The commands below are the ones used for this write-up, with only the scratch path changed. Each replay prints JSON with missing: [], unsure: [], diffs: {} and equals_key: true, and leaves the copy as it was. To replay with the solver that actually played, add solver /solvers/script-ana

```bash
mkdir -p /tmp/sa11/x && cd /tmp/sa11/x
7zz x -pinfected -y $W/artifact/evidence.zip >/dev/null
$REPO/.venv/bin/python $REPO/solvers/script-analysis/descriptor.py polyglot-typescript-*.ts
```

### analysis: 8. Reproduce offline (command 3)

Make no Game Master request, and never run a tool inside the saved attempt folder: tools/run.py rewrites files there even with --offline. Copy the three attempts first, keeping the day and challenge folder names. The commands below are the ones used for this write-up, with only the scratch path changed. Each replay prints JSON with missing: [], unsure: [], diffs: {} and equals_key: true, and leaves the copy as it was. To replay with the solver that actually played, add solver /solvers/script-ana

```bash
mkdir -p /tmp/sa11/m && cd /tmp/sa11/m
7zz x -y $W/mastery/artifact/*.zip >/dev/null        # evidence-01.zip, evidence-02.zip
for n in 01 02; do mkdir -p s$n && (cd s$n && 7zz x -pinfected -y ../evidence-$n.zip >/dev/null); done
$REPO/.venv/bin/python $REPO/solvers/script-analysis/descriptor.py s01/polyglot-typescript-*.ts s02/polyglot-typescript-*.ts
```

## Lessons Learned

- Nothing cost time on the solve. The armed solver answered all 811 ids
- The prompt describes a different challenge from the one the questions
- The owner's note left one thing open, and it is settled here. notes.md
- The name rule paid off for the third new extension. .ts was new, and
- Do not trust a steps-to-role table for descriptor specimens. The four
- Layer 1 played from an export that was behind main. ALERTS.log warned
- Yesterday's forecast was right. docs/retro/day-10/retro.md expected "another
- The wire cost two refused requests again. The Time Trial's start sent

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-11/script-analysis.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-11/script-analysis.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
