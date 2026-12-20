# bfsmatrix

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CFC0A3551797E832`
> Repository: nobodyisnobody/write-ups
> Original path: Blue.Frost.Security.challenges/bfsmatrix/README.md
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/Blue.Frost.Security.challenges/bfsmatrix/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Blue Frost Security published a small kernel challenge at OffensiveCon 2023, then make it public for everyone to give it a try: https://twitter.com/bluefrostsec/status/1665999954433720321?s=20 It was a small and easy kernel challenge, and here is a write-up for it:

## Concept

There is an UAF vulnerability, when you linked many matrix together, if you release one of them in between, the previous linked matrix still has a pointer to it. So trying to write a byte to the previous linked matrix, will write in the just freed matrix.. that's the vulnerability we will exploit. So here is the plan: first we will allocate five matrix named fd1,fd2,fd3,fd4 and fd5, like this: fd1 = matrix_new(); fd2 = matrix_new(); fd3 = matrix_new(); fd4 = matrix_new(); fd5 = matrix_new(); like you can see in the picture above each matrix is allocated in the kmalloc-64 slub cache, and the data, that is initialized as 64x64 size, is allocated in the Kmalloc-4k cache. second step is to link

## Objective

Reproduce the documented solution for bfsmatrix and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1 - Challenge Overview
- 1 - Challenge Overview (command 2)
- 2 - The vulnerability
- 2 - The vulnerability (command 2)

## Tools

python, file

## Phases

### analysis: 1 - Challenge Overview

The challenge is a device driver running on kernel 6.0.15. The driver source code is provided, and the kernel and module with debug symbols are provided too. so... in the driver you can create a matrix structure which is addressable by a filedescriptor, the matrix structure look like this: the rows and cols values are initialized to 64 by 64, and a chunk of (64 * 64 --> 4096 bytes) is allocated by default for each matrix. the task pointer is initialized to point on current user task structure. y

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define MAX_MATRIX_NAME 16
#define DEF_MATRIX_ROWS 64
#define DEF_MATRIX_COLS 64
#define MAX_MATRIX_ROWS 1000
#define MAX_MATRIX_COLS 1000
#define DEF_MATRIX_NAME "default_matrix"

struct matrix
{
  int rows;                 // number of rows in the matrix
  int cols;                 // number of columns in the matrix
  uint8_t* data;            // 1-d backing data (rows x cols size)
  char name[MAX_MATRIX_NAME]; // name of the matrix
  struct matrix* link;      // linked peer
  struct task_struct* task; // owner of the object
  spinlock_t lock;          // fine grained locking
};

struct matrix_info
{
  int rows;
  int cols;
};

struct matrix_pos
{
  int row;
  int col;
  uint8_t byte;
};

#define IOCTL_MATRIX_SET_NAME _IOWR('s', 1, void*)
#define IOCTL_MATRIX_GET_NAME _IOWR('s', 2, void*)
#define IOCTL_MATRIX_GET_INFO _IOWR('s', 3, struct matrix_info)
#define IOCTL_MATRIX_SET_INFO _IOWR('s', 4, struct matrix_info)
#define IOCTL_MATRIX_GET_POS  _IOWR('s', 5, struct matrix_pos)
#define IOCTL_MATRIX_SET_POS  _IOWR('s', 6, struct matrix_pos)
#define IOCTL_MATRIX_DO_LINK  _IOWR('s', 7, int)

static int matrix_open(struct inode* inode, struct file* file);
static int matrix_release(struct inode* inode, struct file* file);
static int matrix_do_link(struct matrix* matrix, int ufd);

static void reset_matrix_locked(struct matrix* matrix)
{
  if (matrix)
  {
    matrix->rows = 0;
    matrix->cols = 0;
    if (matrix->link)
      matrix->link->link = NULL;
  }
}

static int bfs_matrix_pos(
  struct matrix* matrix,
  struct matrix_pos __user* upos,
  int write)
{
  uint8_t* byte = NULL;
  struct matrix* target = NULL;

  struct matrix_pos kpos = {0};
  if (copy_from_user(&kpos, upos, sizeof(struct matrix_pos)))
    return -EFAULT;

  spin_lock(&matrix->lock);

  // if write mode, then we use the link
  if (write)
  {
    if (matrix->link)
    {
      target = matrix->link;
      spin_lock(&target->lock);
    }

    spin_unlock(&matrix->lock);
  }
  else
  {
    target = matrix;
  }

  // if we try to write to a matrix without a link then bail out
  if (! target)
    return -EINVAL;

  // check the given row is in bounds
  if (kpos.row = target->rows)
    goto err;

  // check the given column is in bounds
  if (kpos.col = target->cols)
    goto err;

  /* access the matrix in column major order
   *
   *     [ 1 2 3 ]
   * A = [ 4 5 6 ]
   *     [ 7 8 9 ]
   *
   * 1-D (column-major) A (rows=3, cols=3)= [ 1 4 7 2 5 8 3 6 9]
   * min_row=0 max_row=2, min_col=0, max_col=2
   * row=0,col=0 A[0][0] = (0 * 3) + 0 = A[0] = 1
   * row=1,col=2 A[1][2] = (2 * 3) + 1 = A[7] = 6
   * row=2,col=2 A[2][2] = (2 * 3) + 2 = A[8] = 9
   */

  byte = &target->data[kpos.col * target->cols + kpos.row];

  if (write)
    *byte = kpos.byte;
  else
    kpos.byte = *byte;

  spin_unlock(&target->lock);

  if (copy_to_user(upos, &kpos, sizeof(struct matrix_pos)))
    return -EFAULT;

  return 0;

err:
  spin_unlock(&target->lock);
  return -EINVAL;
}

static int matrix_get_info(struct matrix* matrix, struct matrix_info __user* info)
{
  struct matrix_info kinfo = { 0 };
  kinfo.rows = matrix->rows;
  kinfo.cols = matrix->cols;
  if (copy_to_user(info, &kinfo, sizeof(struct matrix_info)))
    return -EFAULT;
  return 0;
}

static int matrix_set_info(struct matrix* matrix, struct matrix_info __user* info)
{
  struct matrix_info kinfo = {0};
  if (copy_from_user(&kinfo, info, sizeof(struct matrix_info)))
    return -EFAULT;

  if (kinfo.rows  MAX_MATRIX_ROWS)
    return -EINVAL;

  if (kinfo.cols  MAX_MATRIX_COLS)
    return -EINVAL;

  spin_lock(&matrix->lock);

  matrix->rows = kinfo.rows;
  matrix->cols = kinfo.cols;

  if (matrix->data)
    kfree(matrix->data);

  matrix->data = kmalloc(matrix->rows * matrix->cols, GFP_KERNEL);
  if (! matrix->data)
  {
    reset_matrix_locked(matrix);
    spin_unlock(&matrix->lock);
    return -ENOMEM;
  }

  spin_unlock(&matrix->lock);

  return 0;
}

static int matrix_set_name(struct matrix* matrix, char __user* name)
{
  if (copy_from_user(matrix->name, name, sizeof(matrix->name)))
    return -EFAULT;
  return 0;
}

static int matrix_get_name(struct matrix* matrix, char __user* name)
{
  if (copy_to_user(name, matrix->name, sizeof(matrix->name)))
    return -EFAULT;
  return 0;
}

static long matrix_ioctl(
  struct file* file,
  unsigned int code,
  unsigned long arg)
{
  struct matrix* matrix = file->private_data;

  switch (code)
  {
    case IOCTL_MATRIX_SET_NAME:
      return matrix_set_name(matrix, (char __user*) arg);
    case IOCTL_MATRIX_GET_NAME:
      return matrix_get_name(matrix, (char __user*) arg);
    case IOCTL_MATRIX_SET_INFO:
      return matrix_set_info(matrix, (struct matrix_info __user*) arg);
    case IOCTL_MATRIX
```

### analysis: 1 - Challenge Overview (command 2)

The challenge is a device driver running on kernel 6.0.15. The driver source code is provided, and the kernel and module with debug symbols are provided too. so... in the driver you can create a matrix structure which is addressable by a filedescriptor, the matrix structure look like this: the rows and cols values are initialized to 64 by 64, and a chunk of (64 * 64 --> 4096 bytes) is allocated by default for each matrix. the task pointer is initialized to point on current user task structure. y

```c
struct matrix
{
  int rows;                 // number of rows in the matrix
  int cols;                 // number of columns in the matrix
  uint8_t* data;            // 1-d backing data (rows x cols size)
  char name[MAX_MATRIX_NAME]; // name of the matrix
  struct matrix* link;      // linked peer
  struct task_struct* task; // owner of the object
  spinlock_t lock;          // fine grained locking
};
```

### analysis: 2 - The vulnerability

There is an UAF vulnerability, when you linked many matrix together, if you release one of them in between, the previous linked matrix still has a pointer to it. So trying to write a byte to the previous linked matrix, will write in the just freed matrix.. that's the vulnerability we will exploit. So here is the plan: first we will allocate five matrix named fd1,fd2,fd3,fd4 and fd5, like this: fd1 = matrix_new(); fd2 = matrix_new(); fd3 = matrix_new(); fd4 = matrix_new(); fd5 = matrix_new(); lik

```python
close(fd2);
```

### analysis: 2 - The vulnerability (command 2)

There is an UAF vulnerability, when you linked many matrix together, if you release one of them in between, the previous linked matrix still has a pointer to it. So trying to write a byte to the previous linked matrix, will write in the just freed matrix.. that's the vulnerability we will exploit. So here is the plan: first we will allocate five matrix named fd1,fd2,fd3,fd4 and fd5, like this: fd1 = matrix_new(); fd2 = matrix_new(); fd3 = matrix_new(); fd4 = matrix_new(); fd5 = matrix_new(); lik

```python
for (i=0, task_struct=0; i<8; i++)
		task_struct |= (uint64_t)matrix_get_pos(fd5,i,5)<<(i<<3);
	printf("task_struct = 0x%llx\n", task_struct);

	// calculate address of fd3
	for (i=0, fd3_addr=0; i<8; i++)
		fd3_addr |= (uint64_t)matrix_get_pos(fd5,i,4)<<(i<<3);
	fd3_addr -= 0xc0;
	printf("fd3_addr = 0x%llx\n", fd3_addr);
```

### analysis: 2 - The vulnerability (command 3)

There is an UAF vulnerability, when you linked many matrix together, if you release one of them in between, the previous linked matrix still has a pointer to it. So trying to write a byte to the previous linked matrix, will write in the just freed matrix.. that's the vulnerability we will exploit. So here is the plan: first we will allocate five matrix named fd1,fd2,fd3,fd4 and fd5, like this: fd1 = matrix_new(); fd2 = matrix_new(); fd3 = matrix_new(); fd4 = matrix_new(); fd5 = matrix_new(); lik

```c
void kwrite64(uint64_t addr, uint64_t value)
{
int i;
	// set data ptr in fd2
	for (i=0; i>(i>(i<<3))&0xff );
}
```

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `Blue.Frost.Security.challenges/bfsmatrix/README.md`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/Blue.Frost.Security.challenges/bfsmatrix/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
