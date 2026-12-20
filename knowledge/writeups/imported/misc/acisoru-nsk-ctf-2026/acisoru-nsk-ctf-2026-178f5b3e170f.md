# matan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80FD99B9C12DE1FF`
> Repository: acisoru/NSK-CTF-2026
> Original path: misc/Matan/src/matan.c
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/misc/Matan/src/matan.c
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

include  include  include  include  include  include  include  define HASH_CHECK "8f15c1a412018af890f9c474ff0796a4ece82d8e96744f18fd9e27dec6442f7b"

## Concept

include  include  include  include  include  include  include  define HASH_CHECK "8f15c1a412018af890f9c474ff0796a4ece82d8e96744f18fd9e27dec6442f7b"

## Objective

Use the documented matan script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- matan
- miscellaneous

## Tools

file, openssl

## Phases

### analysis: Review the documented script

include  include  include  include  include  include  include  define HASH_CHECK "8f15c1a412018af890f9c474ff0796a4ece82d8e96744f18fd9e27dec6442f7b"

**Expected:** The script's inputs and assumptions match the target.

### exploitation: matan

Run the documented matan script with challenge-specific values.

```c
#include 
#include 
#include 
#include 
#include 
#include 
#include 

#define HASH_CHECK "8f15c1a412018af890f9c474ff0796a4ece82d8e96744f18fd9e27dec6442f7b"

void sha256_hex(const char *input, char output[65]) {
    unsigned char hash[32];
    SHA256((unsigned char*)input, strlen(input), hash);

    for(int i=0;i<32;i++)
        sprintf(output + (i*2), "%02x", hash[i]);

    output[64] = 0;
}

int base64_decode(char* input, unsigned char** output) {

    int len = strlen(input);

    for(int i=0;i<len;i++){
        if(input[i]=='-') input[i]='+';
        if(input[i]=='_') input[i]='/';
    }

    BIO *bio, *b64;

    *output = malloc(len);

    bio = BIO_new_mem_buf(input, len);
    b64 = BIO_new(BIO_f_base64());
    bio = BIO_push(b64, bio);

    BIO_set_flags(bio, BIO_FLAGS_BASE64_NO_NL);

    int decoded = BIO_read(bio, *output, len);

    BIO_free_all(bio);

    return decoded;
}

int aes_decrypt(
    unsigned char *ciphertext,
    int ciphertext_len,
    unsigned char *key,
    unsigned char *iv,
    unsigned char *plaintext)
{

    EVP_CIPHER_CTX *ctx = EVP_CIPHER_CTX_new();

    int len;
    int plaintext_len;

    EVP_DecryptInit_ex(ctx, EVP_aes_128_cbc(), NULL, key, iv);

    EVP_DecryptUpdate(ctx, plaintext, &len, ciphertext, ciphertext_len);
    plaintext_len = len;

    EVP_DecryptFinal_ex(ctx, plaintext + len, &len);
    plaintext_len += len;

    EVP_CIPHER_CTX_free(ctx);

    return plaintext_len;
}

int main() {
    
    static const unsigned char png_data[] = {
    #embed "zadanie.zip"
};

    char input[128];

    printf("Enter password (example: 3.14159): ");
    scanf("%127s", input);

    double f = atof(input);

    char normalized[64];
    sprintf(normalized, "%.17g", f);

    char hash_hex[65];
    sha256_hex(normalized, hash_hex);

    if(strcmp(hash_hex, HASH_CHECK)!=0){
        printf("Wrong password!\n");
        return 0;
    }

    printf("Correct password!\n");

    FILE *file = fopen("encrypted.bin","rb");
    if(!file){
        printf("encrypted.bin not found\n");
        return 1;
    }

    fseek(file,0,SEEK_END);
    long size = ftell(file);
    rewind(file);

    char *token = <REDACTED_SECRET>;
    fread(token,1,size,file);
    fclose(file);

    token[size] = 0;

    unsigned char *decoded;
    int decoded_len = base64_decode(token,&decoded);

    unsigned char sha_key[32];
    SHA256((unsigned char*)input, strlen(input), sha_key);

    unsigned char signing_key[16];
    unsigned char encryption_key[16];

    memcpy(signing_key,sha_key,16);
    memcpy(encryption_key,sha_key+16,16);

    unsigned char *iv = decoded + 9;
    unsigned char *ciphertext = decoded + 25;

    int ciphertext_len = decoded_len - 25 - 32;

    unsigned char *hmac = decoded + decoded_len - 32;

    unsigned char computed_hmac[32];
    unsigned int hmac_len;

    HMAC(
        EVP_sha256(),
        signing_key,
        16,
        decoded,
        decoded_len - 32,
        computed_hmac,
        &hmac_len
    );

    if(memcmp(hmac,computed_hmac,32)!=0){
        return 1;
    }

    unsigned char *plaintext = malloc(ciphertext_len + 32);

    int plaintext_len = aes_decrypt(
        ciphertext,
        ciphertext_len,
        encryption_key,
        iv,
        plaintext
    );

    plaintext[plaintext_len] = 0;

    printf("decrypted: %s\n", plaintext);

    free(token);
    free(decoded);
    free(plaintext);

    return 0;
}
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `misc/Matan/src/matan.c`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/misc/Matan/src/matan.c

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
