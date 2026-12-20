---
id: challenge-url-stored-notes-ee283b
name: url-stored-notes
description: 46 solves / 456 points Overall difficulty for me (From 1-10 stars): ★★★★★★★☆☆☆
category: web
triggers: [url-stored-notes, xss, damctf 2023]
tools: [python, file]
artifacts: [.zip, .json, .log]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-b73e6fbb4bf5
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# url-stored-notes

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-b73e6fbb4bf5.json` (`TECH-31EC8F1953BC6E7B`)
**Source validation:** `imported`

## When to use

- url-stored-notes
- xss
- DamCTF 2023

## Steps

### 1. Enumeration

Home page: In here, we can see there's a button: "Edit Notes". "Edit Notes": In here, we can "Add empty note", and "Shares Notes". "Add empty note": We can add some notes based on the selected HTML element? "Shares Notes": When the "Shares Notes" button is clicked, it'll generate a share link: In the /admin route, we can enter a URL to admin: That being said, this challenge is a typical *XSS* challenge. In this challenge, we can download a file: In bot.js, we can see how the admin bot will visit

```bash
┌[siunam♥earth]-(~/ctf/DamCTF-2023/web/url-stored-notes)-[2023.04.08|15:09:56(HKT)]
└> file url-notes.zip
url-notes.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥earth]-(~/ctf/DamCTF-2023/web/url-stored-notes)-[2023.04.08|15:09:59(HKT)]
└> unzip url-notes.zip
Archive:  url-notes.zip
  inflating: .puppeteerrc.cjs
  inflating: bot.js
  inflating: server.js
  inflating: package-lock.json
  inflating: package.json
  inflating: Dockerfile
  inflating: .env
  inflating: static/admin.html
  inflating: static/edit.html
  inflating: static/index.html
  inflating: static/style.css
```

**Expected:** [...] app.get("/edit", (req, res) => { res.sendFile(path.join(__dirname, "static", "edit.html")) }) [...] ... [...] const SUPPORTED_TAGS = ['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'i', 'code']; function createNoteElement(prompt, answer, tag){ const noteElement = document.createElement("div"); noteElement.classList.add("note"); const textElement = document.createElement("div"); textElement.classList.add("text"); const promptElement = document.createElement('textarea'); const answerElement = docu

### 2. Enumeration (command 2)

Home page: In here, we can see there's a button: "Edit Notes". "Edit Notes": In here, we can "Add empty note", and "Shares Notes". "Add empty note": We can add some notes based on the selected HTML element? "Shares Notes": When the "Shares Notes" button is clicked, it'll generate a share link: In the /admin route, we can enter a URL to admin: That being said, this challenge is a typical *XSS* challenge. In this challenge, we can download a file: In bot.js, we can see how the admin bot will visit

```bash
// cookie code ripped from ucla's admin bot: https://github.com/uclaacm/lactf-archive
module.exports = async (browser, url) => {
    ctx = await (await browser).createIncognitoBrowserContext();
    const page = await ctx.newPage();
    page.setCookie({
        name: "flag",
        value: process.env.FLAG || "<REDACTED_FLAG>",
        domain: process.env.DOMAIN || "localhost:8080",
        httpOnly: false,
    })
    console.log("[*] Navigating to: ", url);
    await page.setJavaScriptEnabled(true);
    // Debug line below ;P
    // await page.on('console', message => console.log(`${message.type().substr(0, 3).toUpperCase()} ${message.text()}`))
    await page.goto(url, {waitUntil: "domcontentloaded"});
    await page.waitForNetworkIdle({idleTime: 250});
    await page.waitForSelector("#python");
    await page.waitForTimeout(35000);
    console.log("[*] Page loaded");
    await page.close();
    await ctx.close();
    console.log("[*] successfully visited url: ", url)
}
```

**Expected:** [...] app.get("/edit", (req, res) => { res.sendFile(path.join(__dirname, "static", "edit.html")) }) [...] ... [...] const SUPPORTED_TAGS = ['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'i', 'code']; function createNoteElement(prompt, answer, tag){ const noteElement = document.createElement("div"); noteElement.classList.add("note"); const textElement = document.createElement("div"); textElement.classList.add("text"); const promptElement = document.createElement('textarea'); const answerElement = docu

### 3. Enumeration (command 3)

Home page: In here, we can see there's a button: "Edit Notes". "Edit Notes": In here, we can "Add empty note", and "Shares Notes". "Add empty note": We can add some notes based on the selected HTML element? "Shares Notes": When the "Shares Notes" button is clicked, it'll generate a share link: In the /admin route, we can enter a URL to admin: That being said, this challenge is a typical *XSS* challenge. In this challenge, we can download a file: In bot.js, we can see how the admin bot will visit Documented artifact:

**Expected:** [...] app.get("/edit", (req, res) => { res.sendFile(path.join(__dirname, "static", "edit.html")) }) [...] ... [...] const SUPPORTED_TAGS = ['p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'i', 'code']; function createNoteElement(prompt, answer, tag){ const noteElement = document.createElement("div"); noteElement.classList.add("note"); const textElement = document.createElement("div"); textElement.classList.add("text"); const promptElement = document.createElement('textarea'); const answerElement = docu

### 4. Exploitation

Now, we can get the before encoded JSON data via: Before encoded JSON note: Since the application doesn't check the tag's value, we can create arbitrary element! To do so, we can write a Python script to generate the encoded note! Then, go to the index page with the encoded note: Nice! But how can we execute arbitrary JavaScript code?? The script check seems like couldn't be bypassed! Hmm! There's another script we can take advantage of! You guessed! py-script!* Now, what if we change the tag to

```bash
const data = [];

// basically iterate through all html elements
const notes = document.getElementById("notes").children;
for (let i = 0; i < notes.length; i++){
    let tag = notes[i].children[0].value;
    let prompt = notes[i].children[1].children[1].value;
    let answer = notes[i].children[1].children[3].value;
    data.push({"prompt": prompt, "answer": answer, "tag": tag});
}

const result = JSON.stringify(data);
console.log(result);
```

**Expected:** [{'prompt': '', 'answer': '', 'tag': 'p'}] ... import js [...] js.createNoteElement(note['prompt'], note['answer'], note['tag']) ... ┌[siunam♥earth]-(~/ctf/DamCTF-2023/web/url-stored-notes)-[2023.04.08|17:13:14(HKT)] └> ngrok http 8000 [...] Forwarding https://4726-{Redacted}.ngrok-free.app -> http://localhost:8000

### 5. Exploitation (command 2)

Now, we can get the before encoded JSON data via: Before encoded JSON note: Since the application doesn't check the tag's value, we can create arbitrary element! To do so, we can write a Python script to generate the encoded note! Then, go to the index page with the encoded note: Nice! But how can we execute arbitrary JavaScript code?? The script check seems like couldn't be bypassed! Hmm! There's another script we can take advantage of! You guessed! py-script!* Now, what if we change the tag to

```python
#!/usr/bin/env python3
from base64 import b64encode, b64decode
from lzma import compress, decompress
import json

def decodeNotes(encodedNotes):
    notes = {}
    try:
        encoded_notes = encodedNotes.encode()
        decoded_notes = decompress(b64decode(encoded_notes))
        notes = json.loads(decoded_notes.decode('utf-8'))
    except:
        notes = {}

    return notes

def encodeNotes(json_str):
    return b64encode(compress(json_str.encode())).decode()

def main():
    # [{'prompt': '', 'answer': '', 'tag': 'p'}]
    notes = '[{\"prompt\":\"test prompt\",\"answer\":\"test answer\",\"tag\":\"h1\"}]'
    encodedNotes = encodeNotes(notes)
    print(f'Before encoded: {notes}')
    print(f'After encoded: {encodedNotes}')

    decodedNotes = decodeNotes(encodedNotes)
    print(f'After decoded: {decodedNotes}')

if __name__ == '__main__':
    main()
```

**Expected:** [{'prompt': '', 'answer': '', 'tag': 'p'}] ... import js [...] js.createNoteElement(note['prompt'], note['answer'], note['tag']) ... ┌[siunam♥earth]-(~/ctf/DamCTF-2023/web/url-stored-notes)-[2023.04.08|17:13:14(HKT)] └> ngrok http 8000 [...] Forwarding https://4726-{Redacted}.ngrok-free.app -> http://localhost:8000

### 6. Exploitation (command 3)

Now, we can get the before encoded JSON data via: Before encoded JSON note: Since the application doesn't check the tag's value, we can create arbitrary element! To do so, we can write a Python script to generate the encoded note! Then, go to the index page with the encoded note: Nice! But how can we execute arbitrary JavaScript code?? The script check seems like couldn't be bypassed! Hmm! There's another script we can take advantage of! You guessed! py-script!* Now, what if we change the tag to

```bash
┌[siunam♥earth]-(~/ctf/DamCTF-2023/web/url-stored-notes)-[2023.04.08|16:35:44(HKT)]
└> python3 encode_notes.py
Before encoded: [{"prompt":"test prompt","answer":"test answer","tag":"h1"}]
After encoded: /Td6WFoAAATm1rRGAgAhARYAAAB0L+Wj4AA7AC1dAC2ewEcDz40ozKl1G8HkuqYEVXp/fqrqSKgjoURem6G3dq12ZoA27glAkxnvAAAAAABqZKdXfv6FhgABSTzgPVIuH7bzfQEAAAAABFla
After decoded: [{'prompt': 'test prompt', 'answer': 'test answer', 'tag': 'h1'}]
```

**Expected:** [{'prompt': '', 'answer': '', 'tag': 'p'}] ... import js [...] js.createNoteElement(note['prompt'], note['answer'], note['tag']) ... ┌[siunam♥earth]-(~/ctf/DamCTF-2023/web/url-stored-notes)-[2023.04.08|17:13:14(HKT)] └> ngrok http 8000 [...] Forwarding https://4726-{Redacted}.ngrok-free.app -> http://localhost:8000

## Placeholders to review

`HKT`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
