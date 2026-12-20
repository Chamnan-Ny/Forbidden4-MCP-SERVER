# API

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-454B5A72D4F82EB1`
> Repository: thezakman/CTF-Heaven
> Original path: Toolz/binwalk/API.md
> Source: https://github.com/thezakman/CTF-Heaven/blob/c745137481e79cb59b193fe95865d50a70957975/Toolz/binwalk/API.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Heaven
**Difficulty:** 

## Description

Description =========== The binwalk python module can be used by any python script to programmatically perform binwalk scans and obtain the results of those scans. The classes, methods and objects in the binwalk modules are documented via pydoc, including examples, so those interested in using the binwalk module are encouraged to look there. However, several common usage examples are provided here to help jump-start development efforts. Binwalk Scripting ================= Each of binwalk's features (signature scans, entropy analysis, etc) are implemented as separate modules. These modules can be invoked via binwalk.scan. In fact, the binwalk command line utility can be duplicated nearly entirely with just two lines of code: The scan function accepts both args and kwargs, which correspond to the normal command line options accepted by the binwalk command line utility, providing a large am

## Concept

Description =========== The binwalk python module can be used by any python script to programmatically perform binwalk scans and obtain the results of those scans. The classes, methods and objects in the binwalk modules are documented via pydoc, including examples, so those interested in using the binwalk module are encouraged to look there. However, several common usage examples are provided here to help jump-start development efforts. Binwalk Scripting ================= Each of binwalk's features (signature scans, entropy analysis, etc) are implemented as separate modules. These modules can be invoked via binwalk.scan. In fact, the binwalk command line utility can be duplicated nearly entirely with just two lines of code: The scan function accepts both args and kwargs, which correspond to the normal command line options accepted by the binwalk command line utility, providing a large am

## Objective

Reproduce the documented solution for API and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, binwalk

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import binwalk
binwalk.scan()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
binwalk.scan('--signature', 'firmware1.bin', 'firmware2.bin')

binwalk.scan('firmware1.bin', 'firmware2.bin', signature=True)

binwalk.scan('firmware1.bin', 'firmware2.bin', **{'signature' : True})
        
binwalk.scan(*['firmware1.bin', 'firmware2.bin'], signature=True)
        
binwalk.scan(*['--signature', 'firmware1.bin', 'firmware2.bin',])
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
data = "This is some data to scan for signatures"
binwalk.scan(data, signature=True, string=True)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
for module in binwalk.scan('firmware1.bin', 'firmware2.bin', signature=True, quiet=True):
    print ("%s Results:" % module.name)
    for result in module.results:
        print ("\t%s    0x%.8X    %s" % (result.file.path, result.offset, result.description))
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
for module in binwalk.scan(sys.argv[1], signature=True, quiet=True, extract=True):
    for result in module.results:
        if module.extractor.output.has_key(result.file.path):
            # These are files that binwalk carved out of the original firmware image, a la dd
            if module.extractor.output[result.file.path].carved.has_key(result.offset):
                print "Carved data from offset 0x%X to %s" % (result.offset, module.extractor.output[result.file.path].carved[result.offset])
            # These are files/directories created by extraction utilities (gunzip, tar, unsquashfs, etc)
            if module.extractor.output[result.file.path].extracted.has_key(result.offset):
                print "Extracted %d files from offset 0x%X to '%s' using '%s'" % (len(module.extractor.output[result.file.path].extracted[result.offset].files),
                                                                                  result.offset,
                                                                                  module.extractor.output[result.file.path].extracted[result.offset].files[0],
                                                                                  module.extractor.output[result.file.path].extracted[result.offset].command)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
try:
    binwalk.scan()
except binwalk.ModuleException as e:
    print ("Critical failure:", e)
```

## Source

- Repository: `thezakman/CTF-Heaven`
- Path: `Toolz/binwalk/API.md`
- Commit: `c745137481e79cb59b193fe95865d50a70957975`
- URL: https://github.com/thezakman/CTF-Heaven/blob/c745137481e79cb59b193fe95865d50a70957975/Toolz/binwalk/API.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
