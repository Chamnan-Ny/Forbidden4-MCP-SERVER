---
id: gap-reverse-android-native
name: Android native/JNI reversing
description: Inspect APK native libraries and JNI registration for flag checks.
category: reverse
triggers: [android native, jni, so, apk]
tools: [jadx, unzip, strings, readelf, objdump, gcc, python3]
artifacts: [.apk]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-reloaded-4bf895]
references: [skill:reverse-category-overview, skill:challenge-reloaded-4bf895]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Android native / JNI

## Steps

### 1. Extract the APK and native libraries

```bash
unzip -l "{attachment}" 2>/dev/null | grep -E 'lib/|\.so' | head -40
mkdir -p "{workspace}/apk"
unzip -o -q "{attachment}" -d "{workspace}/apk" 2>/dev/null || true
find "{workspace}/apk" -name '*.so' -printf '%p %s\n' 2>/dev/null | head -20
```

### 2. Scan JNI symbols and strings

```bash
for so in "{workspace}/apk"/lib/*/*.so; do
  [ -f "$so" ] || continue
  echo "== $so"
  readelf -sW "$so" 2>/dev/null | grep -iE 'Java_|JNI_OnLoad|flag' | head -20
  strings -a "$so" | grep -aE 'flag|correct|wrong' | head -20
done
```

### 3. Decompile the Java wrapper and separate decoys

```bash
jadx -d "{workspace}/jadx" "{attachment}" >/dev/null 2>&1 || true
grep -RInE 'loadLibrary|native |AICA\{|PLACEHOLDER|decoy|legacy' "{workspace}/jadx/sources" 2>/dev/null | head -80
```

Trace the real path: `System.loadLibrary("...")` → native method declaration → the validation branch that calls it. Plaintext PINs or flags in Java may be explicitly rejected decoy values; do not submit them without confirming the native checker accepts them.

### 4. Disassemble the exported JNI function and map JNIEnv offsets

```bash
so=$(find "{workspace}/apk/lib" -path '*/x86_64/*.so' | head -1)
readelf -sW "$so" | grep 'Java_'
objdump -d -M intel --disassemble="$(readelf -sW "$so" | awk '/Java_/{print $8; exit}')" "$so" | head -200
```

JNIEnv is a pointer to a table of function pointers. Resolve offsets with the local `jni.h` rather than guessing:

```bash
cat >/tmp/jni_offsets.c <<'EOF'
#include <stdio.h>
#include <stddef.h>
#include <jni.h>
int main(void){
  printf("GetStringLength=%zu (0x%zx)\n", offsetof(struct JNINativeInterface_, GetStringLength), offsetof(struct JNINativeInterface_, GetStringLength));
  printf("GetStringUTFLength=%zu (0x%zx)\n", offsetof(struct JNINativeInterface_, GetStringUTFLength), offsetof(struct JNINativeInterface_, GetStringUTFLength));
  printf("GetStringUTFChars=%zu (0x%zx)\n", offsetof(struct JNINativeInterface_, GetStringUTFChars), offsetof(struct JNINativeInterface_, GetStringUTFChars));
  printf("ReleaseStringUTFChars=%zu (0x%zx)\n", offsetof(struct JNINativeInterface_, ReleaseStringUTFChars), offsetof(struct JNINativeInterface_, ReleaseStringUTFChars));
  return 0;
}
EOF
gcc -I"$(dirname "$(readlink -f "$(command -v javac)")")/../include" -I"$(dirname "$(readlink -f "$(command -v javac)")")/../include/linux" /tmp/jni_offsets.c -o /tmp/jni_offsets && /tmp/jni_offsets
```

For a boolean checker, note the required UTF length, any `.rodata` lookup tables, and whether validation runs per byte or through `memcmp`/`strcmp`. If both ABIs are shipped, compare `.rodata` bytes before relying on the x86-64 behavior.

### 5. Call the real `.so` through a fake JNIEnv

An Android JNI `.so` is a normal ELF shared object. Build a minimal fake JNIEnv and `dlopen` the exported checker to verify candidates without an emulator:

```c
/* gcc -O2 fake_env.c -o fake_env -ldl */
#include <stdio.h>
#include <string.h>
#include <dlfcn.h>
typedef unsigned char jboolean;
typedef int jsize;
static jsize f_len(void *e, void *s){(void)e;return (jsize)strlen((char*)s);}
static const char *f_chars(void *e, void *s, unsigned char *copy){(void)e;if(copy)*copy=0;return (char*)s;}
static void f_rel(void *e, void *s, const char *c){(void)e;(void)s;(void)c;}
typedef jboolean (*fn_t)(void*,void*,void*);
int main(int argc, char **argv) {
  void *h = dlopen(argv[1], RTLD_NOW);
  fn_t fn = (fn_t)dlsym(h, "Java_PACKAGE_CLASS_METHOD");
  void *table[256]; memset(table, 0, sizeof(table));
  table[168] = (void*)f_len;    /* GetStringUTFLength: offset 0x540 */
  table[169] = (void*)f_chars;  /* GetStringUTFChars: offset 0x548 */
  table[170] = (void*)f_rel;    /* ReleaseStringUTFChars: offset 0x550 */
  struct { void **functions; } env; env.functions = table;
  jboolean ok = fn(&env, 0, (void*)argv[2]);
  printf("result=%u\n", (unsigned)ok);
  return ok ? 0 : 1;
}
```

Verify both a recovered candidate and a negative control:

```bash
gcc -O2 "{workspace}/fake_env.c" -o "{workspace}/fake_env" -ldl
"{workspace}/fake_env" "$so" 'PREFIX{placeholder_body}'    # expect result=1
"{workspace}/fake_env" "$so" 'PREFIX{wrong_placeholder}'    # expect result=0
```

## Expected

A JNI function, decoded native constraint, and a real positive/negative test against the exported checker; any Java-layer decoy should return acceptance result 0.
