# zoo feedback form

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E72CA68BF26A25B3`
> Repository: siunam321/CTF-Writeups
> Original path: DownUnderCTF-2024/web/zoo-feedback-form/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2024/web/zoo-feedback-form/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** DownUnderCTF 2024
**Difficulty:** 

## Description

Solved by: @siunam 693 solves / 100 points Author: @richighimi Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Solved by: @siunam 693 solves / 100 points Author: @richighimi Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for zoo feedback form and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Exploitation
- Exploitation (command 2)

## Tools

burpsuite, python, file

## Phases

### enumeration: Enumeration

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

### enumeration: Enumeration (command 2)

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

### exploitation: Exploitation

With the above knowledge, we can try to exploit the XXE vulnerability to read arbitrary file from the server's filesystem with the following payload: In this payload, we defines an external entity called &xxe; with the value of file /etc/passwd. Let's try the above payload! Nice! It worked! Let's read the flag file this time! But wait, where's the flag file location? If we look at zoo-feedback-form/Dockerfile, the web application's directory is at /app (WORKDIR /app): Hence, the flag file is at

Documented artifact:

]>

    &xxe;

### exploitation: Exploitation (command 2)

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

### exploitation: Exploitation (command 3)

With the above knowledge, we can try to exploit the XXE vulnerability to read arbitrary file from the server's filesystem with the following payload: In this payload, we defines an external entity called &xxe; with the value of file /etc/passwd. Let's try the above payload! Nice! It worked! Let's read the flag file this time! But wait, where's the flag file location? If we look at zoo-feedback-form/Dockerfile, the web application's directory is at /app (WORKDIR /app): Hence, the flag file is at

Documented artifact:

]>

    &xxe;

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `DownUnderCTF-2024/web/zoo-feedback-form/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DownUnderCTF-2024/web/zoo-feedback-form/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
