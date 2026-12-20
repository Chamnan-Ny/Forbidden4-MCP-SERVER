# VULN#004 — giflib double-free when the image counter reaches zero

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-063F317DF09804D2`
> Repository: tinhatinh/Africa-battleCTF-2026-Qualifier
> Original path: VULN004.md
> Source: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/VULN004.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Africa BattleCTF 2026 Qualifier
**Difficulty:** 

## Description

VULN#004 — 148 points. A thumbnail service decodes whatever GIF file you send it. You are given the exact source tree the target binary is built from. The service accepts a 4-byte big-endian length followed by that many raw bytes. It runs a small harness that opens the GIF, calls DGifSlurp(), and closes the file, then reports whether the process crashed. The target is the "Ghost-Pixel" thumbnail service. Source is giflib 5.2.2.

## Concept

VULN#004 — 148 points. A thumbnail service decodes whatever GIF file you send it. You are given the exact source tree the target binary is built from. The service accepts a 4-byte big-endian length followed by that many raw bytes. It runs a small harness that opens the GIF, calls DGifSlurp(), and closes the file, then reports whether the process crashed. The target is the "Ghost-Pixel" thumbnail service. Source is giflib 5.2.2.

## Objective

Reproduce the documented solution for VULN#004 — giflib double-free when the image counter reaches zero and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The bug
- The bug (command 2)
- PoC

## Tools

python, file

## Phases

### analysis: The bug

giflib 5.2.2's DGifDecreaseImageCounter() in dgif_lib.c is called on the error path when an image fails to decode. It decrements ImageCount, frees the failed image's raster, and then tries to shrink the SavedImages array: When the failing image is the first one, ImageCount becomes 0 and the call is reallocarray(ptr, 0, sizeof(SavedImage)). On glibc, reallocarray(ptr, 0, size) behaves like realloc(ptr, 0): it frees ptr and returns NULL. Because the return value is NULL, the code leaves GifFile->S

```c
void DGifDecreaseImageCounter(GifFileType *GifFile) {
    GifFile->ImageCount--;
    if (GifFile->SavedImages[GifFile->ImageCount].RasterBits != NULL) {
        free(GifFile->SavedImages[GifFile->ImageCount].RasterBits);
    }

    // Realloc array according to the new image counter.
    SavedImage *correct_saved_images = (SavedImage *)reallocarray(
        GifFile->SavedImages, GifFile->ImageCount, sizeof(SavedImage));
    if (correct_saved_images != NULL) {
        GifFile->SavedImages = correct_saved_images;
    }
}
```

**Expected:** returns NULL.

**Fallback:** when an image fails to decode.

### analysis: The bug (command 2)

giflib 5.2.2's DGifDecreaseImageCounter() in dgif_lib.c is called on the error path when an image fails to decode. It decrements ImageCount, frees the failed image's raster, and then tries to shrink the SavedImages array: When the failing image is the first one, ImageCount becomes 0 and the call is reallocarray(ptr, 0, sizeof(SavedImage)). On glibc, reallocarray(ptr, 0, size) behaves like realloc(ptr, 0): it frees ptr and returns NULL. Because the return value is NULL, the code leaves GifFile->S

```c
if (GifFile->ImageCount SavedImages);
    GifFile->SavedImages = NULL;
    GifFile->ImageCount = 0;
    return;
}
```

**Expected:** returns NULL.

**Fallback:** when an image fails to decode.

### analysis: PoC

The working file is an 86,906-byte GIF89a with: The LZW stream fills only about half of the declared raster. The validator sees a complete structure, but DGifSlurp() decodes ~118 M pixels, hits the terminator early (Error=112, ImageCount goes from 1 to 0), and calls DGifDecreaseImageCounter(). PoC reference (reconstructed from the solve session): Local confirmation against the vulnerable build (-DHAVE_REALLOCARRAY): ASAN attributes the second free to GifFreeSavedImages() via DGifCloseFile(). The

**Expected:** poc_slow_invalid.gif
86,906 bytes
sha256 163f02c485e0e1f2c5722e509dfae126bb6e94afb69707778c7af4223695f17c
...
DGifSlurp returned 0 ..., ImageCount=0, Error=112
free(): double free detected in tcache 2   (SIGABRT)

## Source

- Repository: `tinhatinh/Africa-battleCTF-2026-Qualifier`
- Path: `VULN004.md`
- Commit: `aaf323c4d1b8c20fee00776090db5c59ca3c59aa`
- URL: https://github.com/tinhatinh/Africa-battleCTF-2026-Qualifier/blob/aaf323c4d1b8c20fee00776090db5c59ca3c59aa/VULN004.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
