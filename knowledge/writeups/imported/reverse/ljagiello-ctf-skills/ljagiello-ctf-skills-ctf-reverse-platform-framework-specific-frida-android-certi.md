# CTF Reverse - Platform & Framework-Specific Techniques - Frida Android Certificate Pinning Bypass (h1702ctf 2017)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B0A9D81E990B5166`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/languages-platforms.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#frida-android-certificate-pinning-bypass-h1702ctf-2017
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** CTF Skills
**Difficulty:** 

## Description

APK uses OkHttp CertificatePinner for SSL pinning. Rather than setting up a MITM proxy or patching the APK, use Frida to directly invoke native JNI methods on loaded classes.

## Concept

Apply the documented Frida Android Certificate Pinning Bypass (h1702ctf 2017) technique when a challenge shows the same pattern.

## Objective

Apply the documented Frida Android Certificate Pinning Bypass (h1702ctf 2017) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- APK uses OkHttp CertificatePinner for SSL pinning. Rather than setting up a MITM proxy or patching the APK, use Frida to directly invoke native JNI methods on loaded classes.
- Frida Android Certificate Pinning Bypass (h1702ctf 2017)

## Tools

frida

## Phases

### analysis: Recognize Frida Android Certificate Pinning Bypass (h1702ctf 2017)

APK uses OkHttp CertificatePinner for SSL pinning. Rather than setting up a MITM proxy or patching the APK, use Frida to directly invoke native JNI methods on loaded classes.

### exploitation: Frida Android Certificate Pinning Bypass (h1702ctf 2017)

Apply the documented frida android certificate pinning bypass (h1702ctf 2017) technique with challenge-specific parameters and inspect the result.

```javascript
Java.perform(function() {
    var Requestor = Java.use("com.h1702ctf.ctfone.Requestor");
    console.log("hName: " + Requestor.hName());
    console.log("hVal: " + Requestor.hVal());
});
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/languages-platforms.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/languages-platforms.md#frida-android-certificate-pinning-bypass-h1702ctf-2017

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
