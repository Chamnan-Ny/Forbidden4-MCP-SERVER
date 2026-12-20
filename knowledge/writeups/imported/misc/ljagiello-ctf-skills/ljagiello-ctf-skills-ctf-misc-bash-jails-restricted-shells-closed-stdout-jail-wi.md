# CTF Misc - Bash Jails & Restricted Shells - Closed-Stdout Jail with \r Truncation (Insomnihack 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A762A914A39B8764`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/bashjails.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/bashjails.md#closed-stdout-jail-with-r-truncation-insomnihack-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A bash-exec service runs commands but has stdout (and stderr) closed, so normal output silently disappears. Additionally, the target file contains a \r early on that naive cat renders as "overwrite the line", hiding the flag behind it. Workaround is two-fold: redirect output to a still-open fd (stdin is connected to the network socket, or /dev/tty), and use cat -A / od -c / xxd so the carriage return shows as ^M instead of truncating display.

## Concept

Apply the documented Closed-Stdout Jail with \r Truncation (Insomnihack 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented Closed-Stdout Jail with \r Truncation (Insomnihack 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- A bash-exec service runs commands but has stdout (and stderr) closed, so normal output silently disappears. Additionally, the target file contains a \r early on that naive cat rend
- Closed-Stdout Jail with \r Truncation (Insomnihack 2019)

## Tools

netcat, file

## Phases

### analysis: Recognize Closed-Stdout Jail with \r Truncation (Insomnihack 2019)

A bash-exec service runs commands but has stdout (and stderr) closed, so normal output silently disappears. Additionally, the target file contains a \r early on that naive cat renders as "overwrite the line", hiding the flag behind it. Workaround is two-fold: redirect output to a still-open fd (stdin is connected to the network socket, or /dev/tty), and use cat -A / od -c / xxd so the carriage return shows as ^M instead of truncating display.

### exploitation: Closed-Stdout Jail with \r Truncation (Insomnihack 2019)

Apply the documented closed-stdout jail with \r truncation (insomnihack 2019) technique with challenge-specific parameters and inspect the result.

```bash
# 1. confirm stdout is closed — output never returns
echo hello                      # nothing
echo hello 2>&1                 # still nothing (stderr also closed)

# 2. redirect to stdin (fd 0), which is the network socket for nc-style services
cat flag 1>&0
# returns only the tail after \r because the terminal interprets \r literally

# 3. use cat -A (show-all) so CR becomes ^M and the hidden prefix is revealed
cat -A flag 1>&0
# or: od -c flag 1>&0   /   xxd flag 1>&0   /   base64 flag 1>&0

# Alternative: reopen a writable stdout
exec 1>/dev/tty        # only works if a tty is attached
exec 1>&0              # duplicate the socket fd onto stdout for future cmds
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/bashjails.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/bashjails.md#closed-stdout-jail-with-r-truncation-insomnihack-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
