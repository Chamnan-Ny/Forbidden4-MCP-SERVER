# CTF Misc - Bash Jails & Restricted Shells - Internal Service Discovery (Post-Shell)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40A8C1A55CA6E424`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/bashjails.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/bashjails.md#internal-service-discovery-post-shell
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

s: socat TCP-LISTEN:PORT,bind=127.0.0.1 EXEC:cat /flag → flag on localhost port readflag binary with SUID bit Flag in environment of root process

## Concept

Apply the documented Internal Service Discovery (Post-Shell) technique when a challenge shows the same pattern.

## Objective

Apply the documented Internal Service Discovery (Post-Shell) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- s: socat TCP-LISTEN:PORT,bind=127.0.0.1 EXEC:cat /flag → flag on localhost port readflag binary with SUID bit Flag in environment of root process
- Internal Service Discovery (Post-Shell)

## Tools

netcat, socat

## Phases

### analysis: Recognize Internal Service Discovery (Post-Shell)

s: socat TCP-LISTEN:PORT,bind=127.0.0.1 EXEC:cat /flag → flag on localhost port readflag binary with SUID bit Flag in environment of root process

### exploitation: Internal Service Discovery (Post-Shell)

Apply the documented internal service discovery (post-shell) technique with challenge-specific parameters and inspect the result.

```bash
# Find all running processes and their command lines
cat /proc/*/cmdline 2>/dev/null | tr '\0' ' '

# Look specifically for flag-serving processes
for pid in /proc/[0-9]*/; do
    cmd=$(cat ${pid}cmdline 2>/dev/null | tr '\0' ' ')
    if echo "$cmd" | grep -qi flag; then
        echo "PID $(basename $pid): $cmd"
        cat ${pid}status 2>/dev/null | grep -E "^(Uid|Name):"
    fi
done
```

### analysis: Internal Service Discovery (Post-Shell) (implementation 2)

Apply the documented internal service discovery (post-shell) technique with challenge-specific parameters and inspect the result.

```bash
# Bash built-in TCP (no netcat needed)
cat < /dev/tcp/127.0.0.1/PORT

# Or with netcat if available
nc 127.0.0.1 PORT
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/bashjails.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/bashjails.md#internal-service-discovery-post-shell

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
