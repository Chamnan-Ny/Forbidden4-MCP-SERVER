# Gladiator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FD7307CCC91BD0F0`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Pwn/Gladiator/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Pwn/Gladiator/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

Will you come out of the arena alive? Format : <REDACTED_FLAG> Author : Ghizmo x SoEasY

## Concept

First, let's apply the usual pwn routine. The binary is'nt compiled as PIE and has no RELRO. The used GLIBC is the version 2.35. We can already deduce that we will probably have to overwrite the GOT to get a shell since malloc hooks are no longer available in this GLIBC version, and No RELRO means that there is no restrictions about overwriting the GOT.

## Objective

Reproduce the documented solution for Gladiator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Before exploiting
- Level 1 (NPC)
- Level 1 (NPC) (command 2)

## Tools

pwntools, gdb, checksec

## Phases

### analysis: Analysis

First, let's apply the usual pwn routine. The binary is'nt compiled as PIE and has no RELRO. The used GLIBC is the version 2.35. We can already deduce that we will probably have to overwrite the GOT to get a shell since malloc hooks are no longer available in this GLIBC version, and No RELRO means that there is no restrictions about overwriting the GOT.

```bash
checksec gladiator
[*] '/HeroCTF/Pwn/gladiator'
    Arch:     amd64-64-little
    RELRO:    No RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)

❯ ./libc.so.6 | head -n 1
GNU C Library (Ubuntu GLIBC 2.35-0ubuntu3.1) stable release version 2.35.
```

### exploitation: Before exploiting

Because the challenge deals with threads, it's important to start with some knowledge in our suitcase. Learning Thread programming basics in C can help to understand. Heap debugging commands are essential, such as vis, heap and bins in pwndbg. Threads debugging commands are also essential. Thread programming in C In short, here are the main functions: GDB - Threads When running the program in gdb, we can check the existing threads with : info threads Later, when threads are created, you can swit

```c
// Create a thread, with a routine function
int pthread_create(pthread_t *thread, const pthread_attr_t *attr, void *(*start_routine) (void *), void *arg);

// To wait for a thread to be finished
int pthread_join(pthread_t thread, void **retval);

// Thread exit
void pthread_exit (void * retval);

// Stop a thread
int pthread_cancel (pthread_t thread);

// To lock access to a variable for the other threads, to avoid access problems
int pthread_mutex_lock(pthread_mutex_t *mutex)
int pthread_mutex_unlock(pthread_mutex_t *mutex)

// To make a thread wait until a condition
int pthread_cond_wait (pthread_cond_t * cond, pthread_mutex_t * mutex);

// To signal that the condition is met, which wakes up the thread(s)
int pthread_cond_signal (pthread_cond_t * cond);
```

### analysis: Level 1 (NPC)

Gladiator Action Menu: Our actions are simple: Hit - Calls hit function which inflicts 1 damage Flurry of blows - Calls flurry_of_blows which calls hit up to 20 times Exit - Calls feigning_death which calls pthread_exit(NULL) which ends the program NPC Actions: Here is how the npc is created: So, we just have to kill him by spamming flurry_of_blows with 20 in arguments. Nothing important here, it's just to understand that "time" is very important with threads: Running it localy or remotely can b

Documented artifact:
========= ACTIONS =========
1) Hit
2) Fluuuuurrry of bloooows!
3) Exit

### analysis: Level 1 (NPC) (command 2)

Gladiator Action Menu: Our actions are simple: Hit - Calls hit function which inflicts 1 damage Flurry of blows - Calls flurry_of_blows which calls hit up to 20 times Exit - Calls feigning_death which calls pthread_exit(NULL) which ends the program NPC Actions: Here is how the npc is created: So, we just have to kill him by spamming flurry_of_blows with 20 in arguments. Nothing important here, it's just to understand that "time" is very important with threads: Running it localy or remotely can b

```c
while (gladiator->hp > 0 && npc->hp >= 0)
{
	sleep(1.5);
	npc->spell(&gladiator->hp, 1);
	
	if (!(npc->hp hp += 10;
	}
}
```

### analysis: Level 1 (NPC) (command 3)

Gladiator Action Menu: Our actions are simple: Hit - Calls hit function which inflicts 1 damage Flurry of blows - Calls flurry_of_blows which calls hit up to 20 times Exit - Calls feigning_death which calls pthread_exit(NULL) which ends the program NPC Actions: Here is how the npc is created: So, we just have to kill him by spamming flurry_of_blows with 20 in arguments. Nothing important here, it's just to understand that "time" is very important with threads: Running it localy or remotely can b

```c
npc_t *npc = create_npc(40, flurry_of_blows);
```

### analysis: Level 2 (Witch)

Next, you can choose an object to fight the witch. This menu is prompted in choose_object_level2(). We can see that the first two objects are useless. But the third, the Perlimpinpin bags seems very useful, since it performs a malloc for a pointer list bag_of_bags and we can malloc up to 10 perlimpinpin_t bag of size between 1 and 100. Here is the structure of perlimpinpin_t: We can see that it stores an index bags_nb, a size grams and a "magic" function, which can probably be useful. Gladiator

Documented artifact:
===== Objects =====
1) HP potion
2) Sharp blade
3) Perlimpinpin bags

### analysis: Level 2 (Witch) (command 2)

Next, you can choose an object to fight the witch. This menu is prompted in choose_object_level2(). We can see that the first two objects are useless. But the third, the Perlimpinpin bags seems very useful, since it performs a malloc for a pointer list bag_of_bags and we can malloc up to 10 perlimpinpin_t bag of size between 1 and 100. Here is the structure of perlimpinpin_t: We can see that it stores an index bags_nb, a size grams and a "magic" function, which can probably be useful. Gladiator

```c
typedef struct
{
	int64_t bags_nb;
	size_t grams;
	void (*magic)(void *);
} perlimpinpin_t;
```

### analysis: Level 2 (Witch) (command 3)

Next, you can choose an object to fight the witch. This menu is prompted in choose_object_level2(). We can see that the first two objects are useless. But the third, the Perlimpinpin bags seems very useful, since it performs a malloc for a pointer list bag_of_bags and we can malloc up to 10 perlimpinpin_t bag of size between 1 and 100. Here is the structure of perlimpinpin_t: We can see that it stores an index bags_nb, a size grams and a "magic" function, which can probably be useful. Gladiator

Documented artifact:
========= ACTIONS =========
1) Hit
2) Fluuuuurrry of bloooows!
3) Use your object
4) Exit

### analysis: Level 3 (Night king)

Again, we can choose an object to fight the night_king. This menu is prompted in choose_object_level3(). Nothing important with theses objects, except that we malloc a different size. Option 1 will malloc a size of 100, the second a size of 200, and the third a size of 60. Ok, well. Gladiation Action Menu: This menu is prompted in level3_actions(). Now, the actions are totally different, but it's typical heap menu: malloc / free / show Option 1: Malloc by index a size between 0 and 2000, up to (

Documented artifact:
======= Objects =======
1) Magic wand
2) Book of spells
3) Potion of invisibility

### analysis: Level 3 (Night king) (command 2)

Again, we can choose an object to fight the night_king. This menu is prompted in choose_object_level3(). Nothing important with theses objects, except that we malloc a different size. Option 1 will malloc a size of 100, the second a size of 200, and the third a size of 60. Ok, well. Gladiation Action Menu: This menu is prompted in level3_actions(). Now, the actions are totally different, but it's typical heap menu: malloc / free / show Option 1: Malloc by index a size between 0 and 2000, up to (

Documented artifact:
========= ENCHANT YOUR OBJECT =========
1) Add an enchantment
2) Remove an enchantment
3) Check enchantments
4) End of enchantments

### analysis: Level 3 (Night king) (command 3)

Again, we can choose an object to fight the night_king. This menu is prompted in choose_object_level3(). Nothing important with theses objects, except that we malloc a different size. Option 1 will malloc a size of 100, the second a size of 200, and the third a size of 60. Ok, well. Gladiation Action Menu: This menu is prompted in level3_actions(). Now, the actions are totally different, but it's typical heap menu: malloc / free / show Option 1: Malloc by index a size between 0 and 2000, up to (

```c
thread_army_t thread_army = invocation_army_of_the_dead(night_king);
if (thread_army.zombified_gladiator_nb == 10)
{
	fflushed_printf("\n[!] Zombie gladiators are coming for you!\n");
	gladiator->hp = 0;
	check_death(gladiator);
}
else
{
	for (int i = 1; i < thread_army.zombified_gladiator_nb; i++)
	{
		free(thread_army.army[i]);
	}
	fflushed_printf("[!] The army disapeared !\n");
	pthread_cancel(third_thread);
}
```

### analysis: Level 4 (God)

This time we can't choose object to fight the god. We directly have an action menu. Looking at the source code, we can see in level4_actions() that it's more restricted, we have less actions and probably more to do, since we want a shell. We have up to 10 mallocs, of size between 0 and 0x68, and we can't fill them with data directly, we now have an edit action to do so. It's still possible to free and read. And we can make a large malloc to leak by sending it in unsortedbin. The god actions are

Documented artifact:
========= COMMANDMENTS =========
1) Take a page for a commandment
2) Rewrite a commandment
3) Delete what I wrote
4) Check what I wrote before

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Pwn/Gladiator/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Pwn/Gladiator/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
