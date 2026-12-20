# Combo 300

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CD037197BBD12F2C`
> Repository: p4-team/ctf
> Original path: 2019-09-07-trendmicro-quals/combo_300/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-09-07-trendmicro-quals/combo_300/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2019 09 07 Trendmicro Quals
**Difficulty:** 

## Description

Public 2019 09 07 trendmicro quals write-up for Combo 300.

## Concept

Public 2019 09 07 trendmicro quals write-up for Combo 300.

## Objective

Reproduce the documented solution for Combo 300 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** #echo Flag
#echo TMCT... #removed in this cmd
cp /etc/passwd /var/www/html/p0004.html

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
agent$ git log
commit 2fdc0abda09847a28ba7c9c36e7322b8a87c57d9 (HEAD, origin/master, origin/HEAD, old, master)
Author: loyza0 
Date:   Sat Aug 17 14:47:36 2019 -0700

    new cnc

commit 152ce9e6ce69bd84b666a0ec31c3b32525d0a527
Author: loyza0 
Date:   Sat Aug 17 09:28:29 2019 -0700

    new cnc

commit 05c54c7b35cf17503d05be2be2254ab4df76b3b6
Author: loyza0 
Date:   Sat Aug 17 07:19:33 2019 -0700

    new cnc

...

====

private$ git log
commit b008e8c18346f7c59c293721410fdb62e79a0b42 (HEAD -> master, origin/master, origin/HEAD)
Author: loyza0 
Date:   Sat Aug 17 14:49:18 2019 -0700

    new pwd

commit 9379a8b245aed2aac3be27e559613f5fd6e943d5
Author: loyza0 
Date:   Sat Aug 17 09:26:13 2019 -0700

    new pwd

commit b064ff44b49ef273023313586d4a54e754d253e5
Author: loyza0 
Date:   Thu Aug 15 17:02:19 2019 +0200

    Create pwd.txt

...

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
git diff HEAD HEAD~1
diff --git a/pwd.txt b/pwd.txt
index 2dbd3d2..d6a5e48 100644
--- a/pwd.txt
+++ b/pwd.txt
@@ -1 +1 @@
-amFjaGltXWhvXHhvXG9zbH4vamU
+amFjaGltZWhvZHhvZG9zdH4vamU
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
echo flag
echo '<REDACTED_FLAG>'
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-09-07-trendmicro-quals/combo_300/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-09-07-trendmicro-quals/combo_300/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
