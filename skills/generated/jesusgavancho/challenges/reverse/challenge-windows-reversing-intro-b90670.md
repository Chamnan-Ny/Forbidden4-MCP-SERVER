---
id: challenge-windows-reversing-intro-b90670
name: Windows Reversing Intro
description: Introduction to reverse engineering x64 Windows software.
category: reverse
triggers: [windows reversing intro, decompilation, unknown, windows, reversing, intro]
tools: [gdb, strings, file, radare2, x64dbg, dig]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-570cf3a9d489
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# Windows Reversing Intro

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-570cf3a9d489.json` (`TECH-F2ECEF58CDFC5736`)
**Source validation:** `imported`

## When to use

- Windows Reversing Intro
- decompilation
- Unknown

## Steps

### 1. Inlining

One compiler/linker optimization that makes noticeable changes to the code is inlining. When a function gets inlined it's essentially pasted where the call would be instead of making a call. See the following example. Without Function Inlining: With Function Inlining: What's happening with our string in HelloWorld.exe is similar. Instead of the string being passed as a parameter to std::cout, it's directly referenced in std::cout. You may think that this would cause problems because what if std:

```bash
int Add(int x, int y){
    return x+y;
}
int main(){
    int x = RandInt();
    int res = Add(x, 5)
}
```

### 2. Inlining (command 2)

One compiler/linker optimization that makes noticeable changes to the code is inlining. When a function gets inlined it's essentially pasted where the call would be instead of making a call. See the following example. Without Function Inlining: With Function Inlining: What's happening with our string in HelloWorld.exe is similar. Instead of the string being passed as a parameter to std::cout, it's directly referenced in std::cout. You may think that this would cause problems because what if std:

```bash
int main(){
    int x = RandInt();
    int res = x + 5;
}
```

### 3. Classes

Classes can have multiple pieces of data which are of different types. This is what makes them harder to work with when reversing. To figure out the layout of a class, you will have to do some analysis. You need to figure out not only how many things are in the class, but also their data types. There is quite an extensive number of ways to do this, but it generally comes down to just looking at the functions which use the class and paying close attention to how they use it. We will take a look a

```bash
class Human {
public:
	int age;
	float height;
	char* name;
	Human(char* newName, int newAge, float newHeight)
		: age(newAge), height(newHeight), name(newName) {}
};
```

### 4. Classes (command 2)

Classes can have multiple pieces of data which are of different types. This is what makes them harder to work with when reversing. To figure out the layout of a class, you will have to do some analysis. You need to figure out not only how many things are in the class, but also their data types. There is quite an extensive number of ways to do this, but it generally comes down to just looking at the functions which use the class and paying close attention to how they use it. We will take a look a

```bash
mov RAX, 0x4000     ; RAX = Address of the class and the age variable (offset 0)
lea RBX, [RAX+0x4]  ; RBX = Address of height
lea RCX, [RAX+0x8]  ; RCX = Address of name
mov [RAX], 0x32     ; age = 50
mov [RBX], 0x48     ; height = 72
mov [RCX], 0x424F42 ; name = "BOB"
```

### 5. Running DLL

When reverse engineering a DLL you may want to run it so you can analyze it in a debugger. This presents an obvious problem, you can't simply run a DLL. Here's a bit more detail on how DLLs work. When a DLL is loaded, the function DllMain() is executed within the context of the process which loads the DLL. Here the DLL can run whatever code it wants. You may have heard of DLL injection, this is one way it can be done. You can get the target process to call LoadLibrary() on your DLL which will ca

```bash
HMODULE dll = LoadLibraryA("DLL.DLL");
typedef void(WINAPI* Add_TypeDef)(int, int); // Add(int x, int y)
Add_TypeDef Add = (Add_TypeDef)GetProcAddress(dll, "Add_MangledName");
Add(1, 2);
```

## Placeholders to review

`RAX`, `RBX`, `RCX`, `BOB`, `HMODULE`, `DLL`, `WINAPI`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
