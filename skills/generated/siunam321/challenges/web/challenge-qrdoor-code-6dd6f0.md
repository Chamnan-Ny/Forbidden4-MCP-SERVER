---
id: challenge-qrdoor-code-6dd6f0
name: QRDoor Code
description: 123 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★
category: web
triggers: [qrdoor code, command_injection, pwnme 2023 8 bits, qrdoor, code]
tools: [burpsuite, file, docker]
artifacts: [.png, .json]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-a823d5dead92
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# QRDoor Code

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-a823d5dead92.json` (`TECH-7D6AA8EF5AAED554`)
**Source validation:** `imported`

## When to use

- QRDoor Code
- command_injection
- PwnMe 2023 8 Bits

## Steps

### 1. Enumeration

Home page: In here, we can type something to generate a QR code: Burp Suite HTTP history: When the "Generate" button is clicked, it'll send a POST request to /generate, with JSON data of our input. If no error occurred, it'll response us with a JSON data, in code key, it has the QR code image in base64 encoded, in data, it has our input. We can scan the QR code via a Linux command zbarimg: As excepted, it has our input's data. Now, let's look at the source code! In src/index.js, we can view the

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/QRDoor-Code)-[2023.05.06|12:07:17(HKT)]
└> zbarimg qr.png
QR-Code:anything
scanned 1 barcode symbols from 1 images in 0.03 seconds
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/QRDoor-Code)-[2023.05.06|12:08:26(HKT)] └> file source.tar source.tar: POSIX tar archive ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/QRDoor-Code)-[2023.05.06|12:08:28(HKT)] └> tar xf source.tar ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/QRDoor-Code)-[2023.05.06|12:08:37(HKT)] └> ls -lah source total 32K drwxr-xr-x 4 siunam nam 4.0K Feb 1 04:46 . drwxr-xr-x 3 siunam nam 4.0K May 6 12:08 .. -rwxr-xr-x 1 siunam nam 192 Feb 1 04:46 docker-compose.yml -

### 2. Enumeration (command 2)

Home page: In here, we can type something to generate a QR code: Burp Suite HTTP history: When the "Generate" button is clicked, it'll send a POST request to /generate, with JSON data of our input. If no error occurred, it'll response us with a JSON data, in code key, it has the QR code image in base64 encoded, in data, it has our input. We can scan the QR code via a Linux command zbarimg: As excepted, it has our input's data. Now, let's look at the source code! In src/index.js, we can view the

```bash
app.post('/generate', async (req, res) => {
    const { value } = req.body;
    try {
        let newQrCode;
        // If the length is too long, we use a default according to the length
        if (value.length > 150)
            newQrCode = new QRCode(null, value.lenght)
        else {
            newQrCode = new QRCode(String(value))
        }
        
        const code = await newQrCode.getImage()
        res.json({ code, data: newQrCode.value });
    } catch (error) {
        res.status(422).json({ message: "error", reason: 'Unknow error' });
    }
});
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/QRDoor-Code)-[2023.05.06|12:08:26(HKT)] └> file source.tar source.tar: POSIX tar archive ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/QRDoor-Code)-[2023.05.06|12:08:28(HKT)] └> tar xf source.tar ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/QRDoor-Code)-[2023.05.06|12:08:37(HKT)] └> ls -lah source total 32K drwxr-xr-x 4 siunam nam 4.0K Feb 1 04:46 . drwxr-xr-x 3 siunam nam 4.0K May 6 12:08 .. -rwxr-xr-x 1 siunam nam 192 Feb 1 04:46 docker-compose.yml -

### 3. Enumeration (command 3)

Home page: In here, we can type something to generate a QR code: Burp Suite HTTP history: When the "Generate" button is clicked, it'll send a POST request to /generate, with JSON data of our input. If no error occurred, it'll response us with a JSON data, in code key, it has the QR code image in base64 encoded, in data, it has our input. We can scan the QR code via a Linux command zbarimg: As excepted, it has our input's data. Now, let's look at the source code! In src/index.js, we can view the

```bash
class QRCode {
    constructor(value, defaultLength){
        this.value = value
        this.defaultLength = defaultLength
    }

    async getImage(){
        if(!this.value){
            // Use 'fortune' to generate a random funny line, based on the input size
            try {
                this.value = await execFortune(this.defaultLength)
            } catch (error) {
                this.value = 'Error while getting a funny line'
            }
        }
        return await qrcode.toDataURL(this.value).catch(err => 'error:(')
    }
}
```

**Expected:** ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/QRDoor-Code)-[2023.05.06|12:08:26(HKT)] └> file source.tar source.tar: POSIX tar archive ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/QRDoor-Code)-[2023.05.06|12:08:28(HKT)] └> tar xf source.tar ┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Web/QRDoor-Code)-[2023.05.06|12:08:37(HKT)] └> ls -lah source total 32K drwxr-xr-x 4 siunam nam 4.0K Feb 1 04:46 . drwxr-xr-x 3 siunam nam 4.0K May 6 12:08 .. -rwxr-xr-x 1 siunam nam 192 Feb 1 04:46 docker-compose.yml -

## Placeholders to review

`HKT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
