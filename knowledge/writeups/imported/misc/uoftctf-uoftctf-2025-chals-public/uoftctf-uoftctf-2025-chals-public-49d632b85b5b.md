# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A528789325365E5E`
> Repository: UofTCTF/uoftctf-2025-chals-public
> Original path: hash-table-as-a-service/chall.c
> Source: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/hash-table-as-a-service/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Uoftctf 2025 Chals Public
**Difficulty:** 

## Description

include  include  include  include  define NUM_HASHTABLE 20

## Concept

include  include  include  include  define NUM_HASHTABLE 20

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- miscellaneous

## Phases

### analysis: Review the documented script

include  include  include  include  define NUM_HASHTABLE 20

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 

#define NUM_HASHTABLE 20

int setup(){
    setvbuf(stdin,NULL,_IONBF,0);
    setvbuf(stdout,NULL,_IONBF,0);
}

typedef struct
{
    int key;
    char value[8];
} hashEntry;

typedef struct
{
    size_t size;
    hashEntry *entries;
} hashTable;

hashTable hashTables[NUM_HASHTABLE];
hashEntry empty = {0};

int allocHashTable(size_t size, hashTable *ptr){
    hashEntry *entries = malloc(size*sizeof(hashEntry));
    if (entries == NULL) return 1;
    ptr->size = size;
    ptr->entries = entries;
    return 0;
}

hashEntry *getHashTable(hashTable *table, int key){
    size_t index = key % (table->size);
    hashEntry *entries = table->entries;
    while (entries[index].key != key){
        if (memcmp(&empty, &(entries[index]), sizeof(hashEntry)) == 0) 
            break; // if hash entry is all 0 bytes then assume it is empty
        index = index + 1;
    }

    return &(entries[index]);
}

void menu(){
    printf("1. New Hash Table\n2. Set\n3. Get\n4. Exit\n");
}

int getChoice(){
    int result;
    printf("> ");
    scanf("%d", &result);
    getc(stdin);
    return result;
}

int main(){
    setup();
    menu();
    int repeat = 1;
    int index, key;
    size_t size;
    hashEntry *entry;
    while (repeat)
    {
        int choice = getChoice();
        switch (choice)
        {
        case 1:
            printf("Index: ");
            scanf("%d", &index);
            if (0 > index || index >= NUM_HASHTABLE) exit(0);
            if (hashTables[index].entries != NULL){
                printf("That index has been used\n");
                break;
            }
            printf("Size: ");
            scanf("%ld", &size);
            if (allocHashTable(size, &(hashTables[index]))){
                printf("Allocation failed");
                exit(0);
            }
            break;
        case 2:
            printf("Index: ");
            scanf("%d", &index);
            printf("Key: ");
            scanf("%d", &key);

            entry = getHashTable(&(hashTables[index]), key);
            entry->key = key;
            printf("Value: ");
            read(0, entry->value, 8);
            break;
        case 3:
            printf("Index: ");
            scanf("%d", &index);
            printf("Key: ");
            scanf("%d", &key);

            entry = getHashTable(&(hashTables[index]), key);
            if (entry->key != key){
                printf("Not found\n");
                break;
            }
            printf("Value: %.8s", entry->value);
            break;
        case 4:
            repeat = 0;
            break;
        default:
            printf("That is not an option\n");
            break;
        }
    }
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `UofTCTF/uoftctf-2025-chals-public`
- Path: `hash-table-as-a-service/chall.c`
- Commit: `86cbd20dd46d8548862b448eb1730a1ee998cdb3`
- URL: https://github.com/UofTCTF/uoftctf-2025-chals-public/blob/86cbd20dd46d8548862b448eb1730a1ee998cdb3/hash-table-as-a-service/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
