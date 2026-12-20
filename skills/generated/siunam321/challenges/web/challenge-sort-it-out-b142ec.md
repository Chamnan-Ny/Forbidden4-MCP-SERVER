---
id: challenge-sort-it-out-b142ec
name: Sort It Out
description: 21 solves / 428 points Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★
category: web
triggers: [sort it out, command_injection, grey cat the flag 2023 qualifiers, sort, out]
tools: [file, john, docker]
artifacts: [.zip, .yml, .txt]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: siunam321-ctf-writeups-9d63558f9e94
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Sort It Out

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-9d63558f9e94.json` (`TECH-8C2CD158648E3CF9`)
**Source validation:** `imported`

## When to use

- Sort It Out
- command_injection
- Grey Cat The Flag 2023 Qualifiers

## Steps

### 1. Enumeration

Home page: In here, we can choose a file to shuffle, which is doing a sorting algorithm. When we submit a file, it returns 10 sorting algorithm's time. In this challenge, we can download a file: In dist/readflag.c, it's a C programe that reads the flag: That being said, this challenge requires Remote Code Execution (RCE), and get an interactive shell to read the flag. dist/src/*.txt: In dist/src/index.php, we see the web application's main logic. When the POST parameter filename is provided, it'

```bash
┌[siunam♥earth]-(~/ctf/Grey-Cat-The-Flag-2023-Qualifiers/Web/Sort-It-Out)-[2023.05.21|13:25:51(HKT)]
└> file sort-it-out-dist.zip
sort-it-out-dist.zip: Zip archive data, at least v2.0 to extract, compression method=store
┌[siunam♥earth]-(~/ctf/Grey-Cat-The-Flag-2023-Qualifiers/Web/Sort-It-Out)-[2023.05.21|13:25:52(HKT)]
└> unzip sort-it-out-dist.zip
Archive:  sort-it-out-dist.zip
   creating: dist/
  inflating: dist/.dockerignore
  inflating: dist/docker-compose.yml
  inflating: dist/Dockerfile
 extracting: dist/flag
  inflating: dist/readflag.c
   creating: dist/src/
  inflating: dist/src/alice_in_wonderland.txt
  inflating: dist/src/index.php
  inflating: dist/src/quotes.txt
  inflating: dist/src/words_shuffled.txt
```

**Expected:** <?php [...] function bubbleSort($arr) { [...] function selectionSort($arr) { [...] function insertionSort($arr) { [...] function mergeSort($arr) { [...] function merge($left, $right) { [...] function quickSort($arr) { [...] function heapSort($arr) { [...] function heapify(&$arr, $n, $i) { [...] if (isset($_POST['filename'])) { $filename = $_POST['filename']; $contents = file_get_contents($filename); $arr = explode("\n", $contents); // god i wish there was an easier way to do this $arr_copy = $ar

### 2. Enumeration (command 2)

Home page: In here, we can choose a file to shuffle, which is doing a sorting algorithm. When we submit a file, it returns 10 sorting algorithm's time. In this challenge, we can download a file: In dist/readflag.c, it's a C programe that reads the flag: That being said, this challenge requires Remote Code Execution (RCE), and get an interactive shell to read the flag. dist/src/*.txt: In dist/src/index.php, we see the web application's main logic. When the POST parameter filename is provided, it'

```bash
#include 

int main() {
    FILE *fp;
    char flag[100];

    fp = fopen("/flag", "r");
    if (fp == NULL) {
        printf("Error opening file\n");
        return 1;
    }

    fgets(flag, 100, fp);
    printf("%s\n", flag);

    fclose(fp);
    return 0;
}
```

**Expected:** <?php [...] function bubbleSort($arr) { [...] function selectionSort($arr) { [...] function insertionSort($arr) { [...] function mergeSort($arr) { [...] function merge($left, $right) { [...] function quickSort($arr) { [...] function heapSort($arr) { [...] function heapify(&$arr, $n, $i) { [...] if (isset($_POST['filename'])) { $filename = $_POST['filename']; $contents = file_get_contents($filename); $arr = explode("\n", $contents); // god i wish there was an easier way to do this $arr_copy = $ar

### 3. Enumeration (command 3)

Home page: In here, we can choose a file to shuffle, which is doing a sorting algorithm. When we submit a file, it returns 10 sorting algorithm's time. In this challenge, we can download a file: In dist/readflag.c, it's a C programe that reads the flag: That being said, this challenge requires Remote Code Execution (RCE), and get an interactive shell to read the flag. dist/src/*.txt: In dist/src/index.php, we see the web application's main logic. When the POST parameter filename is provided, it'

```bash
┌[siunam♥earth]-(~/ctf/Grey-Cat-The-Flag-2023-Qualifiers/Web/Sort-It-Out)-[2023.05.21|13:29:20(HKT)]
└> head -n 5 dist/src/*.txt
==> dist/src/alice_in_wonderland.txt  dist/src/quotes.txt  dist/src/words_shuffled.txt <==
Ripley's
Wisconsinite
despicable
consortia
reunite
```

**Expected:** <?php [...] function bubbleSort($arr) { [...] function selectionSort($arr) { [...] function insertionSort($arr) { [...] function mergeSort($arr) { [...] function merge($left, $right) { [...] function quickSort($arr) { [...] function heapSort($arr) { [...] function heapify(&$arr, $n, $i) { [...] if (isset($_POST['filename'])) { $filename = $_POST['filename']; $contents = file_get_contents($filename); $arr = explode("\n", $contents); // god i wish there was an easier way to do this $arr_copy = $ar

## Placeholders to review

`HKT`, `FILE`, `NULL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
