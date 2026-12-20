# Noters

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-003532EC24BE449F`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: challenges/pwn/noters/writeup/writeup.md
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/pwn/noters/writeup/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

Name: Noters Category: Pwn Difficulty: Easy Flag: <REDACTED_FLAG> Description: A blazingly-fast, memory-safe, CRUD-compatible note-taking app written in nearly 1000 lines of safe Rust. No unsafe and no memory errors, yet still a pwn challenge. Everything looks safe. Everything compiles. Even clippy is happy. But something still _feels_ off, and it's not Rust's fault.

## Concept

A logic flaw in the delete_note() function in app.rs(line 201) introduces a high-level use-after-free vulnerability. The intention is to prevent deleting a note if it's referenced by another, but the code mistakenly checks the note being deleted for backlinks rather than other notes that may reference it. The diff shows a patch of delete_note(). This tiny mistake (id vs partial_note.id) means that backlink checks are ineffective, and you can delete a note even if another note references it. A dangling pointer. Additionally, read_note() in app.rs (line 112) fails to verify ownership for referenced notes. So if a user references a note they don't own, the system still resolves it.

## Objective

Reproduce the documented solution for Noters and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Vulnerability
- Vulnerability (command 2)
- 3. Delete note #0
- 4. Create a new note containing the flag

## Phases

### analysis: Vulnerability

A logic flaw in the delete_note() function in app.rs(line 201) introduces a high-level use-after-free vulnerability. The intention is to prevent deleting a note if it's referenced by another, but the code mistakenly checks the note being deleted for backlinks rather than other notes that may reference it. The diff shows a patch of delete_note(). This tiny mistake (id vs partial_note.id) means that backlink checks are ineffective, and you can delete a note even if another note references it. A da

Documented artifact:
// Delete note by ID
    pub fn delete_note(&self, id: u16) -> Result {
        // Check if any other note references this note (expensive)
        // and do not stop at the first backlink, find all of them
        let mut backlinks: Vec = Vec::new();
        for partial_note in self.list_notes()? {
            // Do not prevent deletion if note refers to itself
            if partial_note.id == id {
                // While we're here: Check if user is the owner of the note
                // Make sure they can't delete a note they don't own
                if partial_note.owner != self.user {
                    return Err(NoteValidationError::PermissionDenied(partial_note.id).into());
                }
                continue;
            }

            // Read content and find all references
            // Save ID to Vec if it contains a backlink
            // to the note we're trying to delete
-           let content = self.repo.read(id)?.content;
+

**Expected:** shows a patch of delete_note().

### analysis: Vulnerability (command 2)

A logic flaw in the delete_note() function in app.rs(line 201) introduces a high-level use-after-free vulnerability. The intention is to prevent deleting a note if it's referenced by another, but the code mistakenly checks the note being deleted for backlinks rather than other notes that may reference it. The diff shows a patch of delete_note(). This tiny mistake (id vs partial_note.id) means that backlink checks are ineffective, and you can delete a note even if another note references it. A da

Documented artifact:
/// Reads a full note and expands any references in the content (e.g. `[[1]]` becomes the full text of note #1).
    ///
    /// # Errors
    ///
    /// Returns:
    /// - `NoteValidationError::PermissionDenied` if the user does not own the note or a referenced note.
    /// - `NoteValidationError::ReferenceNotFound` if a referenced note does not exist.
    /// - Other repository errors if reading from the backend fails.
    pub fn read_note(&self, id: u16) -> Result {
        let mut note = self.repo.read(id)?;

        // Only allow owner read access
        if self.user != note.owner {
            return Err(NoteValidationError::PermissionDenied(id).into());
        }

        // Mapping references to note contents: [[1]] -> "Some content"
        let placeholders = self
            .get_references(&note.content)
            .into_iter()
            .map(|rid| match self.repo.read(rid) {
                Ok(ref_note) => {
+                   // Make sure user

**Expected:** shows a patch of delete_note().

### analysis: 3. Delete note #0

Despite the note #1 referencing note #0, deletion succeeds due to the broken backlink check.

Documented artifact:
id | owner     | name 
----+-----------+--------------
 1  | fslaktern | references #0

### flag_recovery: 4. Create a new note containing the flag

This gets assigned ID #0, which is still referenced by note #1.

Documented artifact:
id | owner                | name 
----+----------------------+--------------
 0  | Norske Nøkkelsnikere | flag 
 1  | fslaktern            | references #0

### analysis: 5. Read note #1

The reference [[0]] resolves - revealing the contents of the new note:

Documented artifact:
-------------------------------
#1: references #0

Reference to first note:
>>> #0 flag
>
> <REDACTED_FLAG>
-------------------------------

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `challenges/pwn/noters/writeup/writeup.md`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/pwn/noters/writeup/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
