# Windows Reversing Intro

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F2ECEF58CDFC5736`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Windows Reversing Intro.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Windows%20Reversing%20Intro.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Introduction to reverse engineering x64 Windows software.

## Concept

Download Task Files When running the samples on their own, outside of IDA, run them via the command line. Before you load the program into IDA, I want to quickly repeat a warning. When you are prompted for debug symbols do not do it. This is to maintain realism. If you wish to use debug symbols for further learning on your own, you can load them manually after the program is loaded into IDA. The debug symbols are provided in a folder on the Desktop along with the samples. If you attempt to download symbols IDA may crash.

## Objective

Reproduce the documented solution for Windows Reversing Intro and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Inlining
- Inlining (command 2)
- Classes
- Classes (command 2)

## Tools

gdb, strings, file, ghidra, radare2, x64dbg, dig

## Phases

### analysis: Inlining

One compiler/linker optimization that makes noticeable changes to the code is inlining. When a function gets inlined it's essentially pasted where the call would be instead of making a call. See the following example. Without Function Inlining: With Function Inlining: What's happening with our string in HelloWorld.exe is similar. Instead of the string being passed as a parameter to std::cout, it's directly referenced in std::cout. You may think that this would cause problems because what if std:

```cpp
int Add(int x, int y){
    return x+y;
}
int main(){
    int x = RandInt();
    int res = Add(x, 5)
}
```

### analysis: Inlining (command 2)

One compiler/linker optimization that makes noticeable changes to the code is inlining. When a function gets inlined it's essentially pasted where the call would be instead of making a call. See the following example. Without Function Inlining: With Function Inlining: What's happening with our string in HelloWorld.exe is similar. Instead of the string being passed as a parameter to std::cout, it's directly referenced in std::cout. You may think that this would cause problems because what if std:

```cpp
int main(){
    int x = RandInt();
    int res = x + 5;
}
```

### analysis: Classes

Classes can have multiple pieces of data which are of different types. This is what makes them harder to work with when reversing. To figure out the layout of a class, you will have to do some analysis. You need to figure out not only how many things are in the class, but also their data types. There is quite an extensive number of ways to do this, but it generally comes down to just looking at the functions which use the class and paying close attention to how they use it. We will take a look a

```cpp
class Human {
public:
	int age;
	float height;
	char* name;
	Human(char* newName, int newAge, float newHeight)
		: age(newAge), height(newHeight), name(newName) {}
};
```

### analysis: Classes (command 2)

Classes can have multiple pieces of data which are of different types. This is what makes them harder to work with when reversing. To figure out the layout of a class, you will have to do some analysis. You need to figure out not only how many things are in the class, but also their data types. There is quite an extensive number of ways to do this, but it generally comes down to just looking at the functions which use the class and paying close attention to how they use it. We will take a look a

```asm
mov RAX, 0x4000     ; RAX = Address of the class and the age variable (offset 0)
lea RBX, [RAX+0x4]  ; RBX = Address of height
lea RCX, [RAX+0x8]  ; RCX = Address of name
mov [RAX], 0x32     ; age = 50
mov [RBX], 0x48     ; height = 72
mov [RCX], 0x424F42 ; name = "BOB"
```

### analysis: Running DLL

When reverse engineering a DLL you may want to run it so you can analyze it in a debugger. This presents an obvious problem, you can't simply run a DLL. Here's a bit more detail on how DLLs work. When a DLL is loaded, the function DllMain() is executed within the context of the process which loads the DLL. Here the DLL can run whatever code it wants. You may have heard of DLL injection, this is one way it can be done. You can get the target process to call LoadLibrary() on your DLL which will ca

```cpp
HMODULE dll = LoadLibraryA("DLL.DLL");
typedef void(WINAPI* Add_TypeDef)(int, int); // Add(int x, int y)
Add_TypeDef Add = (Add_TypeDef)GetProcAddress(dll, "Add_MangledName");
Add(1, 2);
```

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Windows Reversing Intro.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Windows%20Reversing%20Intro.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
