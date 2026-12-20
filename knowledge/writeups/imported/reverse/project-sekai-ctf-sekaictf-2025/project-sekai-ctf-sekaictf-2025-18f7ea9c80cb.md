# sekaibank signature

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07546B1A36C73286`
> Repository: project-sekai-ctf/sekaictf-2025
> Original path: reverse/sekaibank-signature/solution/writeup.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2025/blob/683dd81ae520581add40ec21c4819866e28cbde4/reverse/sekaibank-signature/solution/writeup.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Sekaictf 2025
**Difficulty:** 

## Description

Brief write-up of Sekai Bank - Signature. After downloading the APK, we use jadx to decompile it. Looking through all the files in com.sekai.bank, especially searching for keyword "Signature", we found relevant logic in /network folder. ApiService: ApiClient has the logic for making network requests and handling responses. Feeding all code to LLMs and we get a good understanding of how the API works. Since X-Signature is required, and it is calculated via the following formula in our code: We need to get the app's signing certificate hash. We can use print-apk-signature to get it: We have extracted the SHA-256 digest of the APK signing certificate, which is 3f3cf8830acc96530d5564317fe480ab58

## Concept

Brief write-up of Sekai Bank - Signature. After downloading the APK, we use jadx to decompile it. Looking through all the files in com.sekai.bank, especially searching for keyword "Signature", we found relevant logic in /network folder. ApiService: ApiClient has the logic for making network requests and handling responses. Feeding all code to LLMs and we get a good understanding of how the API works. Since X-Signature is required, and it is calculated via the following formula in our code: We need to get the app's signing certificate hash. We can use print-apk-signature to get it: We have extracted the SHA-256 digest of the APK signing certificate, which is 3f3cf8830acc96530d5564317fe480ab58

## Objective

Reproduce the documented solution for sekaibank signature and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Sekai Bank - Signature Writeup
- Sekai Bank - Signature Writeup (command 2)
- Sekai Bank - Signature Writeup (command 3)

## Tools

curl, python, jadx

## Phases

### analysis: Sekai Bank - Signature Writeup

Brief write-up of Sekai Bank - Signature. After downloading the APK, we use jadx to decompile it. Looking through all the files in com.sekai.bank, especially searching for keyword "Signature", we found relevant logic in /network folder. ApiService: ApiClient has the logic for making network requests and handling responses. Feeding all code to LLMs and we get a good understanding of how the API works. Since X-Signature is required, and it is calculated via the following formula in our code: We ne

```java
@POST("flag")
Call getFlag(@Body FlagRequest flagRequest);
```

### analysis: Sekai Bank - Signature Writeup (command 2)

Brief write-up of Sekai Bank - Signature. After downloading the APK, we use jadx to decompile it. Looking through all the files in com.sekai.bank, especially searching for keyword "Signature", we found relevant logic in /network folder. ApiService: ApiClient has the logic for making network requests and handling responses. Feeding all code to LLMs and we get a good understanding of how the API works. Since X-Signature is required, and it is calculated via the following formula in our code: We ne

```bash
curl http://{target_ip}:3000/api/flag
{"success":false,"error":"X-Signature header is required"}
```

### analysis: Sekai Bank - Signature Writeup (command 3)

Brief write-up of Sekai Bank - Signature. After downloading the APK, we use jadx to decompile it. Looking through all the files in com.sekai.bank, especially searching for keyword "Signature", we found relevant logic in /network folder. ApiService: ApiClient has the logic for making network requests and handling responses. Feeding all code to LLMs and we get a good understanding of how the API works. Since X-Signature is required, and it is calculated via the following formula in our code: We ne

Documented artifact:
HMAC_SHA256(
    method + "/api" + path + body,
    sha256(app_signature)
)

## Source

- Repository: `project-sekai-ctf/sekaictf-2025`
- Path: `reverse/sekaibank-signature/solution/writeup.md`
- Commit: `683dd81ae520581add40ec21c4819866e28cbde4`
- URL: https://github.com/project-sekai-ctf/sekaictf-2025/blob/683dd81ae520581add40ec21c4819866e28cbde4/reverse/sekaibank-signature/solution/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
