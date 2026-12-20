# Objects in memory

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-35E8E1F356B2D001`
> Repository: shishirsub10/hacktricks
> Original path: macos-hardening/macos-security-and-privilege-escalation/macos-apps-inspecting-debugging-and-fuzzing/objects-in-memory.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-apps-inspecting-debugging-and-fuzzing/objects-in-memory.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

CF\* objects come from CoreFOundation, which provides more than 50 classes of objects like CFString, CFNumber or CFAllocatior. All these clases are instances of the class CFRuntimeClass, which when called it returns an index to the CFRuntimeClassTable. The CFRuntimeClass is defined in CFRuntime.h:

## Concept

CF\* objects come from CoreFOundation, which provides more than 50 classes of objects like CFString, CFNumber or CFAllocatior. All these clases are instances of the class CFRuntimeClass, which when called it returns an index to the CFRuntimeClassTable. The CFRuntimeClass is defined in CFRuntime.h:

## Objective

Reproduce the documented solution for Objects in memory and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CFRuntimeClass
- Example Method Declaration
- Type Encoding
- Classes

## Phases

### analysis: CFRuntimeClass

CF\* objects come from CoreFOundation, which provides more than 50 classes of objects like CFString, CFNumber or CFAllocatior. All these clases are instances of the class CFRuntimeClass, which when called it returns an index to the CFRuntimeClassTable. The CFRuntimeClass is defined in CFRuntime.h:

Documented artifact:
// Some comments were added to the original code

enum { // Version field constants
    _kCFRuntimeScannedObject =     (1UL << 0),
    _kCFRuntimeResourcefulObject = (1UL << 2),  // tells CFRuntime to make use of the reclaim field
    _kCFRuntimeCustomRefCount =    (1UL << 3),  // tells CFRuntime to make use of the refcount field
    _kCFRuntimeRequiresAlignment = (1UL << 4),  // tells CFRuntime to make use of the requiredAlignment field
};

typedef struct __CFRuntimeClass {
    CFIndex version;  // This is made a bitwise OR with the relevant previous flags
    
    const char *className; // must be a pure ASCII string, nul-terminated
    void (*init)(CFTypeRef cf);  // Initializer function
    CFTypeRef (*copy)(CFAllocatorRef allocator, CFTypeRef cf); // Copy function, taking CFAllocatorRef and CFTypeRef to copy
    void (*finalize)(CFTypeRef cf); // Finalizer function
    Boolean (*equal)(CFTypeRef cf1, CFTypeRef cf2); // Function to be called by CFEqual()
    CFHashCode (*hash)(CFTypeRef cf); // Function to be called by CFHash()
    CFStringRef (*copyFormattingDesc)(CFTypeRef cf, CFDictionaryRef formatOptions); // Provides a CFStringRef with a textual descri

**Expected:** returns an index to the CFRuntimeClassTable.

### analysis: Example Method Declaration

{% code overflow="wrap" %} The selector would be processString:withOptions:andError:

Documented artifact:
- (NSString *)processString:(id)input withOptions:(char *)options andError:(id)error;

### analysis: Type Encoding

id is encoded as @ char * is encoded as * The complete type encoding for the method is:

Documented artifact:
@24@0:8@16*20^@24

### analysis: **Classes**

Clases in Objective-C is a struct with properties, method pointers... It's possible to find the struct objc_class in the source code: This class use some bits of the isa field to indicate some information about the class. Then, the struct has a pointer to the struct class_ro_t stored on disk which contains attributes of the class like its name, base methods, properties and instance variables.\ During runtime and additional structure class_rw_t is used containing pointers which can be altered suc

**Expected:** struct objc_class : objc_object {
    // Class ISA;
    Class superclass;
    cache_t cache;             // formerly cache pointer and vtable
    class_data_bits_t bits;    // class_rw_t * plus custom rr/alloc flags

    class_rw_t *data() { 
        return bits.data();
    }
    void setData(class_rw_t *newData) {
        bits.setData(newData);
    }

    void setInfo(uint32_t set) {
        assert(isFuture()  ||  isRealized());
        data()->setFlags(set);
    }
[...]

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `macos-hardening/macos-security-and-privilege-escalation/macos-apps-inspecting-debugging-and-fuzzing/objects-in-memory.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/macos-hardening/macos-security-and-privilege-escalation/macos-apps-inspecting-debugging-and-fuzzing/objects-in-memory.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
