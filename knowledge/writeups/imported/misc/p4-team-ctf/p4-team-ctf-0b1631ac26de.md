# misc 75 flaghunter

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0914930B7341524D`
> Repository: p4-team/ctf
> Original path: 2015-10-10-asisfin/misc_75_flaghunter/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-10-asisfin/misc_75_flaghunter/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2015 10 10 Asisfin
**Difficulty:** 

## Description

ENG Wchodzimy pod podany w zadnaniu link i widzimy: Możemy kliknąć na kraj na mapie w wyniku czemu uzyskujemy jedną z dwóch odpowiedzi. Jeśli klinęliśmy w kraj w którym jesteśmy (z którego mamy IP): Jeśli klinięmy w inny kraj: Postanawiamy więc spróbować zebrać wszystkie możliwe kody, bo domyślamy się, że są potrzebne do uzyskania flagi. Robimy to za pomocą prostego skryptu: kod uruchamia się w 30 wątkach każdy pobiera z listy serwerów proxy (skomponowanej z google w kilka minut) jeden adres pinguje go żeby upewnić się, że działa pobiera z whois informacje o kraju dla tego proxy jeśli nie mamy jeszcze na liście kodu dla tego kraju to wysyłamy zapytanie symulujące klikniecie w ten kraj na map

## Concept

ENG Wchodzimy pod podany w zadnaniu link i widzimy: Możemy kliknąć na kraj na mapie w wyniku czemu uzyskujemy jedną z dwóch odpowiedzi. Jeśli klinęliśmy w kraj w którym jesteśmy (z którego mamy IP): Jeśli klinięmy w inny kraj: Postanawiamy więc spróbować zebrać wszystkie możliwe kody, bo domyślamy się, że są potrzebne do uzyskania flagi. Robimy to za pomocą prostego skryptu: kod uruchamia się w 30 wątkach każdy pobiera z listy serwerów proxy (skomponowanej z google w kilka minut) jeden adres pinguje go żeby upewnić się, że działa pobiera z whois informacje o kraju dla tego proxy jeśli nie mamy jeszcze na liście kodu dla tego kraju to wysyłamy zapytanie symulujące klikniecie w ten kraj na map

## Objective

Reproduce the documented solution for misc 75 flaghunter and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL
- ENG version

## Tools

python, file, whois

## Phases

### analysis: PL

ENG Wchodzimy pod podany w zadnaniu link i widzimy: Możemy kliknąć na kraj na mapie w wyniku czemu uzyskujemy jedną z dwóch odpowiedzi. Jeśli klinęliśmy w kraj w którym jesteśmy (z którego mamy IP): Jeśli klinięmy w inny kraj: Postanawiamy więc spróbować zebrać wszystkie możliwe kody, bo domyślamy się, że są potrzebne do uzyskania flagi. Robimy to za pomocą prostego skryptu: kod uruchamia się w 30 wątkach każdy pobiera z listy serwerów proxy (skomponowanej z google w kilka minut) jeden adres pin

```python
from Queue import Queue
import codecs
import os
import threading
import urllib
import urllib2
import re
import subprocess

results = {}
url = "http://flaghunt.asis-ctf.ir/a.php"

def test_proxy(proxy):
    try:
        proxy = proxy.strip()
        proxy_host = proxy[:proxy.find(":")]
        ping_response = os.system("ping -n 1 " + proxy_host + " > NUL")
        if ping_response == 0:
            whois = subprocess.check_output("whois " + proxy_host, stderr=subprocess.STDOUT)
            pattern = re.compile("country:\s*(.*)\n")
            country_code = pattern.findall(whois.lower())[0].upper()
            if country_code not in results:
                params = {'code': country_code}
                encoded_params = urllib.urlencode(params)
                urllib2.install_opener(
                    urllib2.build_opener(
                        urllib2.ProxyHandler({'http': proxy})
                    )
                )
                f = urllib2.urlopen(url, encoded_params)
                response = f.read()
                if "long distance calls" not in response:
                    results[country_code] = response
                    print(proxy + " " + country_code + " " + response)
    except:
        pass
        # probably some problem with whois response

def worker():
    while True:
        proxy = q.get()
        test_proxy(proxy)
        q.task_done()
        if q.unfinished_tasks % 100 == 0:
            print("left to process " + str(q.unfinished_tasks))

with codecs.open("proxy.txt") as file:
    q = Queue()
    for i in range(30):
        thread = threading.Thread(target=worker)
        thread.daemon = True
        thread.start()
    for proxy in file.readlines():
        q.put(proxy)
    q.join()
    print(results)
```

### analysis: ENG version

We go to the designated webpage to find: We can click on a country on the map and we can get one of two answers: If we clicked on a country where we are (where out IP is from): If we click any other country: So we start off by trying to collect all the codes, since we suspect that we will need those for the flag. We do this with a simple script: the code is running in 30 threads each one takes an address from proxy servers list (compiled from google in a couple of minutes) pings the proxy to mak

```python
from Queue import Queue
import codecs
import os
import threading
import urllib
import urllib2
import re
import subprocess

results = {}
url = "http://flaghunt.asis-ctf.ir/a.php"

def test_proxy(proxy):
    try:
        proxy = proxy.strip()
        proxy_host = proxy[:proxy.find(":")]
        ping_response = os.system("ping -n 1 " + proxy_host + " > NUL")
        if ping_response == 0:
            whois = subprocess.check_output("whois " + proxy_host, stderr=subprocess.STDOUT)
            pattern = re.compile("country:\s*(.*)\n")
            country_code = pattern.findall(whois.lower())[0].upper()
            if country_code not in results:
                params = {'code': country_code}
                encoded_params = urllib.urlencode(params)
                urllib2.install_opener(
                    urllib2.build_opener(
                        urllib2.ProxyHandler({'http': proxy})
                    )
                )
                f = urllib2.urlopen(url, encoded_params)
                response = f.read()
                if "long distance calls" not in response:
                    results[country_code] = response
                    print(proxy + " " + country_code + " " + response)
    except:
        pass
        # probably some problem with whois response

def worker():
    while True:
        proxy = q.get()
        test_proxy(proxy)
        q.task_done()
        if q.unfinished_tasks % 100 == 0:
            print("left to process " + str(q.unfinished_tasks))

with codecs.open("proxy.txt") as file:
    q = Queue()
    for i in range(30):
        thread = threading.Thread(target=worker)
        thread.daemon = True
        thread.start()
    for proxy in file.readlines():
        q.put(proxy)
    q.join()
    print(results)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2015-10-10-asisfin/misc_75_flaghunter/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2015-10-10-asisfin/misc_75_flaghunter/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
