# Corewars

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B439D580C56EA6A4`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/csaw-ctf-2018-finals/corewars/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/csaw-ctf-2018-finals/corewars/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for Corewars.

## Concept

Reproduce the documented solution for Corewars and recover the flag.

## Objective

Reproduce the documented solution for Corewars and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, z3

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```c
int __fastcall main(int argc, char **argv, char **envp)
{
  if ( gnu_get_libc_version()[2] > 49 && gnu_get_libc_version()[3] > 53 )
    return puts("woah that libc is a bit too new :( (try ubuntu 16 c:)");
  vaddrWtf = 0;
  if ( argc == 2 )
    return processArg1(argv[1]);
  puts("sudo ./chal key=");
  doCore();
  return 0;
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
int __fastcall processArg1(const char *arg)
{
  int result; // eax
  char s; // [rsp+10h] [rbp-120h]
  char buf[128]; // [rsp+90h] [rbp-A0h]
  struct rlimit rlimits; // [rsp+110h] [rbp-20h]
  int v5; // [rsp+12Ch] [rbp-4h]

  if ( geteuid() )
  {
    puts("sudo ./chal key=");
    result = puts("Don't you trust me?");
  }
  else if ( !strncmp(arg, "key=", 4uLL) )
  {
    rlimits.rlim_cur = -1LL;
    rlimits.rlim_max = -1LL;
    v5 = setrlimit(RLIMIT_CORE, &rlimits);
    buf[readlink("/proc/self/exe", buf, 0x80uLL)] = 0;
    sprintf(&s, "echo '|%s' > /proc/sys/kernel/core_pattern", buf);
    system(&s);
    result = bigCrash();                        // trigger crash for core
  }
  else
  {
    result = puts("sudo ./chal key=");
  }
  return result;
}
__int64 bigCrash()
{
  checked *bufferThatIsSearchedFor; // rax
  __int64 result; // rax

  bufferThatIsSearchedFor = (checked *)calloc(0x60uLL, 1uLL);
  bufferThatIsSearchedFor->magic = 'WASC'; // CSAW
  bufferThatIsSearchedFor->pc = 0LL;
  result = 1 / 0;
  vaddrWtf = 1 / 0;
  return result;
}
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
__int64 doCore()
{
  struct rlimit rlimits; // [rsp+0h] [rbp-20h]
  int v2; // [rsp+1Ch] [rbp-4h]

  alarm(5u);
  getrlimit(RLIMIT_CORE, &rlimits);
  if ( rlimits.rlim_cur != 1 )
    return processCore();
  rlimits.rlim_cur = -1LL;
  rlimits.rlim_max = -1LL;
  v2 = setrlimit(RLIMIT_CORE, &rlimits);
  return processCore();
}
__int64 processCore()
{
  Corefile *corefileBuf; // rax
  __int64 result; // rax
  void *src; // ST10_8
  const char *a2; // ST08_8
  checked *checked; // [rsp+18h] [rbp-88h]
  __int64 v5; // [rsp+20h] [rbp-80h]
  __int64 v6; // [rsp+28h] [rbp-78h]
  __int64 v7; // [rsp+30h] [rbp-70h]
  __int64 v8; // [rsp+38h] [rbp-68h]
  char *s; // [rsp+40h] [rbp-60h]
  unsigned __int64 v10; // [rsp+48h] [rbp-58h]
  int type; // [rsp+54h] [rbp-4Ch]
  signed int k; // [rsp+68h] [rbp-38h]
  int j; // [rsp+6Ch] [rbp-34h]
  const char *v14; // [rsp+70h] [rbp-30h]
  unsigned int descsz; // [rsp+7Ch] [rbp-24h]
  unsigned int namesz; // [rsp+80h] [rbp-20h]
  int v17; // [rsp+84h] [rbp-1Ch]
  Elf_External_Note *vma_ptnote; // [rsp+88h] [rbp-18h]
  core_nt_entry *name; // [rsp+88h] [rbp-18h]
  signed int i; // [rsp+94h] [rbp-Ch]
  elf64_phdr *vma_phdr_ptnote; // [rsp+98h] [rbp-8h]

  corefileBuf = (Corefile *)bigRead(0);
  pCorefile = corefileBuf;
  result = corefileBuf->elf.e_type;
  if ( (_WORD)result != 4 )
    return result;
  phnum = pCorefile->elf.e_phnum;
  result = pCorefile->elf.e_phentsize;
  if ( pCorefile->elf.e_phentsize != 56 )
    return result;
  core_prog_hdr_table = (elf64_phdr *)&pCorefile->elf.e_ident[pCorefile->elf.e_phoff];
  vma_phdr_ptnote = 0LL;
  for ( i = 0; ; ++i )
  {
    result = (unsigned __int16)phnum;
    if ( (unsigned __int16)phnum  0x603FFF && core_prog_hdr_table[i].p_vaddr p_offset += (Elf64_Off)pCorefile;
  vma_ptnote = (Elf_External_Note *)vma_phdr_ptnote->p_offset;
  v17 = 0;
  while ( (unsigned __int64)&vma_ptnote->namesz[-vma_phdr_ptnote->p_offset] p_filesz )
  {
    namesz = *(_DWORD *)vma_ptnote->namesz;
    descsz = *(_DWORD *)vma_ptnote->descsz;
    type = *(_DWORD *)vma_ptnote->type;
    if ( *(_DWORD *)vma_ptnote->namesz & 7 )
      namesz = (namesz & 0xFFFFFFF8) + 8;
    if ( descsz & 7 )
      descsz = (descsz & 0xFFFFFFF8) + 8;
    name = (core_nt_entry *)&vma_ptnote->name[namesz];
    if ( type == NT_PRSTATUS )
    {
      prstatus = name;
      pr_preg = (user_regs_struct *)name->pr_reg;
    }
    if ( type == NT_FILE )
    {
      v10 = *(_QWORD *)&name->pr_info.si_signo;
      name = (core_nt_entry *)((char *)name + 16);
      v14 = (char *)name + 24 * v10;
      for ( j = 0; j pr_info.si_signo;
        v7 = *(_QWORD *)&name->pr_info.si_errno;
        v6 = name->pr_sigpend;
        for ( k = 0; (unsigned __int16)phnum > k; ++k )
        {
          if ( core_prog_hdr_table[k].p_type == PT_LOAD
            && core_prog_hdr_table[k].p_vaddr == v8
            && !core_prog_hdr_table[k].p_filesz )
          {
            v5 = doMapsShit(s, v6);
            if ( v5 )
            {
              core_prog_hdr_table[k].p_vaddr -= v6  400 )
    exit(0);
  checked = (checked *)calloc(0x60uLL, 1uLL);
  src = (void *)searchChecked();
  memcpy(checked, src, 0x60uLL);
  if ( !checked->key[0] )                       // initial crash, copy key to checked
  {
    a2 = searchForKeyInArgs();
    strncpy(checked->key, a2, 0x40uLL);
  }
  result = stepOne(checked);
  return result;
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
__int64 processCore()
{
  // ...
  checked = (checked *)calloc(0x60uLL, 1uLL);
  src = (void *)searchChecked();
  memcpy(checked, src, 0x60uLL);
  if ( !checked->key[0] )                       // initial crash, copy key to checked
  {
    a2 = searchForKeyInArgs();
    strncpy(checked->key, a2, 0x40uLL);
  }
  result = stepOne(checked);
  return result;
}

struct checked
{
  _QWORD magic;
  _QWORD field1;
  _QWORD field2;
  _QWORD pc;
  __int8 key[64];
};

Elf64_Off searchChecked()
{
  __int64 i; // [rsp+18h] [rbp-8h]

  for ( i = heap_ptload_vaddr; read_vaddr(i + 16) != 'WASC'; i += read_vaddr(i + 8) & 0xFFFFFFFFFFFFFFF0LL )
    ;
  return xlate_vaddr(i + 16);
}
char *searchForKeyInArgs()
{
  char *s1; // [rsp+8h] [rbp-8h]

  for ( s1 = (char *)xlate_vaddr(pr_preg->rsp); strncmp(s1, "key=", 4uLL); ++s1 )
    ;
  return s1;
}
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
// do signal
__int64 __fastcall stepOne(checked *checked)
{
  __int64 result; // rax
  signed __int64 keyIdx; // [rsp+18h] [rbp-8h]

  if ( (unsigned int)checkIfStars() )           // opchode == 2
  {
    checked->field1 ^= checked->field2;
    stepTwo(checked);
  }
  if ( prstatus->pr_info.si_signo == SIGTRAP )  // opchode == 6
  {
    if ( checked->field1 != checked->field2 )   // FAIL
      exit(0);
    stepTwo(checked);
  }
  if ( (unsigned int)checkSigsegvRet() )        // opchode == 5
  {
    checked->field1 rax;
    stepTwo(checked);
  }
  if ( (unsigned int)checkSigsegCallRax() )     // opchode == 3
  {
    checked->field2 = pr_preg->rdi;
    stepTwo(checked);
  }
  if ( prstatus->pr_info.si_signo == SIGFPE )   // opchode == 1
  {
    checked->field1 = pr_preg->rax;
    stepTwo(checked);
  }

  result = checkSigabrtedFromUser();
  if ( !(_DWORD)result )
    return result;                              // wrong
  keyIdx = checked->field2 & 0x3FLL;            // opcode == 2 or 4??? not sure.
                                                // prolly 4
  checked->field2 = checked->key[keyIdx];
  if ( checked->field2 )
    checked->key[keyIdx] ^= checked->pc & 0x1F;
  result = stepTwo(checked);
  return result;
}
// generate signal
__int64 __fastcall stepTwo(checked *checked)
{
  unsigned __int64 v1; // rdx
  unsigned __int64 v2; // ST38_8
  void *ptr; // ST28_8
  __int64 result; // rax
  FILE *stream; // ST18_8
  checked *checked_; // [rsp+8h] [rbp-38h]
  __int64 opchode; // [rsp+30h] [rbp-10h]
  signed __int64 savedregs; // [rsp+40h] [rbp+0h]
  signed __int64 retaddr; // [rsp+48h] [rbp+8h]

  checked_ = checked;
  opchode = getOpchode(checked);
  freeCorefile();
  if ( opchode == 1 )
  {
    v2 = getOpchode(checked);                   // --- rdi = checked 
                                                // rax = getOpchode
    v1 = v2 % 0;                                // SIGFPE -> checked->field1 = pr_preg->rax;
    vaddrWtf = v2 / 0;
  }
  if ( opchode == 3 )
  {
    checked = (checked *)getOpchode(checked);   // rdi = getOpchode
    MEMORY[0x5647455347495300](checked);        // SIGSEGV rax = "SIGSEGV" = rip
                                                // checked->field2 = pr_preg->rdi;
  }
  if ( opchode == 2 )
  {
    ptr = malloc(0xAuLL);                       // SIGABRT
                                                // ---- rdi = rax
                                                //  result = checkSigabrt();
                                                //   if ( !(_DWORD)result )
                                                //     return result;
                                                //   v2 = checked->field2 & 0x3FLL;
                                                //   checked->field2 = checked->key[v2];
                                                //   if ( checked->field2 )
                                                //     checked->key[v2] ^= checked->incrementedWhenGettingOpchode & 0x1F;
                                                //   result = stepTwo(checked);
    free(ptr);
    checked = (checked *)ptr;
    free(ptr);
  }
  if ( opchode == 5 )
  {
    savedregs = 0x2C676E6F7277206FLL;
    retaddr = 0x76656E20756F7920LL;             // ---- rdi = checked
                                                // rax = getOpchode
                                                // So much space on the stack, what could go wrong, you never know!
                                                // SIGSEGV
                                                // checked->field1 rax;
    result = getOpchode(checked_);
  }
  else
  {
    if ( opchode == 4 )                         // exit()
      abort();                                  // SIGABRT
    if ( opchode == 6 )
      ((void (__fastcall *)(checked *, unsigned __int64))((char *)processCore + 0x30C))(checked, v1);// 0xcc -> SIGTRAP
                                                //  if ( checked->field1 != checked->field2 )   // FAIL
                                                //       exit(0);
    if ( opchode == 7 )
    {
      stream = fopen("/tmp/flag", "w");
      fprintf(stream, "<REDACTED_FLAG>", &checked_->key[4]);
      fflush(stream);
      fclose(stream);
      exit(0);
    }
    result = 0LL;
  }
  return result;
}

__int64 __fastcall getOpchode(checked *checked)
{
  __int64 v1; // rax

  v1 = checked->pc;
  checked->pc = v1 + 1;
  return program[v1];
}
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```c
if ( opchode == 2 )
{
  ptr = malloc(0xAuLL);
  free(ptr);
  checked = (checked *)ptr;
  free(ptr); // double free generates SIGABRT
}
// ---------------------------------
signed __int64 checkIfStars() // check for *** in output due to libc abort
{
  signed __int64 v0; // rax
  Elf64_Off v2; // [rsp+8h] [rbp-18h]
  signed int i; // [rsp+1Ch] [rbp-4h]

  v0 = read_vaddr(pr_preg->rbp + 8);
  v2 = xlate_vaddr(v0);
  fflush(stream);
  if ( v2 == -1LL )
    return 0LL;
  for ( i = 0; i field1 ^= checked->field2;
  stepTwo(checked);
}
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/csaw-ctf-2018-finals/corewars/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/csaw-ctf-2018-finals/corewars/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
