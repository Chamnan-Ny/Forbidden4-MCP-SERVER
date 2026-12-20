---
name: git-history-recovery
description: Recover flags or secrets from git history, dangling commits, stashes, and reflogs.
category: forensics
triggers: [git, repository, commit, reflog, dangling, stash, .git]
tools: [git, unzip, tar, grep, strings]
artifacts: [.zip, .tar, .tar.gz, .tgz, .bundle, .7z]
requires: [attachment]
auto: true
trusted: true
priority: 74
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-phishing-emails-4-3df9bd]
references: [skill:forensics-category-overview, skill:challenge-phishing-emails-4-3df9bd]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Git history recovery

Use when the challenge provides a `.git` directory, a repository archive, or mentions deleted commits, branches, or history.

## Steps

### 1. Extract the repository archive if needed

```bash
case "{attachment}" in
  *.zip)
    mkdir -p "{workspace}/git-extract"
    unzip -q -o "{attachment}" -d "{workspace}/git-extract" 2>/dev/null || true
    ;;
  *.tar.gz|*.tgz)
    mkdir -p "{workspace}/git-extract"
    tar -xzf "{attachment}" -C "{workspace}/git-extract" 2>/dev/null || true
    ;;
  *.tar)
    mkdir -p "{workspace}/git-extract"
    tar -xf "{attachment}" -C "{workspace}/git-extract" 2>/dev/null || true
    ;;
esac
find "{workspace}" -maxdepth 3 -type d -name .git -print 2>/dev/null | head -10
```

### 2. Locate the repository

```bash
repo=$(find "{workspace}" -type d -name .git -print -quit 2>/dev/null | sed 's#/.git$##')
printf 'repo=%s\n' "$repo"
[ -n "$repo" ] || exit 0
```

### 3. Inspect all refs, reflog, and dangling objects

```bash
repo=$(find "{workspace}" -type d -name .git -print -quit 2>/dev/null | sed 's#/.git$##')
[ -n "$repo" ] || exit 0
git -C "$repo" log --all --oneline --decorate -n 80 || true
git -C "$repo" reflog --all -n 80 || true
git -C "$repo" stash list || true
git -C "$repo" fsck --lost-found 2>/dev/null | head -80 || true
```

### 4. Search every reachable and lost object

```bash
repo=$(find "{workspace}" -type d -name .git -print -quit 2>/dev/null | sed 's#/.git$##')
[ -n "$repo" ] || exit 0
git -C "$repo" log --all -p 2>/dev/null | grep -Ei 'flag|ctf|secret|token|password' | head -120 || true
find "$repo/.git/lost-found" -type f -maxdepth 2 -print 2>/dev/null | while read -r f; do
  strings -a "$f" 2>/dev/null | grep -Ei 'flag|ctf|secret|token' | head -20
done
```

### 5. Check deleted files

```bash
repo=$(find "{workspace}" -type d -name .git -print -quit 2>/dev/null | sed 's#/.git$##')
[ -n "$repo" ] || exit 0
git -C "$repo" log --all --diff-filter=D --summary 2>/dev/null | head -80 || true
```

## Expected

A commit, blob, stash, or reflog entry containing the flag or a clue.

## Failure modes

- No `.git`: the archive may need extraction first; use the archive skill.
- Shallow clone: fetch is unavailable offline, so focus on local objects.
- Packed objects: `git fsck` and `git cat-file --batch-all-objects --batch-check` can still enumerate them.
