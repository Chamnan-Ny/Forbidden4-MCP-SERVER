# Breizh Boot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E022C6F5555CD69A`
> Repository: BreizhCTF/breizhctf-2025
> Original path: hardware/breizh-boot-3/src/files/README.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/hardware/breizh-boot-3/src/files/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Le script suivant est executé par Barebox et permet de réaliser le secure-boot. La commande breizhsecboot a été développée, et voici son code source :

## Concept

Le script suivant est executé par Barebox et permet de réaliser le secure-boot. La commande breizhsecboot a été développée, et voici son code source :

## Objective

Reproduce the documented solution for Breizh Boot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Breizh-Boot #3
- Breizh-Boot #3 (command 2)
- Interractions (local)
- Interractions (local) (command 2)

## Tools

netcat, python, file, openssl

## Phases

### analysis: Breizh-Boot #3

Le script suivant est executé par Barebox et permet de réaliser le secure-boot. La commande breizhsecboot a été développée, et voici son code source :

```bash
#!/bin/sh

# Define color escape codes
BLUE="\e[34m"
RED="\e[31m"
RESET="\e[0m"

# Define file paths
FITIMAGE="/mnt/virtioblk0/fitImage"
SIGNATURE="/mnt/virtioblk0/signature.bin"
PUBKEY="/mnt/virtioblk0/pubkey.breizhcertificate"

# Check each file individually
if [ ! -f "$FITIMAGE" ]; then
    echo -e "${RED}[BREIZH-BOOT] File not found: $FITIMAGE! Powering off...${RESET}"
    poweroff
fi

if [ ! -f "$SIGNATURE" ]; then
    echo -e "${RED}[BREIZH-BOOT] File not found: $SIGNATURE! Powering off...${RESET}"
    poweroff
fi

if [ ! -f "$PUBKEY" ]; then
    echo -e "${RED}[BREIZH-BOOT] File not found: $PUBKEY! Powering off...${RESET}"
    poweroff
fi

# Check using custom command if the fitImage is signed
breizhsecboot /mnt/virtioblk0/fitImage /mnt/virtioblk0/signature.bin /mnt/virtioblk0/pubkey.breizhcertificate
RES=$?
echo "Result is: $RES"
if [ $RES -ne 0 ]; then
    echo -e "${RED}Update script integrity check failed! Powering off...${RESET}"
    poweroff
fi

echo "Wp! Now we boot :)"
bootm /mnt/virtioblk0/fitImage
```

### analysis: Breizh-Boot #3 (command 2)

Le script suivant est executé par Barebox et permet de réaliser le secure-boot. La commande breizhsecboot a été développée, et voici son code source :

```c
// BreizhCTF 2025 / BreizhBoot 3 / Drahoxx

/* breizhsecboot.c - Secure Boot Verification */
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define MAX_BUFF_SIZE 256
#define HEADER "BZH.CERT\0"

// Hardcoded SHA256 of public key (equivalent to fuse mecanism in iMX6)
static uint8_t FUSE_0[SHA256_DIGEST_SIZE] = {
    0xc2, 0x26, 0x8f, 0x1f, 0xfb, 0x1c, 0x0c, 0x17, 
    0x2c, 0xf7, 0x7a, 0xfc, 0x9d, 0xaf, 0xb9, 0xff, 
    0xa7, 0x0f, 0x34, 0x5a, 0xaf, 0xde, 0x2d, 0x7a, 
    0x45, 0x26, 0x1d, 0xab, 0xb4, 0x0a, 0xdf, 0xc3
};
static uint8_t FUSE_1[SHA256_DIGEST_SIZE] = {
    0x13, 0x84, 0xd0, 0xe3, 0xb3, 0x1e, 0x3c, 0xcc, 
    0x9b, 0x08, 0x8d, 0xd4, 0x2c, 0xa2, 0xe0, 0xf8, 
    0x91, 0x91, 0x7f, 0x51, 0xe0, 0x8d, 0x6e, 0xee, 
    0x23, 0xef, 0xbc, 0x90, 0xe0, 0xbb, 0x8e, 0xb5
};
static uint8_t FUSE_2[SHA256_DIGEST_SIZE] = {
    0xdf, 0x98, 0x46, 0x61, 0x6c, 0x05, 0x83, 0x29, 
    0x49, 0xe4, 0x24, 0x7e, 0x03, 0xf5, 0x55, 0xe7, 
    0xcd, 0x7f, 0xeb, 0x45, 0xb3, 0xfa, 0xfb, 0x09, 
    0xe5, 0xf3, 0xce, 0x8f, 0xab, 0x83, 0xc5, 0x83
};

/**
 * parse_pubkey() - Parse an RSA public key from a binary file.
 * @file_path: Path to the binary file containing the RSA public key.
 * @p_rsa_key: Pointer to the RSA public key structure to be filled.
 *
 * Reads the public key components (modulus, exponent, n0inv, rr) from 
 * the file and stores them in dynamically allocated memory. Also verifies 
 * the presence of a valid header and key identifier.
 *
 * Returns 0 on success or -1 on error.
 */

static int parse_pubkey(const char *file_path, struct rsa_public_key *p_rsa_key) {
    char buff[MAX_BUFF_SIZE] = {0};
    int fd = open(file_path, O_RDONLY);
    int i;
    uint32_t len_key_id;
    uint64_t rsa_pub_exponent;
    uint32_t rsa_n0inv;
    uint32_t *rsa_rr;
    uint32_t *rsa_pub_modulus;
    
    printf("[VERBOSE] &parse_pubkey=%p\n", &parse_pubkey);

    rsa_rr = (uint32_t *)malloc(32 * sizeof(uint32_t));
    rsa_pub_modulus = (uint32_t *)malloc(32 * sizeof(uint32_t));

     if (fd len = 32;                    /* Number of 32-bit words; 1024 bits / 32 = 32 words */
    p_rsa_key->modulus = rsa_pub_modulus;   /* RSA modulus */
    p_rsa_key->exponent = rsa_pub_exponent; /* RSA public exponent */
    p_rsa_key->n0inv = rsa_n0inv;
    p_rsa_key->rr = rsa_rr;

    printf("using key: %s\n",buff);

    return 0;  // Success
}

/**
 * read_file_to_buffer() - Read an entire file into a malloc'ed buffer.
 * @path: File path.
 * @buf:  Pointer to store the allocated buffer.
 * @size: Pointer to store the file size.
 *
 * Returns 0 on success or -1 on error.
 */
static int read_file_to_buffer(const char *path, uint8_t **buf, size_t *size)
{
    int fd;
    int ret;
    struct stat st;

    fd = open(path, O_RDONLY);
    if (fd < 0) {
        printf("Error: cannot open file: %s\n", path);
        return -1;
    }

    ret = fstat(fd, &st);
    if (ret < 0) {
        printf("Error: cannot stat file: %s\n", path);
        close(fd);
        return -1;
    }

    *size = st.st_size;
    *buf = malloc(*size);
    if (!*buf) {
        printf("Error: malloc failed for file: %s\n", path);
        close(fd);
        return -1;
    }

    ret = read(fd, *buf, *size);
    if (ret != *size) {
        printf("Error: read failed for file: %s\n", path);
        free(*buf);
        close(fd);
        return -1;
    }

    close(fd);
    return 0;
}

/**
 * verify_pubkey_hash() - check if pubkey's hash is hardcoded in hardware fuses (simulated)
 * @brief Check if the computed public key hash matches any stored fuses.
 *
 * @param computed_hash_pubkey Pointer to the computed hash.
 * @return int 1 if a match is found, 0 otherwise.
 */
static int verify_pubkey_hash(const uint8_t *computed_hash_pubkey) {
    if (memcmp(computed_hash_pubkey, FUSE_0, SHA256_DIGEST_SIZE) == 0) {
        return 1;
    }
    if (memcmp(computed_hash_pubkey, FUSE_1, SHA256_DIGEST_SIZE) == 0) {
        return 1;
    }
    if (memcmp(computed_hash_pubkey, FUSE_2, SHA256_DIGEST_SIZE) == 0) {
        return 1;
    }
    return 0;
}

/* Equi
```

### analysis: Interractions (local)

Dans ce challenge, il peut être pratique de lancer le challenge directement, pour ce faire, la commande qemu suivante pourra vous être utile. Le challenge a été testé sur la version suivante de Qemu (repos apt ubuntu 24.04.1 LTS) :

```bash
qemu-system-riscv64 -M virt -serial stdio -kernel files/barebox-dt-2nd.img -drive file=disk.img,format=raw,id=hd0 -device virtio-blk-device,drive=hd0 -drive file=fake-flag.img,format=raw,media=disk,id=hd1 -device virtio-blk-device,drive=hd1 -m 300M
```

### analysis: Interractions (local) (command 2)

Dans ce challenge, il peut être pratique de lancer le challenge directement, pour ce faire, la commande qemu suivante pourra vous être utile. Le challenge a été testé sur la version suivante de Qemu (repos apt ubuntu 24.04.1 LTS) :

```bash
qemu-system-riscv64 --version
QEMU emulator version 8.2.2 (Debian 1:8.2.2+ds-0ubuntu1.4)
Copyright (c) 2003-2023 Fabrice Bellard and the QEMU Project developers
```

### analysis: Formatage du disque

Le disque à envoyer doit être formaté avec un filesystem FAT. Ce disque est monté sur le point de montage /mnt/virtioblk0/ dans barebox.

```bash
dd if=/dev/zero of=disk.img bs=1M count=10
mkfs.vfat disk.img
mkdir -p mntpt
sudo mount -o loop disk.img mntpt/
```

### analysis: Génération de clé et certificats

La signature implémentée utilise RSA 1024, les commandes suivantes permettent de générer une clé privée via openssl, de signer une image et aussi de retranscrire la clé publique dans un format compris par breizhsecboot.

```bash
# Gen keys
openssl genpkey -algorithm RSA -out private.pem -pkeyopt rsa_keygen_bits:1024
# Sign image
openssl dgst -sha256 -sign private.pem -out signature.bin fitImage
# Convert to BreizhCertificate
python3 convert-pem-to-breizhcertificate.py private.pem pubkey.breizhcertificate
```

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `hardware/breizh-boot-3/src/files/README.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/hardware/breizh-boot-3/src/files/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
