---
id: challenge-www2exec-atexit-tls-storage-other-mangled-pointers-4044b7
name: WWW2Exec - atexit(), TLS Storage & Other mangled Pointers
description: {% hint style="danger" %} Nowadays is very weird to exploit this! {% endhint %} atexit() is a function to which other functions are passed as parameters. These functions will be executed when executing an exit() or the return of the main.\ If you can modify the address of any of these functions to point to a shellcode for example, you will gain control of the process, but this is currently more complicated.\ Currently the addresses to the functions to be executed are hidden behind several structures and finally the address to which it points are not the addresses of the functions, but are encr
category: pwn
triggers: [www2exec - atexit tls storage other mangled pointers, rop, unknown, www2exec, atexit, tls, storage, other, mangled, pointers]
tools: [gdb]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-26f133de4282
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# WWW2Exec - atexit(), TLS Storage & Other mangled Pointers

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-26f133de4282.json` (`TECH-7F47BAD4F12A9DC1`)
**Source validation:** `imported`

## When to use

- WWW2Exec - atexit(), TLS Storage & Other mangled Pointers
- rop
- Unknown

## Steps

### 1. link\_map

As explained in this post, If the program exits using return or exit() it'll run run_exit_handlers() which will call registered destructors. {% hint style="danger" %} If the program exits via _exit() function, it'll call the exit syscall and the exit handlers will not be executed. So, to confirm run_exit_handlers() is executed you can set a breakpoint on it. {% endhint %} The important code is (source): Note how map -> l_addr + fini_array -> d_un.d_ptr is used to calculate the position of the ar

```bash
/* Next try the old-style destructor.  */
ElfW(Dyn) *fini = map->l_info[DT_FINI];
if (fini != NULL)
  DL_CALL_DT_FINI (map, ((void *) map->l_addr + fini->d_un.d_ptr));
}
```

**Expected:** ElfW(Dyn) *fini_array = map->l_info[DT_FINI_ARRAY]; if (fini_array != NULL) { ElfW(Addr) *array = (ElfW(Addr) *) (map->l_addr + fini_array->d_un.d_ptr); size_t sz = (map->l_info[DT_FINI_ARRAYSZ]->d_un.d_val / sizeof (ElfW(Addr))); while (sz-- > 0) ((fini_t) array[sz]) (); } [...] // This is the d_un structure ptype l->l_info[DT_FINI_ARRAY]->d_un type = union { Elf64_Xword d_val; // address of function that will be called, we put our onegadget here Elf64_Addr d_ptr; // offset from l->l_addr of ou

### 2. TLS-Storage dtor\_list overwrite in **`__run_exit_handlers`**

As explained here, if a program exits via return or exit(), it'll execute run_exit_handlers() which will call any destructors function registered. Code from _run_exit_handlers(): Code from call_tls_dtors(): For each registered function in tls_dtor_list, it'll demangle the pointer from cur->func and call it with the argument cur->obj. Using the tls function from this fork of GEF, it's possible to see that actually the dtor_list is very close to the stack canary and PTR\_MANGLE cookie. So, with an

```bash
/* Call all functions registered with `atexit' and `on_exit',
   in the reverse of the order in which they were registered
   perform stdio cleanup, and terminate program execution with STATUS.  */
void
attribute_hidden
__run_exit_handlers (int status, struct exit_function_list **listp,
                     bool run_list_atexit, bool run_dtors)
{
  /* First, call the TLS destructors.  */
#ifndef SHARED
  if (&__call_tls_dtors != NULL)
#endif
    if (run_dtors)
      __call_tls_dtors ();
```

**Expected:** typedef void (*dtor_func) (void *); struct dtor_list //struct added { dtor_func func; void *obj; struct link_map *map; struct dtor_list *next; }; [...] /* Call the destructors. This is called either when a thread returns from the initial function or when the process exits via the exit function. */ void __call_tls_dtors (void) { while (tls_dtor_list) // parse the dtor_list chained structures { struct dtor_list *cur = tls_dtor_list; // cur point to tls-storage dtor_list dtor_func func = cur->func;

### 3. TLS-Storage dtor\_list overwrite in **`__run_exit_handlers`** (command 2)

As explained here, if a program exits via return or exit(), it'll execute run_exit_handlers() which will call any destructors function registered. Code from _run_exit_handlers(): Code from call_tls_dtors(): For each registered function in tls_dtor_list, it'll demangle the pointer from cur->func and call it with the argument cur->obj. Using the tls function from this fork of GEF, it's possible to see that actually the dtor_list is very close to the stack canary and PTR\_MANGLE cookie. So, with an Documented artifact: 0x00007fc390444dd4 : mov rax,QWORD PTR [rbx] --> mangled ptr 0x00007fc390444dd7 : ror rax,0x11 --> rotate of 17 bits 0x00007fc390444ddb : xor rax,QWORD PTR fs:0x30 --> xor with PTR_MANGLE

**Expected:** typedef void (*dtor_func) (void *); struct dtor_list //struct added { dtor_func func; void *obj; struct link_map *map; struct dtor_list *next; }; [...] /* Call the destructors. This is called either when a thread returns from the initial function or when the process exits via the exit function. */ void __call_tls_dtors (void) { while (tls_dtor_list) // parse the dtor_list chained structures { struct dtor_list *cur = tls_dtor_list; // cur point to tls-storage dtor_list dtor_func func = cur->func;

### 4. Other mangled pointers in **`__run_exit_handlers`**

This technique is explained here and depends again on the program exiting calling return or exit() so run_exit_handlers() is called. Let's check more code of this function: The variable f points to the initial structure and depending on the value of f->flavor different functions will be called.\ Depending on the value, the address of the function to call will be in a different place, but it'll always be demangled. Moreover, in the options ef_on and ef_cxa it's also possible to control an argumen

```bash
while (true)
    {
      struct exit_function_list *cur;

    restart:
      cur = *listp;

      if (cur == NULL)
	{
	  /* Exit processing complete.  We will not allow any more
	     atexit/on_exit registrations.  */
	  __exit_funcs_done = true;
	  break;
	}

      while (cur->idx > 0)
	{
	  struct exit_function *const f = &cur->fns[--cur->idx];
	  const uint64_t new_exitfn_called = __new_exitfn_called;

	  switch (f->flavor)
	    {
	      void (*atfct) (void);
	      void (*onfct) (int status, void *arg);
	      void (*cxafct) (void *arg, int status);
	      void *arg;

	    case ef_free:
	    case ef_us:
	      break;
	    case ef_on:
	      onfct = f->func.on.fn;
	      arg = f->func.on.arg;
	      PTR_DEMANGLE (onfct);

	      /* Unlock the list while we call a foreign function.  */
	      __libc_lock_unlock (__exit_funcs_lock);
	      onfct (status, arg);
	      __libc_lock_lock (__exit_funcs_lock);
	      break;
	    case ef_at:
	      atfct = f->func.at;
	      PTR_DEMANGLE (atfct);

	      /* Unlock the list while we call a foreign function.  */
	      __libc_lock_unlock (__exit_funcs_lock);
	      atfct ();
	      __libc_lock_lock (__exit_funcs_lock);
	      break;
	    case ef_cxa:
	      /* To avoid dlclose/exit race calling cxafct twice (BZ 22180),
		 we must mark this function as ef_free.  */
	      f->flavor = ef_free;
	      cxafct = f->func.cxa.fn;
	      arg = f->func.cxa.arg;
	      PTR_DEMANGLE (cxafct);

	      /* Unlock the list while we call a foreign function.  */
	      __libc_lock_unlock (__exit_funcs_lock);
	      cxafct (arg, status);
	      __libc_lock_lock (__exit_funcs_lock);
	      break;
	    }

	  if (__glibc_unlikely (new_exitfn_called != __new_exitfn_called))
	    /* The last exit function, or another thread, has registered
	       more exit functions.  Start the loop over.  */
	    goto restart;
	}

      *listp = cur->next;
      if (*listp != NULL)
	/* Don't free the last element in the chain, this is the statically
	   allocate element.  */
	free (cur);
    }

  __libc_lock_unlock (__exit_funcs_lock);
```

**Expected:** return or exit() so run_exit_handlers() is called.

## Placeholders to review

`DT_FINI`, `NULL`, `DL_CALL_DT_FINI`, `STATUS`, `TLS`, `SHARED`, `PTR_DEMANGLE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
