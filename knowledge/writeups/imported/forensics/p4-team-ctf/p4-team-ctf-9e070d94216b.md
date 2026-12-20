# CCLS (forensics, 31 solved, 146p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1F1860F319579605`
> Repository: p4-team/ctf
> Original path: 2018-07-28-real-world-quals/for_ccls/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-28-real-world-quals/for_ccls/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2018 07 28 Real World Quals
**Difficulty:** 

## Description

Public 2018 07 28 real world quals write-up for CCLS (forensics, 31 solved, 146p).

## Concept

Public 2018 07 28 real world quals write-up for CCLS (forensics, 31 solved, 146p).

## Objective

Reproduce the documented solution for CCLS (forensics, 31 solved, 146p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Ray said that the challenge "Leaf-Similar Trees" from last LeetCode Weekly was really same-fringe problem and wrote it in the form of coroutine which he learned from a Stanford friend. 
Can you decrypt the cache file dumped from a language server without reading the source code? 
The flag is not in the form of <REDACTED_FLAG>

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
int main(int argc, char** argv) {
    std::ifstream input("fringe.cc.blob");
    std::string data;
    input.seekg(0, std::ios::end);
    int size = input.tellg();
    data.reserve(size);
    input.seekg(0, std::ios::beg);
    data.assign((std::istreambuf_iterator(input)),
                 std::istreambuf_iterator());
    auto ptr = Deserialize(SerializeFormat::Binary, "bleh.cc", data, "", std::nullopt);
    if (ptr.get() == nullptr) {
        std::cerr ToString();
    return 0;
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
{
      "usr": 7704954053858737267,
      "detailed_name": "int b",
      "qual_name_offset": 4,
      "short_name_offset": 4,
      "short_name_size": 1,
      "hover": "",
      "comments": "flag is here",
      "declarations": [],
      "spell": "16:80-16:81|1935187987660993811|3|2",
      "extent": "16:76-16:81|1935187987660993811|3|0",
      "type": 52,
      "uses": [],
      "kind": 13,
      "storage": 0
    },

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
7704954053858737267, b
6003530916780244609, l
16409791255353764606,e
6774343172775664959, s
9373165262205917908, s
4461895420097840245, w
4956677364806259883, o
8339831579497412465, d
14097758609443653436,w
5793038454202862564, h
11799706060736637558,o
2689251791356110509, i
9707098551059601229, s
8289061585496345026, i
9726294037205706468, n
6655996420844398086, h
168502829666687781   k

## Source

- Repository: `p4-team/ctf`
- Path: `2018-07-28-real-world-quals/for_ccls/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-07-28-real-world-quals/for_ccls/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
