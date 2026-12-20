---
id: challenge-zoo-feedback-form-746f51
name: zoo feedback form
description: Solved by: @siunam 693 solves / 100 points Author: @richighimi Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: web
triggers: [zoo feedback form, xxe, downunderctf 2024, zoo, feedback, form]
tools: [burpsuite, python, file]
artifacts: [.zip, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-dca665d5b0f1
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# zoo feedback form

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-dca665d5b0f1.json` (`TECH-E72CA68BF26A25B3`)
**Source validation:** `imported`

## When to use

- zoo feedback form
- xxe
- DownUnderCTF 2024

## Steps

### 1. Enumeration

Index page: In here, we can submit feedback to the Zoo. Let's try to submit some random inputs: Burp Suite HTTP history: When we clicked the "Submit Feedback" button, it'll send a POST request to / with an XML body data. There's not much we can do in here! Let's read this web application's source code! In this challenge, we can download a file: After reviewing the source code, we have the following findings: 1. This web application uses Python's Flask web application framework and XML to handle

```bash
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2024/web/zoo-feedback-form)-[2024.07.08|16:14:01(HKT)]
└> file zoo-feedback-form.zip
zoo-feedback-form.zip: Zip archive data, at least v1.0 to extract, compression method=store
┌[siunam♥Mercury]-(~/ctf/DownUnderCTF-2024/web/zoo-feedback-form)-[2024.07.08|16:14:02(HKT)]
└> unzip zoo-feedback-form.zip
Archive:  zoo-feedback-form.zip
   creating: zoo-feedback-form/
  inflating: zoo-feedback-form/Dockerfile
   creating: zoo-feedback-form/main-app/
 extracting: zoo-feedback-form/main-app/flag.txt
   creating: zoo-feedback-form/main-app/static/
  inflating: zoo-feedback-form/main-app/static/styles.css
   creating: zoo-feedback-form/main-app/templates/
  inflating: zoo-feedback-form/main-app/templates/index.html
  inflating: zoo-feedback-form/main-app/app.py
  inflating: zoo-feedback-form/requirements.txt
```

### 2. Enumeration (command 2)

Index page: In here, we can submit feedback to the Zoo. Let's try to submit some random inputs: Burp Suite HTTP history: When we clicked the "Submit Feedback" button, it'll send a POST request to / with an XML body data. There's not much we can do in here! Let's read this web application's source code! In this challenge, we can download a file: After reviewing the source code, we have the following findings: 1. This web application uses Python's Flask web application framework and XML to handle

```python
from flask import Flask, request, render_template_string, render_template
from lxml import etree

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        xml_data = request.data
        try:
            parser = etree.XMLParser(resolve_entities=True)
            root = etree.fromstring(xml_data, parser=parser)
        except etree.XMLSyntaxError as e:
            return render_template_string('Error parsing XML: {{ error }}', error=str(e))
        feedback_element = root.find('feedback')
        if feedback_element is not None:
            feedback = feedback_element.text
            return render_template_string('Feedback sent to the Emus: {{ feedback }}', feedback=feedback)
        else:
            return render_template_string('Invalid XML format: feedback element not found')

    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
```

### 3. Exploitation

With the above knowledge, we can try to exploit the XXE vulnerability to read arbitrary file from the server's filesystem with the following payload: In this payload, we defines an external entity called &xxe; with the value of file /etc/passwd. Let's try the above payload! Nice! It worked! Let's read the flag file this time! But wait, where's the flag file location? If we look at zoo-feedback-form/Dockerfile, the web application's directory is at /app (WORKDIR /app): Hence, the flag file is at Documented artifact: ]> &xxe;

### 4. Exploitation (command 2)

With the above knowledge, we can try to exploit the XXE vulnerability to read arbitrary file from the server's filesystem with the following payload: In this payload, we defines an external entity called &xxe; with the value of file /etc/passwd. Let's try the above payload! Nice! It worked! Let's read the flag file this time! But wait, where's the flag file location? If we look at zoo-feedback-form/Dockerfile, the web application's directory is at /app (WORKDIR /app): Hence, the flag file is at

```bash
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY main-app/ .

EXPOSE 80

CMD [ "python", "app.py" ]
```

### 5. Exploitation (command 3)

With the above knowledge, we can try to exploit the XXE vulnerability to read arbitrary file from the server's filesystem with the following payload: In this payload, we defines an external entity called &xxe; with the value of file /etc/passwd. Let's try the above payload! Nice! It worked! Let's read the flag file this time! But wait, where's the flag file location? If we look at zoo-feedback-form/Dockerfile, the web application's directory is at /app (WORKDIR /app): Hence, the flag file is at Documented artifact: ]> &xxe;

## Placeholders to review

`HKT`, `GET`, `POST`, `FROM`, `WORKDIR`, `COPY`, `RUN`, `EXPOSE`, `CMD`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
