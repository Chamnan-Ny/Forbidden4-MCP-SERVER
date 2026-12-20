# Cloud Shell

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DE6CCD3F75DC4602`
> Repository: HeroCTF/HeroCTF_v6
> Original path: Misc/Cloud_Shell/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Misc/Cloud_Shell/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 6
**Difficulty:** 

## Description

Cloud cloud cloud... always cloud, but with an access to a shell ? Such a great idea ! :D Credentials: restricted:restricted Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Worty

## Concept

Cloud cloud cloud... always cloud, but with an access to a shell ? Such a great idea ! :D Credentials: restricted:restricted Deploy on deploy.heroctf.fr Format : <REDACTED_FLAG> Author : Worty

## Objective

Reproduce the documented solution for Cloud Shell and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up
- Write Up (command 2)
- Write Up (command 3)

## Tools

wget, socat, file

## Phases

### analysis: Write Up

This challenge is about jail and communication with the host. When we arrive on the SSH instance, we see that a few folders are accessible, we are in a chroot jail. We have the following binaries : As the challenge is using busybox, we can bypass the binary restriction using the following exploit : Something weird is that all cloud_* binaries as the same size, in fact, they are the same binary. The original binary is just using argv[0] to resolve the function that must be executed. If we recover

```bash
ls /bin
cat    cloud_cat    cloud_create    cloud_list    cloud_mv    ls    sh
```

**Expected:** we see that a few folders are accessible, we are in a chroot jail.

### analysis: Write Up (command 2)

This challenge is about jail and communication with the host. When we arrive on the SSH instance, we see that a few folders are accessible, we are in a chroot jail. We have the following binaries : As the challenge is using busybox, we can bypass the binary restriction using the following exploit : Something weird is that all cloud_* binaries as the same size, in fact, they are the same binary. The original binary is just using argv[0] to resolve the function that must be executed. If we recover

```bash
sh -c 'exec -a "whoami" /bin/ls'
restricted
```

**Expected:** we see that a few folders are accessible, we are in a chroot jail.

### analysis: Write Up (command 3)

This challenge is about jail and communication with the host. When we arrive on the SSH instance, we see that a few folders are accessible, we are in a chroot jail. We have the following binaries : As the challenge is using busybox, we can bypass the binary restriction using the following exploit : Something weird is that all cloud_* binaries as the same size, in fact, they are the same binary. The original binary is just using argv[0] to resolve the function that must be executed. If we recover

```rust
use std::env;
use std::io::{self, Read, Write};
use std::os::unix::net::UnixStream;
use std::path::Path;

const SOCKET_PATH: &str = "/dev/cloud_socket";

fn send_tlv_message(stream: &mut UnixStream, tlv_type: u8, value: &[u8]) -> io::Result {
    let length = value.len() as u8;
    let mut message = Vec::new();
    message.push(tlv_type);
    message.push(length);
    message.extend_from_slice(value);

    stream.write_all(&message)?;
    Ok(())
}

fn receive_response(stream: &mut UnixStream) -> io::Result {
    let mut size_buffer = [0u8; 8];
    stream.read_exact(&mut size_buffer)?;
    let message_size = u64::from_be_bytes(size_buffer);

    let mut buffer = vec![0; message_size as usize];
    stream.read_exact(&mut buffer)?;

    Ok(String::from_utf8_lossy(&buffer).to_string())
}

fn cloud_list() -> io::Result {
    let mut stream = UnixStream::connect(SOCKET_PATH)?;
    send_tlv_message(&mut stream, 1, &[])?;
    let response = receive_response(&mut stream)?;
    println!("{}", response);
    Ok(())
}

fn cloud_cat(file_name: &str) -> io::Result {
    let mut stream = UnixStream::connect(SOCKET_PATH)?;
    send_tlv_message(&mut stream, 2, file_name.as_bytes())?;
    let response = receive_response(&mut stream)?;
    println!("{}", response);
    Ok(())
}

fn cloud_mv(old_name: &str, new_name: &str) -> io::Result {
    let mut stream = UnixStream::connect(SOCKET_PATH)?;
    let mut value = Vec::new();
    value.extend_from_slice(old_name.as_bytes());
    value.push(0); // Délimiteur NULL
    value.extend_from_slice(new_name.as_bytes());
    send_tlv_message(&mut stream, 3, &value)?;
    let response = receive_response(&mut stream)?;
    println!("{}", response);
    Ok(())
}

fn cloud_create(file_name: &str, content: &str) -> io::Result {
    let mut stream = UnixStream::connect(SOCKET_PATH)?;
    let mut value = Vec::new();
    value.extend_from_slice(file_name.as_bytes());
    value.push(0); // Délimiteur NULL
    value.extend_from_slice(content.as_bytes());
    send_tlv_message(&mut stream, 4, &value)?;
    let response = receive_response(&mut stream)?;
    println!("{}", response);
    Ok(())
}

fn main() -> io::Result {
    // Récupérer le nom du programme (ARGV[0])
    let program_name = env::args().next().unwrap();
    let program_name = Path::new(&program_name)
        .file_name()
        .unwrap()
        .to_string_lossy();

    let args: Vec = env::args().skip(1).collect();

    match program_name.as_ref() {
        "cloud_list" => {
            // Lister le répertoire, aucun argument supplémentaire nécessaire
            cloud_list()
        }
        "cloud_cat" => {
            if args.len() != 1 {
                eprintln!("Usage: cloud_cat ");
                return Ok(());
            }
            cloud_cat(&args[0])
        }
        "cloud_mv" => {
            if args.len() != 2 {
                eprintln!("Usage: cloud_mv  ");
                return Ok(());
            }
            cloud_mv(&args[0], &args[1])
        }
        "cloud_create" => {
            if args.len() != 2 {
                eprintln!("Usage: cloud_create  ");
                return Ok(());
            }
            cloud_create(&args[0], &args[1])
        }
        _ => {
            eprintln!("Méthode inconnue : {}", program_name);
            Ok(())
        }
    }
}
```

**Expected:** we see that a few folders are accessible, we are in a chroot jail.

## Source

- Repository: `HeroCTF/HeroCTF_v6`
- Path: `Misc/Cloud_Shell/README.md`
- Commit: `2908eb81a8677da569a6a6b0007de8afcda3de20`
- URL: https://github.com/HeroCTF/HeroCTF_v6/blob/2908eb81a8677da569a6a6b0007de8afcda3de20/Misc/Cloud_Shell/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
