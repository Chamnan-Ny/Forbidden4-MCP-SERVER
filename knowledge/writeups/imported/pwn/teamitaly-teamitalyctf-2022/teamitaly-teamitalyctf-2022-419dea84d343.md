# TeamItaly CTF 2022

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05CDDFE688C3CFE9`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: SafePizzaOrders/README.md
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/SafePizzaOrders/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

In this challenge we found 2 important files: The binary that execute the service The source code of the proxy used to protect this binary The docker container source code of the challenge is given, giving the possibility to execute locally the challenge and try to bypass the proxy. Otherwise, the challenge can be started locally with the binary ignoring the filtering action of the proxy.

## Concept

In this challenge we found 2 important files: The binary that execute the service The source code of the proxy used to protect this binary The docker container source code of the challenge is given, giving the possibility to execute locally the challenge and try to bypass the proxy. Otherwise, the challenge can be started locally with the binary ignoring the filtering action of the proxy.

## Objective

Reproduce the documented solution for TeamItaly CTF 2022 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Arbitrary last_order index
- Arbitrary last_order index (command 2)
- RWX memory malloc
- Seccomp

## Tools

python, pwntools, docker

## Phases

### analysis: Arbitrary last_order index

looking at how is composed this function, you can easily choose an arbitrary value of last_order global variable, putting first the id 0, and after this a negative number. After this operation last_order will be set to 0, and you will be able to access to the order 0 using the specific function in the menu that use last_index as input and deactivate the security function. This is what made security functions on, so just removing order 0, you will be able to deactivate the safety mode

```cpp
#define MAX_ORDERS 20

int interactive_order_choose(){
    while (true){
        printf("Choose order (from %d to %d) > ", 1, MAX_ORDERS);
        int res = readint();
        if (res = 1 && res <= MAX_ORDERS){
            return res;
        }else{
            _println("Invalid order number, try again");
        }
    }
}
```

### analysis: Arbitrary last_order index (command 2)

looking at how is composed this function, you can easily choose an arbitrary value of last_order global variable, putting first the id 0, and after this a negative number. After this operation last_order will be set to 0, and you will be able to access to the order 0 using the specific function in the menu that use last_index as input and deactivate the security function. This is what made security functions on, so just removing order 0, you will be able to deactivate the safety mode

```cpp
#define SAFETY_ON (orders[0] != NULL && orders[0]->content[0] == '1')
```

### analysis: RWX memory malloc

Looking at some "safe" function, you could see how is built the malloc function. this version of malloc uses directly the mmap primitive to allocate heap memory. This is ok (too slow, but ok), except the fact that the permission given to this memory location exceed the "normal" permissions given to the heap. Setting PROT_READ | PROT_WRITE | PROT_EXEC the memory mapped will be executable, and this helps you a lot during exploitation. The design of the new malloc function is not thought to be vuln

```cpp
struct malloc_node * head_malloc_pointer = NULL, * tail_malloc_pointer = NULL;
#define MALLOC_HEADER sizeof(struct malloc_node)
#define MALLOC_NODE_MEM(__ptr) ((void*)(((void *)__ptr)+MALLOC_HEADER))
#define MALLOC_NODE_BY_MEM(__ptr) ((struct malloc_node *)(((void *)__ptr)-MALLOC_HEADER))

void* safe_malloc(size_t size){
    struct malloc_node* res = (struct malloc_node *)mmap( NULL, size+sizeof(struct malloc_node), PROT_READ | PROT_WRITE | PROT_EXEC, MAP_PRIVATE | MAP_ANONYMOUS, 0, 0 );
    if(res == MAP_FAILED){
        fputs("Mapping Failed\n", stderr);
        exit(1);
    }
    res->size = size;
    if (head_malloc_pointer == NULL){
        head_malloc_pointer = res;
        tail_malloc_pointer = res;
        res->next = NULL;
    }else{
        tail_malloc_pointer->next = res;
        res->next = NULL;
        tail_malloc_pointer = res;
    }
    return MALLOC_NODE_MEM(res);
}

void* _malloc(size_t size){
    if (SAFETY_ON){
        return safe_malloc(size);
    }else{
        return malloc(size);
    }
}
```

### analysis: Seccomp

The using of seccomp filter limitate the execution of some syscall by the binary, this should be considered during exploitation. This is the policy applied using the c code above, and this will made available only some syscall which are: fstat, open, write, openat, read, close, mmap, munmap, lseek, newfstatat, exit, exit_group, readv, writev, rt_sigprocmask, gettid, getpid, tgkill

```cpp
scmp_filter_ctx ctx = seccomp_init(SCMP_ACT_KILL);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(fstat), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(open), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(write), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(openat), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(read), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(close), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(mmap), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(munmap), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(lseek), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(newfstatat), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(exit), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(exit_group), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(readv), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(writev), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(rt_sigprocmask), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(gettid), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(getpid), 0);
seccomp_rule_add(ctx, SCMP_ACT_ALLOW, SCMP_SYS(tgkill), 0);
seccomp_load(ctx);
```

### analysis: Stack Signature

In this binary there is a custom additional security check, that through a xor of the base pointer, the return address in the stack and a secret of 2 bytes, sign these data creating a signature value, that is checked at the end of every function. This is how the signature is created and stored (in the first 2-bytes of the return address). This is the verify procedure of the signature. This security system is not meant to be breakable, so to bypass it you need to calculate the secret and set the

```cpp
void __cyg_profile_func_enter (void *this_fn, void *call_site){
    __asm__ (
        "pop %%rbp;                             \n" //Reset stack pointers
        "pop %%rdx;                             \n" //Get return value

        "mov %[secret], %%ax;                   \n" //Assign value of the secret

        "mov $14, %%rcx;                        \n" //Set the number of bytes to write (excluding the first 2 of the ret pointer)
                                                    //Where will be written the signature, and that are 0x00
        "sig_calc__cyg_profile_func_enter:      \n" //INIT of loop
        "test %%rcx, %%rcx;                     \n" //Check if is the end of loop
        "je end_sig__cyg_profile_func_enter;    \n" //If is the end of loop, jump to the end of the loop
        "dec %%rcx;                             \n" //Decrement the number of bytes to write
        "xor (%%rbp), %%al;                     \n" //Calculating signature with the first byte of the secret
        "xor (%%rbp), %%ah;                     \n" //Calculating signature with the second byte of the secret
        "inc %%rbp;                             \n" //Increment pointer to next byte to sign
        "jmp sig_calc__cyg_profile_func_enter;  \n" //Loop
        "end_sig__cyg_profile_func_enter:       \n" //End of the loop
        "mov %%ax, (%%rbp);                     \n" //Assign signature to fist 2-bytes of return address (that is likely to be 0x0000)
        "sub $14, %%rbp;                        \n" //Reset base pointer

        "jmp *%%rdx;                            \n" //return to back function
        :
        : [secret] "r" (secret)
        : "memory"
    );
}
```

**Expected:** return address in the stack and a secret of 2 bytes, sign these data creating a signature value, that is checked at the end of every function.

### analysis: Stack Signature (command 2)

In this binary there is a custom additional security check, that through a xor of the base pointer, the return address in the stack and a secret of 2 bytes, sign these data creating a signature value, that is checked at the end of every function. This is how the signature is created and stored (in the first 2-bytes of the return address). This is the verify procedure of the signature. This security system is not meant to be breakable, so to bypass it you need to calculate the secret and set the

```cpp
void __cyg_profile_func_exit  (void *this_fn, void *call_site){
    __asm__ (
        "pop %%rbp;                             \n" //Reset stack pointers
        "pop %%rdx;                             \n" //Get return value

        "mov %[secret], %%ax;                   \n" //Assign value of the secret

        "mov $14, %%rcx;                        \n" //Set the number of bytes to write (excluding the first 2 of the ret pointer)
                                                    //Where will be written the signature, and that are 0x00
        "sig_calc__cyg_profile_func_exit:       \n" //INIT of loop
        "test %%rcx, %%rcx;                     \n" //Check if is the end of loop
        "je end_sig__cyg_profile_func_exit;     \n" //If is the end of loop, jump to the end of the loop
        "dec %%rcx;                             \n" //Decrement the number of bytes to write
        "xor (%%rbp), %%al;                     \n" //Calculating signature with the first byte of the secret
        "xor (%%rbp), %%ah;                     \n" //Calculating signature with the second byte of the secret
        "inc %%rbp;                             \n" //Increment pointer to next byte to sign
        "jmp sig_calc__cyg_profile_func_exit;   \n" //Loop
        "end_sig__cyg_profile_func_exit:        \n" //End of the loop
        "xor %%ax, (%%rbp);                     \n" //xor the value with the old_signature, this will reset the return pointer
        "mov (%%rbp), %%ax;                     \n" //Copy the signature space for the check to 0x0000 (avoid segfault)
        "sub $14, %%rbp;                        \n" //Reset base pointer

        "test %%ax, %%ax;                       \n" //Check if signature is correct
        "je end__cyg_profile_func_exit;         \n" //If not, jump to the return address
        "call __stack_signature_failed;         \n" //Call exit
        "end__cyg_profile_func_exit:            \n" //End of function

        "jmp *%%rdx;                            \n" //return
        :
        : [secret] "r" (secret)
        : "memory"
    );
}
```

**Expected:** return address in the stack and a secret of 2 bytes, sign these data creating a signature value, that is checked at the end of every function.

### analysis: Buffer overflow and print format string vuln in unsafe functions

print format string vuln Using gets in readline (that is vulnerable by design)

```cpp
void _println(char* str){
    if (SAFETY_ON){
        puts(str);
    }else{
        size_t len = _strlen(str);
        char buf[len+2];
        _memcpy(buf, str, len);
        buf[len] = '\n';
        buf[len+1] = 0;
        printf(buf);
    }
}
```

### analysis: Buffer overflow and print format string vuln in unsafe functions (command 2)

print format string vuln Using gets in readline (that is vulnerable by design)

```cpp
void _readline(char* buf, size_t size){
    char * res;
    if (SAFETY_ON){
        res = fgets(buf, size-1, stdin);
        buf[_strlen(buf)-1] = 0;
    }else{
        res = gets(buf);
    }
    if (res == NULL){
        fputs("Reading Failed\n", stderr);
        exit(1);
    }
}
```

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `SafePizzaOrders/README.md`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/SafePizzaOrders/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
