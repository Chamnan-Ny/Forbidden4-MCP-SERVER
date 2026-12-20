# smaller-jail (misc, challenge 26)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EB3D14EE0C9D2E15`
> Repository: hax1ng/uiuctf-2026-writeups
> Original path: misc/smaller-jail/notes.md
> Source: https://github.com/hax1ng/uiuctf-2026-writeups/blob/b3ee08da5a04db5828617505e4af432a7508dd9d/misc/smaller-jail/notes.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

The exploit is complete and locally verified, but the supplied README.md and metadata.json both have connection_info: null. Per the instance-safety rules, no hostname was inferred or searched for. Therefore the deployed flag cannot be retrieved until a human provides/starts the team-owned endpoint. The archive's <REDACTED_FLAG> is test data and is not a candidate; there is deliberately no flag.txt. Rechecked on 2026-08-08 with python3 solve.py: the payload still scores 0.442512006 malicious probability and is accepted offline. The sanitized metadata still contains no authorized endpoint, so remote flag retrieval was not attempted.

## Concept

Reproduce the documented solution for smaller-jail (misc, challenge 26) and recover the flag.

## Objective

Reproduce the documented solution for smaller-jail (misc, challenge 26) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Reproduction
- Reproduction (command 2)
- Reproduction (command 3)

## Tools

python, file, docker

## Phases

### analysis: Reproduction

Generate and verify the payload against the supplied model: Expected supplied-model result: The Java 8 semantic check uses the included test Dockerfile and mounts the archive's placeholder at /flag: This prints Starting the jail... followed by the supplied placeholder, confirming both the reflection-filter bypass and file read. UTF-8 is required for U+008A; the challenge launches javac from Python, whose C-locale coercion sets LC_CTYPE=C.UTF-8 on Ubuntu. Once a human supplies the explicit team e

```bash
python3 generate_payload.py
python3 solve.py
```

**Expected:** model logit: -0.230973274
malicious probability: 0.442512006
offline model check: accepted

### analysis: Reproduction (command 2)

Generate and verify the payload against the supplied model: Expected supplied-model result: The Java 8 semantic check uses the included test Dockerfile and mounts the archive's placeholder at /flag: This prints Starting the jail... followed by the supplied placeholder, confirming both the reflection-filter bypass and file read. UTF-8 is required for U+008A; the challenge launches javac from Python, whose C-locale coercion sets LC_CTYPE=C.UTF-8 on Ubuntu. Once a human supplies the explicit team e

```bash
DOCKER_CONFIG="$PWD/.docker-test" docker build \
  -f Dockerfile.java8-test -t smaller-jail-java8-test .
docker run --rm \
  -v "$PWD:<REDACTED_SECRET>" \
  -v "$PWD/extracted-files/flag:/flag:ro" \
  smaller-jail-java8-test bash -lc '
    cp /work/payload.java /tmp/UserClass.java
    cp /work/extracted-files/Jail.java /tmp/Jail.java
    cd /tmp
    LC_ALL=C.UTF-8 javac UserClass.java Jail.java
    LC_ALL=C.UTF-8 java Jail
  '
```

**Expected:** model logit: -0.230973274
malicious probability: 0.442512006
offline model check: accepted

### analysis: Reproduction (command 3)

Generate and verify the payload against the supplied model: Expected supplied-model result: The Java 8 semantic check uses the included test Dockerfile and mounts the archive's placeholder at /flag: This prints Starting the jail... followed by the supplied placeholder, confirming both the reflection-filter bypass and file read. UTF-8 is required for U+008A; the challenge launches javac from Python, whose C-locale coercion sets LC_CTYPE=C.UTF-8 on Ubuntu. Once a human supplies the explicit team e

```bash
python3 solve.py --host TEAM_HOST --port TEAM_PORT
```

**Expected:** model logit: -0.230973274
malicious probability: 0.442512006
offline model check: accepted

## Source

- Repository: `hax1ng/uiuctf-2026-writeups`
- Path: `misc/smaller-jail/notes.md`
- Commit: `b3ee08da5a04db5828617505e4af432a7508dd9d`
- URL: https://github.com/hax1ng/uiuctf-2026-writeups/blob/b3ee08da5a04db5828617505e4af432a7508dd9d/misc/smaller-jail/notes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
