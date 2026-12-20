# ccls fringe

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9BE68984F3C98646`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/RealWorldCTF-2018/ccls-fringe.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/RealWorldCTF-2018/ccls-fringe.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

ccls-fringe =========== The downloaded archive, contained a single file in .ccls-cache/@home@flag@/fringe.cc.blob. Upon inspecting the file, it looked like a binary file with a lot of C++ function and class names. It wasn't a ELF binary or anything of that sort, just simple binary data. Searching for ccls pointed us to https://github.com/MaskRay/ccls, and searching for blob in the repository, we find this: So, the file we're given is the serialized index cache of the ccls Language Server. The binary format is difficult to read, but if we can convert it to json, it can be much better. To do this, we clone the project and modify the main function to load the binary cache, parse it and print it as json. The output from this is a well formatted json file of the entire index: https://gist.github.com/amit15061999/<REDACTED_HASH> In this file, we notice 3 different main section

## Concept

ccls-fringe =========== The downloaded archive, contained a single file in .ccls-cache/@home@flag@/fringe.cc.blob. Upon inspecting the file, it looked like a binary file with a lot of C++ function and class names. It wasn't a ELF binary or anything of that sort, just simple binary data. Searching for ccls pointed us to https://github.com/MaskRay/ccls, and searching for blob in the repository, we find this: So, the file we're given is the serialized index cache of the ccls Language Server. The binary format is difficult to read, but if we can convert it to json, it can be much better. To do this, we clone the project and modify the main function to load the binary cache, parse it and print it as json. The output from this is a well formatted json file of the entire index: https://gist.github.com/amit15061999/<REDACTED_HASH> In this file, we notice 3 different main section

## Objective

Reproduce the documented solution for ccls fringe and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, whois

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Ray said that the challenge "Leaf-Similar Trees" from last LeetCode Weekly was really 
same-fringe problem and wrote it in the form of coroutine which he learned from a
Stanford friend. Can you decrypt the cache file dumped from a language server without 
reading the source code? The flag is not in the form of <REDACTED_FLAG>
characters cannot be used.

Downloads: ccls-fringe.tar.xz

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```cpp
// https://github.com/MaskRay/ccls/blob/b4aa0705a1c421d16c0c3f98a2542f6f6285dae0/src/pipeline.cc#L102
std::string AppendSerializationFormat(const std::string& base) {
  switch (g_config->cacheFormat) {
    case SerializeFormat::Binary:
      return base + ".blob";
    case SerializeFormat::Json:
      return base + ".json";
  }
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```cpp
int main(int argc, char** argv) {
  std::optional serialized_indexed_content =
      ReadContent("fringe.cc.blob");

  std::unique_ptr result =
    ccls::Deserialize(SerializeFormat::Binary, "fringe.cc",
                      *serialized_indexed_content, "",
                      IndexFile::kMajorVersion);
  std::string actual = result->ToString();
  std::cout << actual << std::endl;
  return 0;
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```cpp
// https://github.com/MaskRay/ccls/blob/b4aa0705a1c421d16c0c3f98a2542f6f6285dae0/src/indexer.h#L88
struct FuncDef : NameMixin {
  // General metadata.
  const char* detailed_name = "";
  const char* hover = "";
  const char* comments = "";
  Maybe spell;
  Maybe extent;
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```cpp
// https://github.com/MaskRay/ccls/blob/b4aa0705a1c421d16c0c3f98a2542f6f6285dae0/src/indexer.cc#L1321
void Reflect(Writer& vis, Use& v) {
  if (vis.Format() == SerializeFormat::Json) {
    char buf[99];
    if (v.file_id == -1)
      snprintf(buf, sizeof buf, "%s|%" PRIu64 "|%d|%d",
               v.range.ToString().c_str(), v.usr, int(v.kind), int(v.role));
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```cpp
#include 
#include 
#include 
using namespace std;

struct TreeNode {
  int val;
  TreeNode *left;
  TreeNode *right;
};

struct Co {
  ucontext_t c;
  char stack[8192];
  TreeNode *ret;
  Co(ucontext_t *link, void (*f)(Co *, TreeNode *), TreeNode *root) {      int b;  // flag is here
                                                                           int l;
                                                                           int e;
                                                                           int s;
                                                                           int s;

  }
  void yield(TreeNode *x) {                                                int w;
                                                                           int o;
                                                                           int d;
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/RealWorldCTF-2018/ccls-fringe.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/RealWorldCTF-2018/ccls-fringe.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
