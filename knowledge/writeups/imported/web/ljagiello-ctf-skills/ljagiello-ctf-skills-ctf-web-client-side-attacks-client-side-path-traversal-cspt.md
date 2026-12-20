# CTF Web - Client-Side Attacks - Client-Side Path Traversal (CSPT)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F9124A2C1EFE6B77`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/client-side.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#client-side-path-traversal-cspt
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Frontend JS uses URL param in fetch without validation:

## Concept

Apply the documented Client-Side Path Traversal (CSPT) technique when a challenge shows the same pattern.

## Objective

Apply the documented Client-Side Path Traversal (CSPT) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Frontend JS uses URL param in fetch without validation:
- Client-Side Path Traversal (CSPT)

## Phases

### analysis: Recognize Client-Side Path Traversal (CSPT)

Frontend JS uses URL param in fetch without validation:

### exploitation: Client-Side Path Traversal (CSPT)

Apply the documented client-side path traversal (cspt) technique with challenge-specific parameters and inspect the result.

```javascript
const profileId = urlParams.get("id");
fetch("/log/" + profileId, { method: "POST", body: JSON.stringify({...}) });
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/client-side.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side.md#client-side-path-traversal-cspt

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
