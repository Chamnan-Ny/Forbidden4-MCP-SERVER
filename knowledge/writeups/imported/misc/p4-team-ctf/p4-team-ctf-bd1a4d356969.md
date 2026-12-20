# yacs2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A995A7233320BE7`
> Repository: p4-team/ctf
> Original path: 2016-03-26-volga2016-quals/yacs2/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-26-volga2016-quals/yacs2/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 03 26 Volga 2016 Quals
**Difficulty:** 

## Description

ENG PL The task looks very similar to the one from last year - we have a captcha recorded in a .wav file. The captcha contains only numbers. We are supposed to solve 3000 of them to get the flag. Apart from that the captcha is distorted by a constant background noise. Example: captcha We solved this with very little effort, using solver we developed last year. The fun part is that this solver was not good enough last year and we had to make a different one, but this time it worked out-of-the-box. Instead of trying to remove the noise and then match some byte patterns for numbers, we just used Google Speech Recognition :) So we just download the captcha, solve it, send response and repeat thi

## Concept

ENG PL The task looks very similar to the one from last year - we have a captcha recorded in a .wav file. The captcha contains only numbers. We are supposed to solve 3000 of them to get the flag. Apart from that the captcha is distorted by a constant background noise. Example: captcha We solved this with very little effort, using solver we developed last year. The fun part is that this solver was not good enough last year and we had to make a different one, but this time it worked out-of-the-box. Instead of trying to remove the noise and then match some byte patterns for numbers, we just used Google Speech Recognition :) So we just download the captcha, solve it, send response and repeat thi

## Objective

Reproduce the documented solution for yacs2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- YACS2 - yet another captcha solver (PPC)
- YACS2 - yet another captcha solver (PPC) (command 2)

## Tools

python, file

## Phases

### exploitation: YACS2 - yet another captcha solver (PPC)

ENG PL The task looks very similar to the one from last year - we have a captcha recorded in a .wav file. The captcha contains only numbers. We are supposed to solve 3000 of them to get the flag. Apart from that the captcha is distorted by a constant background noise. Example: captcha We solved this with very little effort, using solver we developed last year. The fun part is that this solver was not good enough last year and we had to make a different one, but this time it worked out-of-the-box

```python
import codecs
import os
import urllib
import urllib2
import speech_recognition as sr

url = 'http://yacst2.2016.volgactf.ru:8090/captcha'

opener = urllib2.build_opener()
opener.addheaders.append(('Cookie', 'JSESSIONID=s4Re0bJa4po1O8wPS9yGxF9FKxO4afQEnJbhhjiZ'))

post_opener = urllib2.build_opener(urllib2.HTTPHandler())
post_opener.addheaders.append(('Cookie', 'JSESSIONID=s4Re0bJa4po1O8wPS9yGxF9FKxO4afQEnJbhhjiZ'))

def download_wav():
    wav = opener.open(url).read()
    with codecs.open("captcha.wav", mode="wb") as output:
        output.write(wav)

def convert_to_speech2():
    r = sr.Recognizer()
    with sr.WavFile('captcha.wav') as source:
        audio = r.record(source)
        return r.recognize(audio)

def send_response(result):
    try:
        data = urllib.urlencode({'captcha': result})
        return post_opener.open(url, data=data).read()
    except:
        pass

def removeFile():
    os.remove("captcha.wav")

def main():
    for i in range(3000):
        try:
            print(i)
            download_wav()
            result = convert_to_speech2()
            print(result)
            removeFile()
            response = send_response(result)
        except:
            pass

main()
```

### exploitation: YACS2 - yet another captcha solver (PPC) (command 2)

ENG PL The task looks very similar to the one from last year - we have a captcha recorded in a .wav file. The captcha contains only numbers. We are supposed to solve 3000 of them to get the flag. Apart from that the captcha is distorted by a constant background noise. Example: captcha We solved this with very little effort, using solver we developed last year. The fun part is that this solver was not good enough last year and we had to make a different one, but this time it worked out-of-the-box

```python
import codecs
import os
import urllib
import urllib2
import speech_recognition as sr

url = 'http://yacst2.2016.volgactf.ru:8090/captcha'

opener = urllib2.build_opener()
opener.addheaders.append(('Cookie', 'JSESSIONID=s4Re0bJa4po1O8wPS9yGxF9FKxO4afQEnJbhhjiZ'))

post_opener = urllib2.build_opener(urllib2.HTTPHandler())
post_opener.addheaders.append(('Cookie', 'JSESSIONID=s4Re0bJa4po1O8wPS9yGxF9FKxO4afQEnJbhhjiZ'))

def download_wav():
    wav = opener.open(url).read()
    with codecs.open("captcha.wav", mode="wb") as output:
        output.write(wav)

def convert_to_speech2():
    r = sr.Recognizer()
    with sr.WavFile('captcha.wav') as source:
        audio = r.record(source)
        return r.recognize(audio)

def send_response(result):
    try:
        data = urllib.urlencode({'captcha': result})
        return post_opener.open(url, data=data).read()
    except:
        pass

def removeFile():
    os.remove("captcha.wav")

def main():
    for i in range(3000):
        try:
            print(i)
            download_wav()
            result = convert_to_speech2()
            print(result)
            removeFile()
            response = send_response(result)
        except:
            pass

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-03-26-volga2016-quals/yacs2/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-03-26-volga2016-quals/yacs2/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
