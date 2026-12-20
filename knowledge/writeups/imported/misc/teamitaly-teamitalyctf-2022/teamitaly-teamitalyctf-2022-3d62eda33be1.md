# chall

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AEEB0738E66BC367`
> Repository: TeamItaly/TeamItalyCTF-2022
> Original path: SafePizzaOrders/src/chall.c
> Source: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/SafePizzaOrders/src/chall.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** TeamItalyCTF 2022
**Difficulty:** 

## Description

include  include  include  include  include  include  include  include  include  define MAX_ORDERS 20 define MAX_TITLE_LENGTH 20 define MAX_ORDER_LENGTH 200 define SAFETY_ON (orders[0] != NULL && orders[0]->description[0] == '1') define VALID_ORDER_IND(__ind) (__ind >= 0 && __ind <= MAX_ORDERS)

## Concept

include  include  include  include  include  include  include  include  include  define MAX_ORDERS 20 define MAX_TITLE_LENGTH 20 define MAX_ORDER_LENGTH 200 define SAFETY_ON (orders[0] != NULL && orders[0]->description[0] == '1') define VALID_ORDER_IND(__ind) (__ind >= 0 && __ind <= MAX_ORDERS)

## Objective

Use the documented chall script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- chall
- miscellaneous
- Node.js

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  include  include  define MAX_ORDERS 20 define MAX_TITLE_LENGTH 20 define MAX_ORDER_LENGTH 200 define SAFETY_ON (orders[0] != NULL && orders[0]->description[0] == '1') define VALID_ORDER_IND(__ind) (__ind >= 0 && __ind <= MAX_ORDERS)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: chall

Run the documented chall script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

//Orders Structure

#define MAX_ORDERS 20
#define MAX_TITLE_LENGTH 20
#define MAX_ORDER_LENGTH 200

struct order {
    char by[MAX_TITLE_LENGTH];
    char description[MAX_ORDER_LENGTH];
} *orders[MAX_ORDERS+1];

int last_order;

#define SAFETY_ON (orders[0] != NULL && orders[0]->description[0] == '1')
#define VALID_ORDER_IND(__ind) (__ind >= 0 && __ind size = size;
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

void unlink_malloc_node(struct malloc_node *prev, struct malloc_node *node){
    if (prev == NULL){
        head_malloc_pointer = node->next;
        if (node->next == NULL) tail_malloc_pointer = NULL;
    }else{
        prev->next = node->next;
    }
    if (node->next == NULL) tail_malloc_pointer = prev;
}

bool safe_free(void * ptr){
    if(ptr == NULL) return false;
    struct malloc_node* node = MALLOC_NODE_BY_MEM(ptr);
    struct malloc_node* prev_pointer = NULL;
    for(struct malloc_node* p = head_malloc_pointer; p!=NULL; p = p->next){
        if (p == node){
            unlink_malloc_node(prev_pointer, p);
            if (munmap(node, node->size+sizeof(struct malloc_node)) != 0){
                fputs("Mapping Failed\n", stderr);
                exit(1);
            }
            return true;
        }
        prev_pointer = p;
    }
    return false;
}

void _free(void* ptr){
    if (!safe_free(ptr)) free(ptr);
}

void* safe_memcpy ( void * destination, const void * source, size_t num ){
    for (size_t i=0; iby, title, MAX_TITLE_LENGTH);
    _strncpy(orders[ind]->description, content, MAX_ORDER_LENGTH);
    return true;
}

bool unset_order(unsigned int ind){
    if (!VALID_ORDER_IND(ind)) return false;
    if (orders[ind] == NULL) return false;
    _free(orders[ind]);
    orders[ind] = NULL;
    return true;
}

void orders_fast_list(){
    _println("*******************************");
    for(size_t i=1;iby);
        }
    }
    _println("*******************************");
}

void banner(){
    FILE* banner = fopen("banner.txt","r");
    if (banner == NULL){
        puts("No banner for you :(");
    }else{
        size_t size = fsize(banner)+1;
        char* content = (char *)malloc(size);
        if (content == NULL){
            fputs("We check also if malloc returns 0, Nothing to do :)\n", stderr);
            exit(1);
        }else{
            content[size-1] = 0;
            size_t tmp = fread(content,sizeof(char), size,  banner);
            puts(content);
            free(content);
        }
    }
    
}

int interactive_order_choose(){
    while (true){
        printf("Choose order (from %d to %d) > ", 1, MAX_ORDERS);
        int res = readint();
        if (res = 1 && res  ");
    _readline(title, MAX_TITLE_LENGTH);
    printf("Description > ");
    _readline(content, MAX_ORDER_LENGTH);
    if(set_order(ind, title, content)){
        _println("Done!");
    }else{
        _println("Operation Failed!");
    }
}

int get_free_orderid(){
    for(size_t i=1;i OrderID: %d, Ordered-By: %s", ind, orders[ind]->by);
    if (!SAFETY_ON){
        printf("\n---> Advanced details: %p",orders[ind]);
    }
    _println("\n***********************************");
    _println(orders[ind]->description);
    _println("***********************************");
}

void initialize(){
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
    setvbuf(stdin, 0, _IONBF, 0);
    setvbuf(stdout, 0, _IONBF, 0);
    setvbuf(stderr, 0, _IONBF, 0);
    set_order(0,"SAFETY MODE", "1");
    last_order = -1;
}

int menu(){
    _println("----------------------------");
    _println("Choose an option:\n");
    _println("1) Add an order");
    _println("2) Edit order");
    _println("3) Remove order");
    _println("4) View order");
    _println("5) View last opened order");
    _println("6) Re-Add/Edit last opened order");
    _println("7) Delete last opened order");
    _println("8) View all orders");
    _println("9) Delete all orders");
    _println("-1) Exit");
    printf("\n> ");
    int res = readint();
    _println("----------------------------");
    return res;
}

int main(){

    initialize();
    banner();
    
    while (true){
        switch(menu()){
            case -1:
                _println("Shutting down...");                       
                return 0;
            case 1:
                interactive_set_order(get_free_orderid());
                break;
            case 2:
                orders_fast_list();
                interactive_set_order(interactive_order_choose());
                break;
            case 3:
                orders_fast_list();
                interactive_unset_order(interactive_order_choose());
                break;
            case 4:
                order_print(interactive_order_choose());
                break;
            case 5:{
                if (last_order<0) _println("No order opened");
                else order_print(last_order);
                break;
            }
            case 6:{
                if (last_order<0) _println("No order opened");
                else interactive_set_order(last_order);
                break;
            }
            case 7:{
                if (last_order<0) _println("No order opened");
                else interactive_unset_order(last_order);
                break;
            }
            case 8:{
                for(size_t i=1;i<=MAX_ORDERS;i++)
                    if (orders[i] != NULL) order_print(i);
                break;
            }
            case 9:{
                for(size_t i=1;i<=MAX_ORDERS;i++) unset_order(i);
                _println("All orders deleted!");
                break;
            }
            default:{
                _println("Invalid option");
                break;
            }
        }
    }
}

//gcc chall.c -o chall -std=gnu99 -finstrument-functions -lseccomp
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TeamItaly/TeamItalyCTF-2022`
- Path: `SafePizzaOrders/src/chall.c`
- Commit: `56f6d1c2a951132080269782c451692150518d44`
- URL: https://github.com/TeamItaly/TeamItalyCTF-2022/blob/56f6d1c2a951132080269782c451692150518d44/SafePizzaOrders/src/chall.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
