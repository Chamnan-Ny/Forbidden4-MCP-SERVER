# pwn madcore

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DD96B98071766BE`
> Repository: justcatthefish/ctf-writeups
> Original path: 2022-07-02-GoogleCTF2022/pwn_madcore/README.md
> Source: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-07-02-GoogleCTF2022/pwn_madcore/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** 2022 07 02 GoogleCTF 2022
**Difficulty:** 

## Description

1. We want to trick the program into executing command with malicious filename but we are not able to simply pass it from _coredump_ file 2. We have heap overflow in Corefile::ParseNtFile() 3. The Backtrace::GetFrameCount() can return uninitialized value and the loop in main relies on the value 4. The Backtrace::PushModule() function initializes the value of frameCount

## Concept

1. We want to trick the program into executing command with malicious filename but we are not able to simply pass it from _coredump_ file 2. We have heap overflow in Corefile::ParseNtFile() 3. The Backtrace::GetFrameCount() can return uninitialized value and the loop in main relies on the value 4. The Backtrace::PushModule() function initializes the value of frameCount

## Objective

Reproduce the documented solution for pwn madcore and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- interface
- generate coredump file
- send coredump to madcore
- send coredump to madcore (command 2)

## Tools

python, gdb, file, git

## Phases

### analysis: interface

madcore interface is simple. Just write bytes to it and it will count them until enough bytes is sent. so, I think it's time to prepare a _coredump_ file to send.

```bash
➜  madcore git:(main) ✗ ./madcore
abcd    # input bytes
Read 5  # counts bytes
```

### exfiltration: generate coredump file

I've tried to generate a _coredump_ file by simply causing SEGFAULT in my C++ program: but no _coredump_ file is there... There were two reasons why my _coredump_ file was not generated: 1. core dump size limit 2. core_pattern That way, I was able to generate valid _coredump_ file to provide it to madcore. The _coredump_ file generated that way is quite big and working on it was probably not the best way as I didn't fully understand the layout of it. I spent too much time looking for correct byt

**Expected:** ➜  crash git:(main) ✗ ls
test.cpp
➜  crash git:(main) ✗ ccat test.cpp       
0001: #include 
0002: using namespace std;
0003: int main(){
0004:    int arr[2];
0005:    arr[3] = 10;
0006:    return 0;
0007: }
0008: 
➜  crash git:(main) ✗ g++ test.cpp -o test
➜  crash git:(main) ✗ ls
test  test.cpp
➜  crash git:(main) ✗ ./test
*** stack smashing detected ***: terminated
[1]    13827 abort (core dumped)  ./test
➜  crash git:(main) ✗ ls
test  test.cpp
...
➜  crash git:(main) ✗ sudo sysctl -w kernel.core_pattern=core.%u.%p.%t # to enable core generation
kernel.core_pattern = core.%u.%p.%t
➜  crash git:(main) ✗ ulimit -c unlimited # set core dump size to unlimited
➜  crash git:(main) ✗ ./test
*** stack smashing detected ***: terminated
[1]    14162 abort (core dumped)  ./test
➜  crash git:(main) ✗ ls    
core.1001.14162.1657865437  test  test.cpp

### exfiltration: send coredump to madcore

At first, I was sending the _coredump_ file but the program wouldn't stop reading bytes... I had to take a quick look at the decompiled code to see what is going on. The reading is performed in main() function, just at the beginning. So, I have to send exactly 0x1000000 bytes. I prepared simple python script to do that easily. And here is the result: We can interact with the program, let's see what is happening inside!

```cpp
buffer = (uchar *)malloc(0x1000000);
memset(buffer,0,size);
temp_buffer = buffer;
length = 0;
while (size != 0) {
  _length = read(0,temp_buffer,size);
  length = (int)_length;
  if (length < 1) break;
  size = size - (long)length;
  temp_buffer = temp_buffer + length;
  printf("Read %d\n",length);
}
```

**Expected:** ➜  writeup git:(main) ✗ ./solve.py CORE=crash/core.1001.14162.1657865437
[*] len: 507904
[*] Switching to interactive mode
{"backtrace":[[0,""],[2137,"??\n??:0:0\n\n"],[438894,"??\n??:0:0\n\n"],[438366,"??\n??:0:0\n\n"],[438540,"??\n??:0:0\n\n"],[438366,"??\n??:0:0\n\n"],[153840,"0x328\n"]],"modules":["/home/[REDACTED]/crash","/usr/lib/x86_64-linux-gnu/ld-2.31.so","/usr/lib/x86_64-linux-gnu/libc-2.31.so"]}
[*] Got EOF while reading in interactive
$

### exfiltration: send coredump to madcore (command 2)

At first, I was sending the _coredump_ file but the program wouldn't stop reading bytes... I had to take a quick look at the decompiled code to see what is going on. The reading is performed in main() function, just at the beginning. So, I have to send exactly 0x1000000 bytes. I prepared simple python script to do that easily. And here is the result: We can interact with the program, let's see what is happening inside!

```python
size = 0x1000000

with open(args.CORE, "rb") as coredump:
    data = bytearray(coredump.read())

data_len = len(data)
assert data_len < size
log.info(f"len: {data_len}")
io.send(data)
io.send(b"\x00"*(size-data_len))
io.recvuntil(b"FINISHED READING.\n", drop=True)
io.interactive()
```

**Expected:** ➜  writeup git:(main) ✗ ./solve.py CORE=crash/core.1001.14162.1657865437
[*] len: 507904
[*] Switching to interactive mode
{"backtrace":[[0,""],[2137,"??\n??:0:0\n\n"],[438894,"??\n??:0:0\n\n"],[438366,"??\n??:0:0\n\n"],[438540,"??\n??:0:0\n\n"],[438366,"??\n??:0:0\n\n"],[153840,"0x328\n"]],"modules":["/home/[REDACTED]/crash","/usr/lib/x86_64-linux-gnu/ld-2.31.so","/usr/lib/x86_64-linux-gnu/libc-2.31.so"]}
[*] Got EOF while reading in interactive
$

### analysis: main()

The object Corefile is initialized with buffer just after the reading it. Then, the Corefile::Process() and Corefile::GetRegisters() functions are called.

```cpp
Corefile corefile = Corefile::Corefile(buffer, (long)temp_buffer - (long)buffer);
corefile.Process();
corefile.GetRegisters();
```

### analysis: Corefile::ParseNtFile()

Perform the documented Corefile::ParseNtFile() step.

```cpp
void __thiscall Corefile::ParseNtFile(Corefile *this,elf64_note *note) {
  /* variables */
  
  puVar2 = (note + (*note + 3U & 0xfffffffc) + 0xc);
  uVar1 = *(note + 4);
  size = *puVar2;
  buffer = malloc(size << 3);
  index = 0;
  local_20 = puVar2 + 2;
  while( true ) {
    if (size <= (ulong)(long)index) {
      local_18 = ((ulong)uVar1 - 0x10) + size * -0x18;
      local_10 = puVar2 + 2 + size * 3;
      for (i = 0; (ulong)(long)i < size; i = i + 1) {
        __s = strndup((char *)local_10,local_18);
        sLength = strlen(__s);
        local_10 = (ulong *)((long)local_10 + sLength + 1);
        local_18 = (local_18 - sLength) - 1;
        binary = (Binary *)GetBinaryContainingAddress(this,*(ulong *)((long)buffer + (long)i * 8));
        if (binary != (Binary *)0x0) {
          Binary::SetFileName(binary,__s);
        }
      }
      return;
    }
    if ((ulong *)((long)puVar2 + ((ulong)uVar1 + 3 & 0xfffffffffffffffc)) <= local_20 + 3) break;
    *(ulong *)((long)index * 8 + (long)buffer) = *local_20;
    local_20 = local_20 + 3;
    index = index + 1;
  }
  return;
}
```

### analysis: main() continued

Here, the initialization is done. After that, the program gets into loop that iterates over all threads:

```cpp
while (threads = corefile.GetNumberOfThreads(), thread_num frames[currFrameIdx].field0_0x0;
    callFrame.field1_0x8 = backtrace->frames[currFrameIdx].field1_0x8;
    callFrame.binary = backtrace->frames[currFrameIdx].binary;
    threads = callFrame.GetSP();
    binary = (Binary *)callFrame.GetBinary();
    Symbolizer::Symbolizer(local_298,binary,threads);
    Symbolizer::Symbolicate[abi:cxx11]();
    mappedAddr = callFrame.GetMappedAddress();
    /*
     * push a result with address to std::vector, pseudocode:
     */
     new_pair = std::make_pair(mappedAddr, str);
     std::vector::push_back(new_pair);
  }
  thread_num = thread_num + 1;
}
```

### analysis: StackWalker::GetBacktrace()

Perform the documented StackWalker::GetBacktrace() step.

```cpp
Backtrace * __thiscall StackWalker::GetBacktrace(StackWalker *this, ulong address) {
  /* variables */
  
  backtrace = (Backtrace *)operator.new(0xc0);
  Backtrace::Backtrace(backtrace, address);
  binaryWithAddr = (Binary *)this->corefile.GetBinaryContainingAddress(address);
  tempAddr = address;
  if (binaryWithAddr != (Binary *)0x0) {
    while (isContain = (bool)binaryWithAddr.ContainsVirtualAddress(tempAddr), isContain == true) {
      vAddr = Binary::GetVirtualAddress(binaryWithAddr);
      coreAddr = binaryWithAddr.GetCore();
      addrInCore = *(coreAddr + (tempAddr - vAddr & 0xfffffffffffffff8));
      binaryWithNewAddr = this->corefile.GetBinaryContainingAddress(addrInCore);
      if ((binaryWithNewAddr != (Binary *)0x0) && binaryWithNewAddr.IsExecutable() == true)) {
        backtrace.PushModule(binaryWithNewAddr, addrInCore, tempAddr - address);
      }
      tempAddr = tempAddr + 8;
    }
  }
  return backtrace;
}
```

### analysis: Binary::IsExecutable()

Perform the documented Binary::IsExecutable() step.

```cpp
bool __thiscall Binary::IsExecutable(Binary *this) {
  return (this->memoryProtections & 1) != 0;
}
```

### analysis: Backtrace::Backtrace()

Perform the documented Backtrace::Backtrace() step.

```cpp
void __thiscall Backtrace::Backtrace(Backtrace *this, ulong address) {
  /* variables */
  
  this->address = address;
  std::optional::optional();
  tmpThis = (CallFrame *)this;
  for (offset = 6; tmpThis = (CallFrame *)(tmpThis + 0x18), -1 frames, 0, 0xa8);
  return;
}
```

### analysis: Backtrace::PushModule()

Perform the documented Backtrace::PushModule() step.

```cpp
void __thiscall Backtrace::PushModule(Backtrace *this, Binary *binary, ulong addrInCore, ulong offset) {
  /* variables */
  
  hasValue = this->frameCount.has_value();
  if (hasValue != true) {
    initValue = 1;
    this->frameCount = initValue;
  }
  maxValue = 6;
  if (this->frameCount frameCount.value();
    newFrameCount = frameCount + 1;
    this->frameCount = newFrameCount;
    vAddr = binary.GetVirtualAddress();
    currFrame = CallFrame::CallFrame(offset, addrInCore - vAddr, binary);
    frameCount = *this->frameCount;
    frameIdx = frameCount - 1;
    this->frames[frameIdx].field0_0x0 = currFrame.field0_0x0;
    this->frames[frameIdx].field1_0x8 = currFrame.field1_0x8;
    this->frames[frameIdx].binary = currFrame.binary;
  }
  return;
}
```

### analysis: Backtrace::GetFrameCount()

Perform the documented Backtrace::GetFrameCount() step.

```cpp
uint __thiscall Backtrace::GetFrameCount(Backtrace *this) {
  uint *frameCountPtr;
  
  frameCountPtr = *this->frameCount;
  return *frameCountPtr;
}
```

## Source

- Repository: `justcatthefish/ctf-writeups`
- Path: `2022-07-02-GoogleCTF2022/pwn_madcore/README.md`
- Commit: `a4f88dd9865412f41b1981fa88e5893db01e20cc`
- URL: https://github.com/justcatthefish/ctf-writeups/blob/a4f88dd9865412f41b1981fa88e5893db01e20cc/2022-07-02-GoogleCTF2022/pwn_madcore/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
