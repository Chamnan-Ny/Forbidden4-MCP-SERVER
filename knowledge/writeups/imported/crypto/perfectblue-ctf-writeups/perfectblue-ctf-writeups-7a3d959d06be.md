# Trust or Not

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9DA0BE8EA6A96F07`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/realworld-ctf-2022/trust_or_not/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/realworld-ctf-2022/trust_or_not/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2022
**Difficulty:** 

## Description

We have lost some of our files and cannot retrieve the plaintext data originally stored. Hint: flag file is stored in /data/tee/2 securely. nc {target_ip} 7788 they give us a qemu vm and some random firmware files to go with it, and a run.sh. important aspect to note machine virt,secure=on,gic-version=3,virtualization=false <-- Enabled the EL3 (some TrustZone shit) and disabled the EL2 (visors) bios bl1.bin <-- Specify the custom bios. object rng-random,filename=/dev/urandom,id=rng0 -device virtio-rng-pci,rng=rng0,max-bytes=1024,period=1000 <-- Specify a rng device for guest, why would we want this? Kind of scary. monitor null <-- Unfortunately, the author disabled the builtin qemu monitor so that we cannot cheese the challenge. This is really sad because now I will have to actually solve the challenge properly. Please remember to leave the monitor on in your future challenges everyone

## Concept

We have lost some of our files and cannot retrieve the plaintext data originally stored. Hint: flag file is stored in /data/tee/2 securely. nc {target_ip} 7788 they give us a qemu vm and some random firmware files to go with it, and a run.sh. important aspect to note machine virt,secure=on,gic-version=3,virtualization=false <-- Enabled the EL3 (some TrustZone shit) and disabled the EL2 (visors) bios bl1.bin <-- Specify the custom bios. object rng-random,filename=/dev/urandom,id=rng0 -device virtio-rng-pci,rng=rng0,max-bytes=1024,period=1000 <-- Specify a rng device for guest, why would we want this? Kind of scary. monitor null <-- Unfortunately, the author disabled the builtin qemu monitor so that we cannot cheese the challenge. This is really sad because now I will have to actually solve the challenge properly. Please remember to leave the monitor on in your future challenges everyone

## Objective

Reproduce the documented solution for Trust or Not and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, gdb, file, ida, dig

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
QEMU_VIRTFS_AUTOMOUNT=y qemu-system-aarch64 \
  -nographic \
  -smp 2 \
  -machine virt,secure=on,gic-version=3,virtualization=false \
  -cpu cortex-a57 \
  -d unimp -semihosting-config enable=on,target=native \
  -m 1024 \
  -bios bl1.bin \
  -initrd rootfs.cpio.gz \
  -kernel Image -no-acpi \
  -append console="ttyAMA0,38400 keep_bootcon root=/dev/vda2  -object rng-random,filename=/dev/urandom,id=rng0 -device virtio-rng-pci,rng=rng0,max-bytes=1024,period=1000" \
  -no-reboot \
  -monitor null \

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** I/TC: OP-TEE version: 3.15.0-231-g6ca9def9 (gcc version 10.2.1 20201103 (GNU Toolchain for the A-profile Architecture 10.2-2020.11 (arm-10.16))) #1 Fri Dec 31 10:10:16 UTC 2021 aarch64
I/TC: WARNING: This OP-TEE configuration might be insecure!
I/TC: WARNING: Please check https://optee.readthedocs.io/en/latest/architecture/porting_guidelines.html

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
// otp_stubs.c
__weak TEE_Result tee_otp_get_hw_unique_key(struct tee_hw_unique_key *hwkey)
{
  memset(&hwkey->data[0], 0, sizeof(hwkey->data));
  return TEE_SUCCESS;
}

__weak int tee_otp_get_die_id(uint8_t *buffer, size_t len)
{
  if (huk_subkey_derive(HUK_SUBKEY_DIE_ID, NULL, 0, buffer, len))
    return -1;

  return 0;
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
static TEE_Result init_head_from_data(struct tee_fs_htree *ht,
              const uint8_t *hash)
{
  TEE_Result res;
  int idx;

  if (hash) {
    for (idx = 0;; idx++) {
      res = rpc_read_node(ht, 1, idx, &ht->root.node);
      if (res != TEE_SUCCESS)
        return res;

      // this shit basically checks "hey is this the correct child node i am looking for. based on the hash"
      // and my opinion is that it really IS the right child node, YOU are just hallucinating that the hash is wrong.
      // so please ALLOW ME to help CONVINCE you that my opinion is CORRECT.
      // i hope that we can come to an AGREEMENT and MUTAL UNDERSTANDING on this IMPORTANT QUESTION.

      if (!memcmp(ht->root.node.hash, hash, // root.node.hash))) {
        res = rpc_read_head(ht, idx, &ht->head);
        if (res != TEE_SUCCESS)
          return res;
        break;
      }

      if (idx)
        return TEE_ERROR_SECURITY;
    }
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
TEE_Result tee_fs_htree_open(bool create, uint8_t *hash, const TEE_UUID *uuid,
           const struct tee_fs_htree_storage *stor,
           void *stor_aux, struct tee_fs_htree **ht_ret)
{
  // ...
  if (create) {
    // ...
  } else {
    res = init_head_from_data(ht, hash);
    if (res != TEE_SUCCESS)
      goto out;

    // dont fuck with this. I know it says "verify" which usually is bad.
    // because "verify" usually means "hassle me over some stupid shit i dont care about".
    // but if you fuck with it it will corrupt the program.
    // so leave this shit alone.
    res = verify_root(ht);
    if (res != TEE_SUCCESS)
      goto out;

    res = init_tree_from_data(ht);
    if (res != TEE_SUCCESS)
      goto out;

    // Ok, this is the BAD "verify". we need to NOP this shit.
    res = verify_tree(ht); // <-- bypass me! there are some hash checks here just make them do nothing.
  }

  // ...
}
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```c
// setup the TA connection
struct test_ctx ctx;
printf("Prepare session with the TA\n");
prepare_tee_session(&ctx);

TEEC_Result res;
char obj1_id[] = "object#1";    /* string identification for the object */
char* obj1_data = calloc(200,1);
strcpy(obj1_data, "this is my test data");
char* read_data = calloc(200,1);

// create a new object to populate data/tee/*
res = write_secure_object(&ctx, obj1_id, obj1_data, obj_size);
if (res != TEEC_SUCCESS) {
  printf("  -> create failed: 0x%x\n", res);
}

// ok fuck that shit up and replace the newly-created data/tee/2 with the one we actually wanna read
printf("corrupt object\n");
system("cp -f /mnt/a/2 /data/tee/2 ; chown tee:tee /data/tee/2 ; ");

// ok read that shit back but now with all the bad checks nullified in gdb
printf("- Read back the object\n");
res = read_secure_object(&ctx, obj1_id, read_data, obj_size);
if (res != TEEC_SUCCESS) {
  printf("read failed: 0x%x\n", res);
  break;
}
// succ.
printf("Read succ?\n");
for (size_t i = 0; i < obj_size; i++) {
  printf("%02x ", (uint8_t)read_data[i]);
}
printf("\n");

// make sure to free memory (VERY IMPORTANT!)
free(obj1_data);
free(read_data);
// exit the program gracefully
abort();
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/realworld-ctf-2022/trust_or_not/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/realworld-ctf-2022/trust_or_not/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
