# rev2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-04CCE60926D36097`
> Repository: nobodyisnobody/write-ups
> Original path: WACON.CTF.2023/pwn/flash-memory/rev2.c
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/WACON.CTF.2023/pwn/flash-memory/rev2.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** WACON.CTF.2023
**Difficulty:** 

## Description

include  include  include  include  define NUM_THREADS 16

## Concept

include  include  include  include  define NUM_THREADS 16

## Objective

Use the documented rev2b script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- rev2
- binary_exploitation
- rev2b
- rev3

## Phases

### analysis: Review the documented script

include  include  include  include  define NUM_THREADS 16

**Expected:** The script's inputs and assumptions match the target.

### exploitation: rev2

Run the documented rev2 script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define NUM_THREADS 16

// Structure to hold thread arguments
struct ThreadArgs {
    uint64_t value;
    int offset;
};

unsigned long long crc_32_1420(unsigned long long dataStart, unsigned long long dataLength)
{
  unsigned int crc32Polynomial; // ecx
  int bitIndex; // [rsp+0h] [rbp-24h]
  unsigned long long byteIndex; // [rsp+4h] [rbp-20h]
  unsigned int checksum; // [rsp+10h] [rbp-14h]

  checksum = -1;
  for ( byteIndex = 0LL; byteIndex > 1);
    }
  }
  return ~checksum;
}

// Function executed by each thread
void *threadFunction(void *arg) {
unsigned long long o, real;

	struct ThreadArgs *args = (struct ThreadArgs *)arg;
	uint64_t value = args->value;
	int offset = args->offset;

	for (o = 0x550000000+offset; o\n", argv[0]);
		exit(0);
	}
	val = strtoull(argv[1], NULL,16);

    // Create and launch threads
    for (int i = 0; i < NUM_THREADS; i++) {
        threadArgs[i].value = val; // 64-bit value
        threadArgs[i].offset = i;

        int result = pthread_create(&threads[i], NULL, threadFunction, &threadArgs[i]);
        if (result != 0) {
            perror("pthread_create");
            return 1;
        }
    }

    // Wait for any one thread to return
    int index;
    void *thread_result;
    pthread_join(threads[index], &thread_result);

    uint64_t returned_value = (uint64_t)thread_result;
//    printf("Thread %d has returned with value: %p\n", index, returned_value);

    // Optionally, you can wait for the remaining threads to finish using pthread_join
    exit(0);
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: rev2b

Run the documented rev2b script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define NUM_THREADS 16

// Structure to hold thread arguments
struct ThreadArgs {
    uint64_t value;
    int offset;
};

unsigned long long crc_32_1420(unsigned long long dataStart, unsigned long long dataLength)
{
  unsigned int crc32Polynomial; // ecx
  int bitIndex; // [rsp+0h] [rbp-24h]
  unsigned long long byteIndex; // [rsp+4h] [rbp-20h]
  unsigned int checksum; // [rsp+10h] [rbp-14h]

  checksum = -1;
  for ( byteIndex = 0LL; byteIndex > 1);
    }
  }
  return ~checksum;
}

// Function executed by each thread
void *threadFunction(void *arg) {
unsigned long long o, real;

	struct ThreadArgs *args = (struct ThreadArgs *)arg;
	uint64_t value = args->value;
	int offset = args->offset;

	for (o = 0x550000000+offset; o\n", argv[0]);
		exit(0);
	}
	val = strtoull(argv[1], NULL,16);

    // Create and launch threads
    for (int i = 0; i < NUM_THREADS; i++) {
        threadArgs[i].value = val; // 64-bit value
        threadArgs[i].offset = i;

        int result = pthread_create(&threads[i], NULL, threadFunction, &threadArgs[i]);
        if (result != 0) {
            perror("pthread_create");
            return 1;
        }
    }

    // Wait for any one thread to return
    int index;
    void *thread_result;
    pthread_join(threads[index], &thread_result);

    uint64_t returned_value = (uint64_t)thread_result;
//    printf("Thread %d has returned with value: %p\n", index, returned_value);

    // Optionally, you can wait for the remaining threads to finish using pthread_join
    exit(0);
}
```

**Expected:** The script produces the documented output or exploit result.

### exploitation: rev3

Run the documented rev3 script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define NUM_THREADS 16

// Structure to hold thread arguments
struct ThreadArgs {
    uint64_t value;
    int offset;
};

unsigned long long crc_32_1420(unsigned long long dataStart, unsigned long long dataLength)
{
  unsigned int crc32Polynomial; // ecx
  int bitIndex; // [rsp+0h] [rbp-24h]
  unsigned long long byteIndex; // [rsp+4h] [rbp-20h]
  unsigned int checksum; // [rsp+10h] [rbp-14h]

  checksum = -1;
  for ( byteIndex = 0LL; byteIndex > 1);
    }
  }
  return ~checksum;
}

// Function executed by each thread
void *threadFunction(void *arg) {
unsigned long long o, real;

	struct ThreadArgs *args = (struct ThreadArgs *)arg;
	uint64_t value = args->value;
	int offset = args->offset;

	for (o = 0x7e0000000+offset; o\n", argv[0]);
		exit(0);
	}
	val = strtoull(argv[1], NULL,16);

    // Create and launch threads
    for (int i = 0; i < NUM_THREADS; i++) {
        threadArgs[i].value = val; // 64-bit value
        threadArgs[i].offset = i;

        int result = pthread_create(&threads[i], NULL, threadFunction, &threadArgs[i]);
        if (result != 0) {
            perror("pthread_create");
            return 1;
        }
    }

    // Wait for any one thread to return
    int index;
    void *thread_result;
    pthread_join(threads[index], &thread_result);

    uint64_t returned_value = (uint64_t)thread_result;
//    printf("Thread %d has returned with value: %p\n", index, returned_value);

    // Optionally, you can wait for the remaining threads to finish using pthread_join
    exit(0);
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `WACON.CTF.2023/pwn/flash-memory/rev2.c`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/WACON.CTF.2023/pwn/flash-memory/rev2.c
- Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/WACON.CTF.2023/pwn/flash-memory/rev2b.c
- Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/WACON.CTF.2023/pwn/flash-memory/rev3.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
