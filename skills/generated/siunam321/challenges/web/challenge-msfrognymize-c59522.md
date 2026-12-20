---
id: challenge-msfrognymize-c59522
name: msfrognymize
description: Contributor: @siunam Solved by: @flocto 64 solves / 147 points Author: jazzpizazz Overall difficulty for me (From 1-10 stars): ★★★☆☆☆☆☆☆☆
category: web
triggers: [msfrognymize, lfi, corctf 2023]
tools: [burpsuite, python, file, cyberchef]
artifacts: [.png, .txt, .conf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-8adcacd44ce1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# msfrognymize

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-8adcacd44ce1.json` (`TECH-CE39D43E5DEF271D`)
**Source validation:** `imported`

## When to use

- msfrognymize
- lfi
- corCTF 2023

## Steps

### 1. Enumeration

Home page: In the index page (/), we can upload some images. Let's try to upload one: Our uploaded image's faces has been anonymized by frogs to a certain degrees. Burp Suite HTTP history: When we uploaded an image, it'll send a POST request to / with name=file, filename, Content-Type: image/jpeg, and the raw bytes of the image. Once the processing is finished, it'll redirect us to /anonymized/.png. In this challenge, we can download a file: Dockerfile: The flag file is in /flag.txt. After fumbl

```bash
FROM python:3.9

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1-mesa-glx \
    redis-server \
    supervisor \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY Pipfile Pipfile.lock /app/

RUN pip install pipenv && \
    pipenv install --system --deploy --ignore-pipfile

COPY . /app

RUN mv flag.txt /

EXPOSE 4444

COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf

CMD ["supervisord", "-c", "/etc/supervisor/conf.d/supervisord.conf"]
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/corCTF-2023/web/msfrognymize)-[2023.07.31|14:04:44(HKT)] └> file msfrognymize.tar.gz msfrognymize.tar.gz: gzip compressed data, from Unix, original size modulo 2^32 101867520 ┌[siunam♥Mercury]-(~/ctf/corCTF-2023/web/msfrognymize)-[2023.07.31|14:04:46(HKT)] └> tar xf msfrognymize.tar.gz ┌[siunam♥Mercury]-(~/ctf/corCTF-2023/web/msfrognymize)-[2023.07.31|14:04:54(HKT)] └> ls -lah msfrognymize total 88K drwxr-xr-x 7 siunam nam 4.0K Jul 26 17:15 . drwxr-xr-x 3 siunam nam 4.0K

### 2. Enumeration (command 2)

Home page: In the index page (/), we can upload some images. Let's try to upload one: Our uploaded image's faces has been anonymized by frogs to a certain degrees. Burp Suite HTTP history: When we uploaded an image, it'll send a POST request to / with name=file, filename, Content-Type: image/jpeg, and the raw bytes of the image. Once the processing is finished, it'll redirect us to /anonymized/.png. In this challenge, we can download a file: Dockerfile: The flag file is in /flag.txt. After fumbl

```python
@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        file = request.files['file']
        if file:
            try:
                img = Image.open(file)
                if img.format != "JPEG":
                    return "Please upload a valid JPEG image.", 400

                exif_data = img._getexif()
                encrypted_exif = None
                if exif_data:
                    encrypted_exif = piexif.dump(encrypt_exif_data(exif_data))
                filename = secure_filename(file.filename)
                temp_path = os.path.join(tempfile.gettempdir(), filename)
                img.save(temp_path)

                unique_id = str(uuid.uuid4())
                new_file_path = os.path.join(UPLOAD_FOLDER, f"{unique_id}.png")
                process_image.apply_async(args=[temp_path, new_file_path, encrypted_exif])

                return render_template("processing.html", image_url=f"/anonymized/{unique_id}.png")

            except Exception as e:
                return f"Error: {e}", 400

    return render_template("index.html")
```

**Expected:** ┌[siunam♥Mercury]-(~/ctf/corCTF-2023/web/msfrognymize)-[2023.07.31|14:04:44(HKT)] └> file msfrognymize.tar.gz msfrognymize.tar.gz: gzip compressed data, from Unix, original size modulo 2^32 101867520 ┌[siunam♥Mercury]-(~/ctf/corCTF-2023/web/msfrognymize)-[2023.07.31|14:04:46(HKT)] └> tar xf msfrognymize.tar.gz ┌[siunam♥Mercury]-(~/ctf/corCTF-2023/web/msfrognymize)-[2023.07.31|14:04:54(HKT)] └> ls -lah msfrognymize total 88K drwxr-xr-x 7 siunam nam 4.0K Jul 26 17:15 . drwxr-xr-x 3 siunam nam 4.0K

### 3. Exploitation

But first, we need to bypass the .. filter. According to urllib.parse library's documentation, unquote() URL decode only *one layer*. That being said, we can bypass the .. filter by double URL encoding!! According to os.path.join() documentation: "If a segment is an absolute path (which on Windows requires both a drive and a root), then all previous segments are ignored and joining continues from the absolute path segment." That being said, we can double URL encode / (%252F): (From CyberChefURL_ Documented artifact: %252F -> %2F -> /

**Expected:** ┌[siunam♥Mercury]-(~/ctf/corCTF-2023/web/msfrognymize)-[2023.07.31|17:00:45(HKT)] └> python3 [...] >>> import os >>> os.path.join('uploads/', '/flag.txt') '/flag.txt' >>> os.path.join('uploads/', 'flag.txt') 'uploads/flag.txt'

## Placeholders to review

`FROM`, `RUN`, `WORKDIR`, `COPY`, `EXPOSE`, `CMD`, `GET`, `POST`, `UPLOAD_FOLDER`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
