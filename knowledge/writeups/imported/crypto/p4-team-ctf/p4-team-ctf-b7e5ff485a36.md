# DES (Crypto 500)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB1629CBD39DB97D`
> Repository: p4-team/ctf
> Original path: 2016-11-17-qiwi-2016/des/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/des/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2016 11 17 Qiwi 2016
**Difficulty:** 

## Description

Public 2016 11 17 qiwi 2016 write-up for DES (Crypto 500).

## Concept

Public 2016 11 17 qiwi 2016 write-up for DES (Crypto 500).

## Objective

Reproduce the documented solution for DES (Crypto 500) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
AiEjLYxiRUlgG+OYaYje5HOwvS8UFegdXRrCsIiy6pBH67fDvGbLF/gtZihyW7WYVOrsi7/N1sgaVUBU/VW1NwEOrOhguZZfP5T7Gw88sMx9KFepLfsjOLPKKVUuMbVu6Lno0FJjbU+7ft1VtdsQhAh1Lc91SDcduoI3J1FwffwwEwy1L7FKjg14LZ9fgaMF5c43T8avL+bpOBDFHiPzK1Mwv4ftVt6k5UV13cPV3VLm+Jx7Q/7LLamyQLLUU0O1pcKZOHi7oYPngpFh7VmIPIJwCsmoCAyt8+yC/uqNgpfUoD0SHfG7tvz7F8sZKL6RfezLvFN++8B+rs+6AGOiSHCmnGbO4PNcOdZfWP4lYZQRIZ/DTN4ntg==

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import base64
import string
from Crypto.Cipher import DES, Blowfish
from multiprocessing import freeze_support
from src.crypto_commons.brute.brute import brute

def is_printable(decrypted):
    for i in range(len(decrypted)):
        if decrypted[i] not in string.printable:
            return False
    return True

def combine(partials):
    results = {}
    for partial in partials:
        for key, value in partial.items():
            results[key] = value
    return results

def worker_blowfish(data):
    first, payload = data
    results = {}
    for i in range(10000000):
        key = str(first) + '{:07}'.format(i)
        e = Blowfish.new(key)
        decrypted = e.decrypt(payload)[8:]
        try:
            if is_printable(decrypted[:-8]):
                real_data = base64.b64decode(decrypted)[8:]
                results[key] = real_data
                print('potential match ', key, real_data)
        except:
            pass
    return results

def worker_des(data):
    first, payload = data
    results = {}
    for i in range(10000000):
        key = str(first) + '{:07}'.format(i)
        e = DES.new(key)
        decrypted = e.decrypt(payload)[8:]
        if is_printable(decrypted[:-8]):
            results[key] = decrypted
            print('potential flag ', key, decrypted)
    return results

def main():
    cipher = base64.b64decode(
        'AiEjLYxiRUlgG+OYaYje5HOwvS8UFegdXRrCsIiy6pBH67fDvGbLF/gtZihyW7WYVOrsi7/N1sgaVUBU/VW1NwEOrOhguZZfP5T7Gw88sMx9KFepLfsjOLPKKVUuMbVu6Lno0FJjbU+7ft1VtdsQhAh1Lc91SDcduoI3J1FwffwwEwy1L7FKjg14LZ9fgaMF5c43T8avL+bpOBDFHiPzK1Mwv4ftVt6k5UV13cPV3VLm+Jx7Q/7LLamyQLLUU0O1pcKZOHi7oYPngpFh7VmIPIJwCsmoCAyt8+yC/uqNgpfUoD0SHfG7tvz7F8sZKL6RfezLvFN++8B+rs+6AGOiSHCmnGbO4PNcOdZfWP4lYZQRIZ/DTN4ntg==')
    data = [(i, cipher) for i in range(10)]
    partials = brute(worker_blowfish, data, 10)
    candidates = combine(partials)
    print(candidates)

    for candidate_key, candidate_value in candidates.items():
        data = [(i, candidate_value) for i in range(10)]
        partials = brute(worker_des, data, 10)
        print(combine(partials))

if __name__ == '__main__':
    freeze_support()
    main()
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
import multiprocessing

def brute(worker, data_list, processes=8):
    """
    Run multiprocess workers
    :param worker: worker function
    :param data_list: data to distribute between workers, one entry per worker
    :param processes: number of parallel processes
    :return: list of worker return values
    """
    pool = multiprocessing.Pool(processes=processes)
    return pool.map(worker, data_list)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** ZeroNights is a perfect place to discuss new attack methods and threats. It shows ways to attack and defend to its guests, and suggests unorthodox approach to cybersecurity problems solving.

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
AiEjLYxiRUlgG+OYaYje5HOwvS8UFegdXRrCsIiy6pBH67fDvGbLF/gtZihyW7WYVOrsi7/N1sgaVUBU/VW1NwEOrOhguZZfP5T7Gw88sMx9KFepLfsjOLPKKVUuMbVu6Lno0FJjbU+7ft1VtdsQhAh1Lc91SDcduoI3J1FwffwwEwy1L7FKjg14LZ9fgaMF5c43T8avL+bpOBDFHiPzK1Mwv4ftVt6k5UV13cPV3VLm+Jx7Q/7LLamyQLLUU0O1pcKZOHi7oYPngpFh7VmIPIJwCsmoCAyt8+yC/uqNgpfUoD0SHfG7tvz7F8sZKL6RfezLvFN++8B+rs+6AGOiSHCmnGbO4PNcOdZfWP4lYZQRIZ/DTN4ntg==

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
import base64
import string
from Crypto.Cipher import DES, Blowfish
from multiprocessing import freeze_support
from src.crypto_commons.brute.brute import brute

def is_printable(decrypted):
    for i in range(len(decrypted)):
        if decrypted[i] not in string.printable:
            return False
    return True

def combine(partials):
    results = {}
    for partial in partials:
        for key, value in partial.items():
            results[key] = value
    return results

def worker_blowfish(data):
    first, payload = data
    results = {}
    for i in range(10000000):
        key = str(first) + '{:07}'.format(i)
        e = Blowfish.new(key)
        decrypted = e.decrypt(payload)[8:]
        try:
            if is_printable(decrypted[:-8]):
                real_data = base64.b64decode(decrypted)[8:]
                results[key] = real_data
                print('potential match ', key, real_data)
        except:
            pass
    return results

def worker_des(data):
    first, payload = data
    results = {}
    for i in range(10000000):
        key = str(first) + '{:07}'.format(i)
        e = DES.new(key)
        decrypted = e.decrypt(payload)[8:]
        if is_printable(decrypted[:-8]):
            results[key] = decrypted
            print('potential flag ', key, decrypted)
    return results

def main():
    cipher = base64.b64decode(
        'AiEjLYxiRUlgG+OYaYje5HOwvS8UFegdXRrCsIiy6pBH67fDvGbLF/gtZihyW7WYVOrsi7/N1sgaVUBU/VW1NwEOrOhguZZfP5T7Gw88sMx9KFepLfsjOLPKKVUuMbVu6Lno0FJjbU+7ft1VtdsQhAh1Lc91SDcduoI3J1FwffwwEwy1L7FKjg14LZ9fgaMF5c43T8avL+bpOBDFHiPzK1Mwv4ftVt6k5UV13cPV3VLm+Jx7Q/7LLamyQLLUU0O1pcKZOHi7oYPngpFh7VmIPIJwCsmoCAyt8+yC/uqNgpfUoD0SHfG7tvz7F8sZKL6RfezLvFN++8B+rs+6AGOiSHCmnGbO4PNcOdZfWP4lYZQRIZ/DTN4ntg==')
    data = [(i, cipher) for i in range(10)]
    partials = brute(worker_blowfish, data, 10)
    candidates = combine(partials)
    print(candidates)

    for candidate_key, candidate_value in candidates.items():
        data = [(i, candidate_value) for i in range(10)]
        partials = brute(worker_des, data, 10)
        print(combine(partials))

if __name__ == '__main__':
    freeze_support()
    main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-11-17-qiwi-2016/des/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-11-17-qiwi-2016/des/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
