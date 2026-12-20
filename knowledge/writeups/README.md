# Write-up examples

Drop Markdown or TXT write-ups here. The indexer splits them by `##` headings
and stores each section as a searchable chunk.

Recommended category folders:

```text
writeups/
  web/
  pwn/
  crypto/
  forensics/
  stego/
  reverse/
  osint/
  misc/
```

The folder name becomes the document category when indexed.

Recommended structure:

```markdown
# Machine name

## Recon
Ports, services, versions, and first impressions.

## Foothold
The entry point and why it worked.

## User
How the user flag was reached.

## Privilege escalation
The exact privesc technique, preconditions, and command.

## Lessons
What should be reused on similar machines.
```

Do not store live flags or credentials. The goal is technique retrieval, not
answer lookup.
