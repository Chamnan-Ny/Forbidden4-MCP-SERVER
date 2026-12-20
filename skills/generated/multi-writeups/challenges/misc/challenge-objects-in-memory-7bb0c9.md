---
id: challenge-objects-in-memory-7bb0c9
name: Objects in memory
description: CF\* objects come from CoreFOundation, which provides more than 50 classes of objects like CFString, CFNumber or CFAllocatior. All these clases are instances of the class CFRuntimeClass, which when called it returns an index to the CFRuntimeClassTable. The CFRuntimeClass is defined in CFRuntime.h:
category: misc
triggers: [objects in memory, encoding, unknown, objects, memory]
tools: []
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-e8ccfc5885b6
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Objects in memory

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-e8ccfc5885b6.json` (`TECH-35E8E1F356B2D001`)
**Source validation:** `imported`

## When to use

- Objects in memory
- encoding
- Unknown

## Steps

### 1. CFRuntimeClass

CF\* objects come from CoreFOundation, which provides more than 50 classes of objects like CFString, CFNumber or CFAllocatior. All these clases are instances of the class CFRuntimeClass, which when called it returns an index to the CFRuntimeClassTable. The CFRuntimeClass is defined in CFRuntime.h: Documented artifact: // Some comments were added to the original code enum { // Version field constants _kCFRuntimeScannedObject = (1UL << 0), _kCFRuntimeResourcefulObject = (1UL << 2), // tells CFRuntime to make use of the reclaim field _kCFRuntimeCustomRefCount = (1UL << 3), // tells CFRuntime to make use of the refcount field _kCFRuntimeRequiresAlignment = (1UL << 4), // tells CFRuntime to make use of the requiredAlignment field }; typedef struct __CFRuntimeClass { CFIndex version; // This is made a bitwise OR with the relevant previous flags const char *className; // must be a pure ASCII string, nul-terminated void (*init)(CFTypeRef cf); // Initializer function CFTypeRef (*copy)(CFAllocat

**Expected:** returns an index to the CFRuntimeClassTable.

### 2. Example Method Declaration

{% code overflow="wrap" %} The selector would be processString:withOptions:andError: Documented artifact: - (NSString *)processString:(id)input withOptions:(char *)options andError:(id)error;

### 3. Type Encoding

id is encoded as @ char * is encoded as * The complete type encoding for the method is: Documented artifact: @24@0:8@16*20^@24

### 4. **Classes**

Clases in Objective-C is a struct with properties, method pointers... It's possible to find the struct objc_class in the source code: This class use some bits of the isa field to indicate some information about the class. Then, the struct has a pointer to the struct class_ro_t stored on disk which contains attributes of the class like its name, base methods, properties and instance variables.\ During runtime and additional structure class_rw_t is used containing pointers which can be altered suc

**Expected:** struct objc_class : objc_object { // Class ISA; Class superclass; cache_t cache; // formerly cache pointer and vtable class_data_bits_t bits; // class_rw_t * plus custom rr/alloc flags class_rw_t *data() { return bits.data(); } void setData(class_rw_t *newData) { bits.setData(newData); } void setInfo(uint32_t set) { assert(isFuture() || isRealized()); data()->setFlags(set); } [...]

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
