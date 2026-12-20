# pwn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CCA7FCBB248C2B21`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: pwn/pwn-krwx/challenge/pwn.c
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-krwx/challenge/pwn.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

include  include  include  include  include  include  define DEV_NAME "pwn" define CMD_PWN_WRITE 0x1337 define CMD_PWN_READ  0x1338 define CMD_PWN_EXEC  0x1339

## Concept

include  include  include  include  include  include  define DEV_NAME "pwn" define CMD_PWN_WRITE 0x1337 define CMD_PWN_READ  0x1338 define CMD_PWN_EXEC  0x1339

## Objective

Use the documented pwn script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- pwn
- binary_exploitation

## Tools

file

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  define DEV_NAME "pwn" define CMD_PWN_WRITE 0x1337 define CMD_PWN_READ  0x1338 define CMD_PWN_EXEC  0x1339

**Expected:** The script's inputs and assumptions match the target.

### exploitation: pwn

Run the documented pwn script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 

MODULE_LICENSE("GPL");
MODULE_AUTHOR("prosti");
MODULE_DESCRIPTION("ToH CTF 2025");

#define DEV_NAME "pwn"

#define CMD_PWN_WRITE 0x1337
#define CMD_PWN_READ  0x1338
#define CMD_PWN_EXEC  0x1339

static void (* pwn_function)(void);
static unsigned long exec_called = 0xdeadbeefcafebabe;

static DEFINE_MUTEX(mutex);

static void pwn_nop(void);
static int pwn_open(struct inode *inode, struct file *file);
static int pwn_release(struct inode *inode, struct file *file);
static long int pwn_ioctl(struct file *filp, unsigned int cmd, unsigned long arg);

static struct file_operations pwn_ops = {
    .owner = THIS_MODULE,
    .open = pwn_open,
    .release = pwn_release,
    .unlocked_ioctl = pwn_ioctl
};

struct miscdevice pwn_dev = {
    .minor = MISC_DYNAMIC_MINOR,
    .name = DEV_NAME,
    .fops = &pwn_ops
};

static void pwn_nop(void){
    return;
}

static long int pwn_ioctl(struct file *filp, unsigned int cmd, unsigned long arg){
    long int result = 0;

    mutex_lock(&mutex);

    switch(cmd){
        case CMD_PWN_WRITE:
            if((result = copy_from_user(&pwn_function, (void (*)(void))arg, sizeof(pwn_function))))
                printk(KERN_INFO "pwn: copy_from_user failed");
            break;
        case CMD_PWN_READ:
            if((result = copy_to_user((void (*)(void))arg, &pwn_function, sizeof(pwn_function))))
                printk(KERN_INFO "pwn: copy_to_user failed");
            
            break;
        case CMD_PWN_EXEC:
            if(exec_called != 0xdeadbeefcafebabe){
                result = -1;
                goto pwn_ioctl_end;
            }
            
            pwn_ops.unlocked_ioctl = NULL;
            pwn_dev.fops = NULL;
            exec_called = 0;

            pwn_function();
            break;
    }

pwn_ioctl_end:
    mutex_unlock(&mutex);

    return result;
}

static int pwn_open(struct inode *inode, struct file *file){
    return 0;
}

static int pwn_release(struct inode *inode, struct file *file){
    return 0;
}

static int __init pwn_init(void){
    int result = 0;
    printk(KERN_INFO "pwn: initializing device");
    
    mutex_init(&mutex);

    result = misc_register(&pwn_dev);

    if(result < 0){
        printk(KERN_WARNING "pwn: misc_register failed");
        return result;
    }

    pwn_function = pwn_nop;
    return 0;
}

static void __exit pwn_exit(void){
    printk(KERN_INFO "pwn: unregistering device");
    misc_deregister(&pwn_dev);
}

module_init(pwn_init);
module_exit(pwn_exit);
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `pwn/pwn-krwx/challenge/pwn.c`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/pwn/pwn-krwx/challenge/pwn.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
