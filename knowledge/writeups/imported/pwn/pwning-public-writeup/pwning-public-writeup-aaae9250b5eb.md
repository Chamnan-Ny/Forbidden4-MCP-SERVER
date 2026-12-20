# Weff - Pwn 1000 problem

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-94A800B9788D0295`
> Repository: pwning/public-writeup
> Original path: codegate2015/pwn1000-weff/writeup.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2015/pwn1000-weff/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** Codegate 2015
**Difficulty:** 

## Description

Weff was a caching HTTP proxy server. It supports two protocols, http:// and file:// (limited only to files in /home/weff_webserver/webserver). Responses are cached in a binary tree. Cache entries are keyed by a hash of the request URI and contain the response, as well as the creation time of the cache entry. When a cache entry is looked up, if its age is greater than 30 seconds, the cache entry is deleted and a cache miss happens. The server is a fork/accept service, so addresses did not change across connections. It also supported up to 1024 HTTP requests per connection, which was useful for triggering the vulnerability multiple times. We were given a 32-bit Linux binary (with PIE, NX, and full RELRO) as well as a copy of the libc from the system.

## Concept

Weff was a caching HTTP proxy server. It supports two protocols, http:// and file:// (limited only to files in /home/weff_webserver/webserver). Responses are cached in a binary tree. Cache entries are keyed by a hash of the request URI and contain the response, as well as the creation time of the cache entry. When a cache entry is looked up, if its age is greater than 30 seconds, the cache entry is deleted and a cache miss happens. The server is a fork/accept service, so addresses did not change across connections. It also supported up to 1024 HTTP requests per connection, which was useful for triggering the vulnerability multiple times. We were given a 32-bit Linux binary (with PIE, NX, and full RELRO) as well as a copy of the libc from the system.

## Objective

Reproduce the documented solution for Weff - Pwn 1000 problem and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Vulnerabilities
- Vulnerabilities (command 2)
- Getting a shell

## Tools

strings, file

## Phases

### analysis: Vulnerabilities

There were a couple of bugs in this program. First, the cache entries are looked up only by the hash of the URI, which are easy to collide - the full URI is not checked. More interestingly, there is a use-after-free in the cache expiry code. The code for deleting a cache entry look like: The function takes the root of a binary tree and potentially returns a new root (when cache entry being deleted is at the root of the tree). The correct way to call this code looks something like: But the progra

```c
typedef struct cache_entry {
  unsigned int hash;
  char *response;
  time_t creation_time;
  size_t response_len;
  struct cache_entry *left;
  struct cache_entry *right;
} cache_entry;

...

cache_entry *cache_delete(cache_entry *root, unsigned int hash) {
  if (!root) return NULL;

  if (root->hash > hash) {
    root->left = cache_delete(root->left, hash);
    return root;
  }

  if (root->hash right = cache_delete(root->right, hash);
    return root;
  }

  cache_entry *new_root = root->right;
  if (root->right) {
    if (root->left) {
      cache_entry *left_most = get_left_most(root->right);
      root->hash = left_most->hash;
      free(root->response);
      root->response = left_most->response;
      root->response_len = left_most->response_len;
      root->time = left_most->response_len;
      root->right = cache_delete(root->right, left_most->hash);
      return root;
    }
  } else {
    new_root = root->left;
  }

  free(root->response);
  memset(root, 0, sizeof(*root));
  free(root);
  return new_root;
}
```

**Expected:** returns a new root (when cache entry being deleted is at the root of the tree).

### analysis: Vulnerabilities (command 2)

There were a couple of bugs in this program. First, the cache entries are looked up only by the hash of the URI, which are easy to collide - the full URI is not checked. More interestingly, there is a use-after-free in the cache expiry code. The code for deleting a cache entry look like: The function takes the root of a binary tree and potentially returns a new root (when cache entry being deleted is at the root of the tree). The correct way to call this code looks something like: But the progra

```c
cache_root = cache_delete(cache_root, hash);
```

**Expected:** returns a new root (when cache entry being deleted is at the root of the tree).

### exploitation: Getting a shell

Now that we have some interesting addresses, we need to figure out a way to use this bug to write something interesting to get code execution. Unfortunately, without doing pretty advanced heap feng shui, the ability to control cache_root (with no null bytes) gives us pretty limited capabilities. The two main primitives we use are: 1. We can forge the left/right pointers in cache_root and use this to write a new cache_entry into for example, cache_root->right->right. This is useful because we con

Documented artifact:
root
          /
     free_hook (0)
      /         \
 whatever     (system)

**Expected:** proxy_stuff_hm

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2015/pwn1000-weff/writeup.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2015/pwn1000-weff/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
