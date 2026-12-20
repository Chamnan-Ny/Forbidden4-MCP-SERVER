# Mascarade

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-68422F5771CC202B`
> Repository: apoirrier/CTFs-writeups
> Original path: DGHack2021/Crypto/Mascarade.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Crypto/Mascarade.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `diffie_hellman`
**Platform:** DGHack 2021
**Difficulty:** 

## Description

This belongs more in the Dev category than the Crypto one in my opinion. We get the server-side implementation of a cryptographic protocol. The cryptographic protocol is as follows: the server (Bob) prints Hello Alice! and waits for the reply Hello Bob!; It generates an ephemeral key-pair (bob_secret, bob_public) and sends bob_public; It waits for a public key alice_public. Once it is received, it creates 3 Diffie-Hellman shared values shared_ephemeral_secret = DH(bob_secret, alice_public); shared_static_secret = DH(bob_static_secret, alice_static_public); shared_static_ephemeral_secret = DH(bob_static_secret, alice_public); where the static values are hardcoded. From those shared secrets, Bob creates a key using the Blake2 KDF then sends the flag encrypted using this key using ChaCha20Poly1305.

## Concept

Reproduce the documented solution for Mascarade and recover the flag.

## Objective

Reproduce the documented solution for Mascarade and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed.

## Indicators

- Solution

## Tools

file, responder

## Phases

### exploitation: Solution

Client-side, we need to perform the exact same operations, but with a decryption at the end instead of an encryption. Also we compute DH keys with our known parts (meaning if Bob computes with Alice public and Bob private, we do it with Alice private and Bob public). The code is more or less copy-paste from the server, with a few changes. Flag: <REDACTED_FLAG>

```rust
use blake2::{Blake2b, Digest};
use chacha20poly1305::aead::{Aead, NewAead};
use chacha20poly1305::{ChaCha20Poly1305, Key, Nonce};
use rand_core::OsRng;
use x25519_dalek::{EphemeralSecret, PublicKey, StaticSecret};

use std::{fs, sync::Arc};
use tokio::net::TcpListener;
use tokio::net::TcpStream;
use tokio::{
    io::{AsyncReadExt, AsyncWriteExt},
    task,
};

use std::{
    error::Error,
    sync::atomic::{AtomicUsize, Ordering},
};

use std::str::from_utf8;

const HELLO_BOB: &str = "Hello Bob!\n";

#[tokio::main]
async fn main() -> Result> {
    let bob_static_secret: StaticSecret = StaticSecret::from([
        128, 0, 20, 121, 100, 3, 92, 119, 70, 203, 20, 8, 122, 109, 231, 12, 103, 203, 231, 222,
        127, 221, 171, 139, 176, 8, 114, 52, 61, 98, 3, 64,
    ]);
    let alice_static_public: PublicKey = PublicKey::from([
        20, 2, 29, 90, 241, 67, 52, 1, 217, 46, 238, 54, 248, 8, 227, 39, 81, 48, 215, 36, 220,
        241, 207, 33, 186, 112, 32, 254, 188, 140, 12, 10,
    ]);

    let mut stream = TcpStream::connect("mascarade.chall.malicecyber.com:4999").await?;

    // HELLO ALICE
    let buffer_size = 1024;
    let mut buffer = vec![0; buffer_size];
    stream.read(&mut buffer).await?;

    // HELLO BOB
    stream.write_all(&HELLO_BOB.as_bytes()).await?;

    // BOB pubkey
    let mut buffer = [0; 32]; // size of a public key
    let _ = stream.read_exact(&mut buffer).await?;
    let bob_public = PublicKey::from(buffer);

    // Alice key generation
    let (alice_secret, alice_public) = task::spawn_blocking(move || {
        let alice_secret = EphemeralSecret::new(OsRng);
        let alice_public = PublicKey::from(&alice_secret);
        (alice_secret, alice_public)
    })
    .await?;

    // Send Alice PUBKEY
    stream.write_all(alice_public.as_bytes()).await?;

    // Receive ciphertext
    let buffer_size = 1024;
    let mut buffer2 = vec![0; buffer_size];
    let size_read = stream.read(&mut buffer2).await?;
    let ctxt = &buffer2[..size_read];

    let shared_ephemeral_secret = alice_secret.diffie_hellman(&bob_public);
    let shared_static_secret = bob_static_secret.diffie_hellman(&alice_static_public);
    let shared_static_ephemeral_secret = bob_static_secret.diffie_hellman(&alice_public);

    // derive the key
    let shared_secret = Blake2b::new()
        .chain(shared_ephemeral_secret.as_bytes())
        .chain(shared_static_secret.as_bytes())
        .chain(shared_static_ephemeral_secret.as_bytes())
        .finalize();

    // construct the cipher and encrypt
    let cipher = ChaCha20Poly1305::new(Key::from_slice(&shared_secret[..32]));
    let nonce = Nonce::from_slice(&[0u8; 12]); // we only use one nonce, so pick something simple

    let pt = cipher
        .decrypt(nonce, ctxt)
        .expect("decryption failure!"); // NOTE: handle this error to avoid panics!

    println!("{:?}", std::str::from_utf8(&pt));

    Ok(())
}
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `DGHack2021/Crypto/Mascarade.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/DGHack2021/Crypto/Mascarade.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
