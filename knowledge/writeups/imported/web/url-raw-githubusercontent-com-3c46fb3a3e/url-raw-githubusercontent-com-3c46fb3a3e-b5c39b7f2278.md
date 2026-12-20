# Web 101

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE25B80FBFF8C6F9`
> Repository: url/raw-githubusercontent-com-3c46fb3a3e
> Original path: https://raw.githubusercontent.com/AnouarVision/ctf-writeups/dff6609cbff33e8f116a5157790641860c4357a0/StarHackademinINT/2026/Web/Web101/writeup-en.md
> Source: https://raw.githubusercontent.com/AnouarVision/ctf-writeups/dff6609cbff33e8f116a5157790641860c4357a0/StarHackademinINT/2026/Web/Web101/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The challenge tells us that a site has been prepared that can provide the flag only to the organizers of the carnival. By analyzing the main.js file, we can reconstruct the logic used by the page: I immediately noticed an interesting check: If we enter organisateur in the input field and submit the form, the JavaScript blocks the request and shows the message. However, this is only a client-side check. As seen in another web challenge, we cannot consider it a real security mechanism, because the JavaScript runs in our browser and can be bypassed easily. We can therefore ignore the frontend check entirely and send the POST request directly to the /api/ endpoint using curl: Great, the server r

## Concept

The challenge tells us that a site has been prepared that can provide the flag only to the organizers of the carnival. By analyzing the main.js file, we can reconstruct the logic used by the page: I immediately noticed an interesting check: If we enter organisateur in the input field and submit the form, the JavaScript blocks the request and shows the message. However, this is only a client-side check. As seen in another web challenge, we cannot consider it a real security mechanism, because the JavaScript runs in our browser and can be bypassed easily. We can therefore ignore the frontend check entirely and send the POST request directly to the /api/ endpoint using curl: Great, the server r

## Objective

Reproduce the documented solution for Web 101 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

curl, file

## Phases

### exploitation: Solution

The challenge tells us that a site has been prepared that can provide the flag only to the organizers of the carnival. By analyzing the main.js file, we can reconstruct the logic used by the page: I immediately noticed an interesting check: If we enter organisateur in the input field and submit the form, the JavaScript blocks the request and shows the message. However, this is only a client-side check. As seen in another web challenge, we cannot consider it a real security mechanism, because the

```javascript
document.getElementById("button").addEventListener("click", handleClick);

async function handleClick(){
    try {
        let pseudo = document.getElementById("input").value;
        if (pseudo === "organisateur"){
            document.getElementById("message").innerText = "Pas le droit de se faire passer pour un organisateur !!!"
            return
        }
        const r = await fetch("/api/", {
            method: "POST",
            body: JSON.stringify({"pseudo": pseudo}),
            headers: {
                "pseudo": pseudo,
                "Content-Type": "application/json"
            }
        })
        const js = await r.json()
        document.getElementById("message").innerText = js["reponse"];
    }
    catch {
        document.getElementById("message").innerText = "Pas le droit de modifier la page !"
    }
}
```

**Expected:** shows the message.

### exploitation: Solution (command 2)

The challenge tells us that a site has been prepared that can provide the flag only to the organizers of the carnival. By analyzing the main.js file, we can reconstruct the logic used by the page: I immediately noticed an interesting check: If we enter organisateur in the input field and submit the form, the JavaScript blocks the request and shows the message. However, this is only a client-side check. As seen in another web challenge, we cannot consider it a real security mechanism, because the

```javascript
if (pseudo === "organisateur"){
    document.getElementById("message").innerText = "Pas le droit de se faire passer pour un organisateur !!!"
    return
}
```

**Expected:** shows the message.

## Source

- Repository: `url/raw-githubusercontent-com-3c46fb3a3e`
- Path: `https://raw.githubusercontent.com/AnouarVision/ctf-writeups/dff6609cbff33e8f116a5157790641860c4357a0/StarHackademinINT/2026/Web/Web101/writeup-en.md`
- Commit: ``
- URL: https://raw.githubusercontent.com/AnouarVision/ctf-writeups/dff6609cbff33e8f116a5157790641860c4357a0/StarHackademinINT/2026/Web/Web101/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
