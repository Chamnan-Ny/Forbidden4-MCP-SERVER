# Sort It Out

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8C2CD158648E3CF9`
> Repository: siunam321/CTF-Writeups
> Original path: Grey-Cat-The-Flag-2023-Qualifiers/Web/Sort-It-Out/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Grey-Cat-The-Flag-2023-Qualifiers/Web/Sort-It-Out/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `command_injection`
**Platform:** Grey Cat The Flag 2023 Qualifiers
**Difficulty:** 

## Description

21 solves / 428 points Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Concept

21 solves / 428 points Overall difficulty for me (From 1-10 stars): ★★★★★★★★★★

## Objective

Reproduce the documented solution for Sort It Out and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Enumeration (command 2)
- Enumeration (command 3)

## Tools

file, john, docker

## Phases

### enumeration: Enumeration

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

**Expected:** <?php
[...]
function bubbleSort($arr) {
[...]
function selectionSort($arr) {
[...]
function insertionSort($arr) {
[...]
function mergeSort($arr) {
[...]
function merge($left, $right) {
[...]
function quickSort($arr) {
[...]
function heapSort($arr) {
[...]
function heapify(&$arr, $n, $i) {
[...]
if (isset($_POST['filename'])) {
    $filename = $_POST['filename'];
    $contents = file_get_contents($filename);
    $arr = explode("\n", $contents);

    // god i wish there was an easier way to do this
    $arr_copy = $arr;
    $start = microtime(true);
    sort($arr_copy);
    $end = microtime(true);
    $sort_time = $end - $start;

    [...]
    $arr_copy = bubbleSort($arr_copy);
    [...]

    [...]
    $arr_copy = selectionSort($arr_copy);
    [...]

    [...]
    $arr_copy = insertionSort($arr_copy);
    [...]

    [...]
    $arr_copy = mergeSort($arr_copy);
    [...]

    [...]
    $arr_copy = quickSort($arr_copy);
    [...]

    [...]
    $arr_copy = heapSort($arr_copy);
    [...]
   
...
<?php
[...]
    $filename = $_POST['filename'];
    $contents = file_get_contents($filename);
    $arr = explode("\n", $contents);
    [...]
    $start = microtime(true);
    exec("sort " . escap

### enumeration: Enumeration (command 2)

Home page: In here, we can choose a file to shuffle, which is doing a sorting algorithm. When we submit a file, it returns 10 sorting algorithm's time. In this challenge, we can download a file: In dist/readflag.c, it's a C programe that reads the flag: That being said, this challenge requires Remote Code Execution (RCE), and get an interactive shell to read the flag. dist/src/*.txt: In dist/src/index.php, we see the web application's main logic. When the POST parameter filename is provided, it'

```c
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

**Expected:** <?php
[...]
function bubbleSort($arr) {
[...]
function selectionSort($arr) {
[...]
function insertionSort($arr) {
[...]
function mergeSort($arr) {
[...]
function merge($left, $right) {
[...]
function quickSort($arr) {
[...]
function heapSort($arr) {
[...]
function heapify(&$arr, $n, $i) {
[...]
if (isset($_POST['filename'])) {
    $filename = $_POST['filename'];
    $contents = file_get_contents($filename);
    $arr = explode("\n", $contents);

    // god i wish there was an easier way to do this
    $arr_copy = $arr;
    $start = microtime(true);
    sort($arr_copy);
    $end = microtime(true);
    $sort_time = $end - $start;

    [...]
    $arr_copy = bubbleSort($arr_copy);
    [...]

    [...]
    $arr_copy = selectionSort($arr_copy);
    [...]

    [...]
    $arr_copy = insertionSort($arr_copy);
    [...]

    [...]
    $arr_copy = mergeSort($arr_copy);
    [...]

    [...]
    $arr_copy = quickSort($arr_copy);
    [...]

    [...]
    $arr_copy = heapSort($arr_copy);
    [...]
   
...
<?php
[...]
    $filename = $_POST['filename'];
    $contents = file_get_contents($filename);
    $arr = explode("\n", $contents);
    [...]
    $start = microtime(true);
    exec("sort " . escap

### enumeration: Enumeration (command 3)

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

**Expected:** <?php
[...]
function bubbleSort($arr) {
[...]
function selectionSort($arr) {
[...]
function insertionSort($arr) {
[...]
function mergeSort($arr) {
[...]
function merge($left, $right) {
[...]
function quickSort($arr) {
[...]
function heapSort($arr) {
[...]
function heapify(&$arr, $n, $i) {
[...]
if (isset($_POST['filename'])) {
    $filename = $_POST['filename'];
    $contents = file_get_contents($filename);
    $arr = explode("\n", $contents);

    // god i wish there was an easier way to do this
    $arr_copy = $arr;
    $start = microtime(true);
    sort($arr_copy);
    $end = microtime(true);
    $sort_time = $end - $start;

    [...]
    $arr_copy = bubbleSort($arr_copy);
    [...]

    [...]
    $arr_copy = selectionSort($arr_copy);
    [...]

    [...]
    $arr_copy = insertionSort($arr_copy);
    [...]

    [...]
    $arr_copy = mergeSort($arr_copy);
    [...]

    [...]
    $arr_copy = quickSort($arr_copy);
    [...]

    [...]
    $arr_copy = heapSort($arr_copy);
    [...]
   
...
<?php
[...]
    $filename = $_POST['filename'];
    $contents = file_get_contents($filename);
    $arr = explode("\n", $contents);
    [...]
    $start = microtime(true);
    exec("sort " . escap

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Grey-Cat-The-Flag-2023-Qualifiers/Web/Sort-It-Out/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Grey-Cat-The-Flag-2023-Qualifiers/Web/Sort-It-Out/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
