# rev ferrisproxy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D36581CE88CC988`
> Repository: pwning/public-writeup
> Original path: rwctf2023/rev_ferrisproxy/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/rev_ferrisproxy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Rwctf 2023
**Difficulty:** 

## Description

Writeup by @nneonneo. Ferris' proxy was a reversing challenge in Real World CTF 2023, with a score of 188 and a total of 22 solves. We are provided with a pair of large (40+ MB) binaries, client and server, along with a packet capture. Opening both binaries in IDA, we can see that they are clearly Rust binaries with debug symbols - that's why they're so big. Both binaries are using the tokio framework to perform asynchronous I/O, which also makes the program flow a lot harder to follow. I focused primarily on reversing the server. In the server, we can immediately see some interesting code in the lib::protocol namespace and the server namespace; these are likely the parts that are challenge-

## Concept

Writeup by @nneonneo. Ferris' proxy was a reversing challenge in Real World CTF 2023, with a score of 188 and a total of 22 solves. We are provided with a pair of large (40+ MB) binaries, client and server, along with a packet capture. Opening both binaries in IDA, we can see that they are clearly Rust binaries with debug symbols - that's why they're so big. Both binaries are using the tokio framework to perform asynchronous I/O, which also makes the program flow a lot harder to follow. I focused primarily on reversing the server. In the server, we can immediately see some interesting code in the lib::protocol namespace and the server namespace; these are likely the parts that are challenge-

## Objective

Reproduce the documented solution for rev ferrisproxy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- [RWCTF 2023] Ferris' proxy
- [RWCTF 2023] Ferris' proxy (command 2)
- Breaking the Mux encryption
- Breaking the Mux encryption (command 2)

## Tools

curl, python, gdb, strings, file, tshark, openssl, strace, pycryptodome

## Phases

### analysis: [RWCTF 2023] Ferris' proxy

Writeup by @nneonneo. Ferris' proxy was a reversing challenge in Real World CTF 2023, with a score of 188 and a total of 22 solves. We are provided with a pair of large (40+ MB) binaries, client and server, along with a packet capture. Opening both binaries in IDA, we can see that they are clearly Rust binaries with debug symbols - that's why they're so big. Both binaries are using the tokio framework to perform asynchronous I/O, which also makes the program flow a lot harder to follow. I focuse

Documented artifact:
pubkey: |
    -----BEGIN RSA PUBLIC KEY-----
    MIIBCgKCAQEAvdxgyDTzOh19vjTd2ws58q4tqwxw1XGpswP6zw14vTG9obtWKanp
    OJJv5H+DCg7KzlP90+ZnHceZAPNLO5gVpRmiLYP7MunbIdlzqClRB3GWMq20gG5G
    K0/QqCyzPyZYqW7GpSnp5FvSZRwdIfr8L/6wMFyfSDEnOEUJL45/0CrgT4XF3632
    gCCjTtC/oqlC92rBTNghfA12V8vKSwMTMtjwyS7W9CP61w1kSJlpQXCFga4YO5Qw
    NFMVlww9YuTJjJb8ZsoaNRfAa4e4nrSt11uy1rIQ9gESA4D6E2e5WZuz/SWykjfl
    JO32sui3ZCV2LM30/PTsJou7Zn1EONX3AQIDAQAB
    -----END RSA PUBLIC KEY-----
mkey: explorer 
privkey: |
    -----BEGIN PRIVATE KEY-----
    MIIEvgIBADANBgkqhkiG9w0BAQEFAASCBKgwggSkAgEAAoIBAQDbfWw2tfpbGVCl
    +zLy7pVH2vDgfiVj3d+ykCZd5+MOFCFgI8z5LKkG8iBv/D1/wAaQTBSUNDF9kIKX
    PvYYC5L2OuWyqD0ulIxn48kA7QENaKywkIm3LIQ1b/1VU+kksDRJJ5i5NgnzhYMB
    yOxvRP75X3tNeVKKr2y9e3XosPEJAmNFe/07VRMGQOkYZmadHjEuJBP4/Hoo6oCy
    slwAXQQlqOLloF8dVB2tdDCCarw8Sx+e+naJAItnaIM8uUZtFqF0V6KBddPgvpS+
    OlsWv/0g28Nvb69CRGXvOUdW1QAxHhfmyZbacccfljJOLVw68wWw36g8bGAEalKp
    gLGY/Ag3AgMBAAECggEADbfJC6JUA12R

### analysis: [RWCTF 2023] Ferris' proxy (command 2)

Writeup by @nneonneo. Ferris' proxy was a reversing challenge in Real World CTF 2023, with a score of 188 and a total of 22 solves. We are provided with a pair of large (40+ MB) binaries, client and server, along with a packet capture. Opening both binaries in IDA, we can see that they are clearly Rust binaries with debug symbols - that's why they're so big. Both binaries are using the tokio framework to perform asynchronous I/O, which also makes the program flow a lot harder to follow. I focuse

Documented artifact:
pubkey: |
    -----BEGIN RSA PUBLIC KEY-----
    MIIBCgKCAQEA231sNrX6WxlQpfsy8u6VR9rw4H4lY93fspAmXefjDhQhYCPM+Syp
    BvIgb/w9f8AGkEwUlDQxfZCClz72GAuS9jrlsqg9LpSMZ+PJAO0BDWissJCJtyyE
    NW/9VVPpJLA0SSeYuTYJ84WDAcjsb0T++V97TXlSiq9svXt16LDxCQJjRXv9O1UT
    BkDpGGZmnR4xLiQT+Px6KOqAsrJcAF0EJaji5aBfHVQdrXQwgmq8PEsfnvp2iQCL
    Z2iDPLlGbRahdFeigXXT4L6UvjpbFr/9INvDb2+vQkRl7zlHVtUAMR4X5smW2nHH
    H5YyTi1cOvMFsN+oPGxgBGpSqYCxmPwINwIDAQAB
    -----END RSA PUBLIC KEY-----
mkey: explorer
privkey: |
    -----BEGIN PRIVATE KEY-----
    MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQC93GDINPM6HX2+
    NN3bCznyri2rDHDVcamzA/rPDXi9Mb2hu1Ypqek4km/kf4MKDsrOU/3T5mcdx5kA
    80s7mBWlGaItg/sy6dsh2XOoKVEHcZYyrbSAbkYrT9CoLLM/JlipbsalKenkW9Jl
    HB0h+vwv/rAwXJ9IMSc4RQkvjn/QKuBPhcXfrfaAIKNO0L+iqUL3asFM2CF8DXZX
    y8pLAxMy2PDJLtb0I/rXDWRImWlBcIWBrhg7lDA0UxWXDD1i5MmMlvxmyho1F8Br
    h7ietK3XW7LWshD2ARIDgPoTZ7lZm7P9JbKSN+Uk7fay6LdkJXYszfT89Owmi7tm
    fUQ41fcBAgMBAAECggEAWyGJru+Dg/Sd4

### analysis: Breaking the Mux encryption

The outer layer of encryption appears to be Rc4. Per the YAML files, the key might be explorer (the mkey). We can confirm this by decompiling lib::protocol::rc4::Rc4::new, which calls openssl::symm::Crypter::new. By setting a breakpoint on this function in GDB, we can dump out the key argument. With DWARF debug data, GDB does an excellent job of locating and presenting the Rust function arguments: This function gets hit twice, once for each direction of the connection. To decrypt the pcap, we fi

```text
from Crypto.Cipher import ARC4
from collections import defaultdict
import struct

ciphers = defaultdict(lambda: ARC4.new(b"explorer"))
streams = defaultdict(lambda: bytearray())

for row in open("dump1.txt"):
    stream, dstport, data = row.split()
    print(stream, dstport, ciphers[stream, dstport].decrypt(bytes.fromhex(data)).hex(), sep="\t")
```

**Expected:** gef➤  break openssl::symm::Crypter::new 
Breakpoint 1 at 0x1e1b71: file src/symm.rs, line 498.
gef➤  run
[...]
[start ./client]
Thread 1 "server" hit Breakpoint 1, openssl::symm::Crypter::new (t=..., mode=openssl::symm::Mode::Encrypt, key=..., iv=...) at src/symm.rs:498
[#0] 0x555555735b71 → openssl::symm::Crypter::new(t=openssl::symm::Cipher (
  0x7ffff7f044e0
), mode=openssl::symm::Mode::Encrypt, key=&[u8] {
  data_ptr: 0x555555b680a0,
  length: 0x8
}, iv=core::option::Option::None)
[#1] 0x5555556029fe → lib::protocol::rc4::Rc4::new(from=tokio::net::tcp::stream::TcpStream {
  io: tokio::io::poll_evented::PollEvented {
    io: core::option::Option::Some(mio::net::tcp::stream::TcpStream {
        inner: mio::io_source::IoSource {
          state

### analysis: Breaking the Mux encryption (command 2)

The outer layer of encryption appears to be Rc4. Per the YAML files, the key might be explorer (the mkey). We can confirm this by decompiling lib::protocol::rc4::Rc4::new, which calls openssl::symm::Crypter::new. By setting a breakpoint on this function in GDB, we can dump out the key argument. With DWARF debug data, GDB does an excellent job of locating and presenting the Rust function arguments: This function gets hit twice, once for each direction of the connection. To decrypt the pcap, we fi

Documented artifact:
0	8888	000000080000000000000000
0	8888	000000080000000000000001
0	50671	000000080000000000000000000000080000000000000001
0	50671	0000004800000001000000010100bb6c4b7677bee4b0a9310696a0629d00370d0cf4d48702b3d8d4e49bc89b0ed450dba1349f21c32a98000f753e39af2299e82404fddd482290c3d8f74c7c000000480000000100000001a1cd7638ba839cccc0e605fe3f8f1be666e84fabe507d451097ef3d19399de8f0d5b60709c20806b4e0fb8f0c41ba021a086d81e1666aad411bb6858f0cfb22800000048000000010000000108e85dae9cdf93706acc01296eb505cd372f8b7bc7f98619f70a1cbcb129aa3ecc3f1f3716070aa0e364fff54bf842a2d61c48188c623177fc037d343bf25b040000004800000001000000019c7e26c52ea5f69638a19a7455a7639583ad2ed2c93883123bcc442e4a0caa6126c67ad9b8a9c43515cc226741517fc12b55a9a7995ec16c210fe8cdc8b9df6c0000000a0000000100000001430e
0	50671	0000004800000001000000000100b23257fec2b63f599eb532763ac87781fddc3cc3b20da741cae5f1da705e9074a9ffb0e39198cf12271b354332a21ec5ed895abd26727b5e0cadd5b6141e0000004800000001000000000b778bb9bee681073afe9feac5f

**Expected:** gef➤  break openssl::symm::Crypter::new 
Breakpoint 1 at 0x1e1b71: file src/symm.rs, line 498.
gef➤  run
[...]
[start ./client]
Thread 1 "server" hit Breakpoint 1, openssl::symm::Crypter::new (t=..., mode=openssl::symm::Mode::Encrypt, key=..., iv=...) at src/symm.rs:498
[#0] 0x555555735b71 → openssl::symm::Crypter::new(t=openssl::symm::Cipher (
  0x7ffff7f044e0
), mode=openssl::symm::Mode::Encrypt, key=&[u8] {
  data_ptr: 0x555555b680a0,
  length: 0x8
}, iv=core::option::Option::None)
[#1] 0x5555556029fe → lib::protocol::rc4::Rc4::new(from=tokio::net::tcp::stream::TcpStream {
  io: tokio::io::poll_evented::PollEvented {
    io: core::option::Option::Some(mio::net::tcp::stream::TcpStream {
        inner: mio::io_source::IoSource {
          state

### analysis: Breaking the Mux encryption (command 3)

The outer layer of encryption appears to be Rc4. Per the YAML files, the key might be explorer (the mkey). We can confirm this by decompiling lib::protocol::rc4::Rc4::new, which calls openssl::symm::Crypter::new. By setting a breakpoint on this function in GDB, we can dump out the key argument. With DWARF debug data, GDB does an excellent job of locating and presenting the Rust function arguments: This function gets hit twice, once for each direction of the connection. To decrypt the pcap, we fi

```text
from Crypto.Cipher import ARC4
from collections import defaultdict
import struct

ciphers = defaultdict(lambda: ARC4.new(b"explorer"))
streams = defaultdict(lambda: bytearray())

for row in open("dump1.txt"):
    stream, dstport, data = row.split()
    streams[stream, dstport] += ciphers[stream, dstport].decrypt(bytes.fromhex(data))
    while len(streams[stream, dstport]) >= 4:
        plen, = struct.unpack(">I", streams[stream, dstport][:4])
        if len(streams[stream, dstport]) = 8
        cmd, mid = struct.unpack(">II", pkt[:8])
        print(stream, dstport, cmd, mid, pkt[8:].hex(), sep="\t")
```

**Expected:** gef➤  break openssl::symm::Crypter::new 
Breakpoint 1 at 0x1e1b71: file src/symm.rs, line 498.
gef➤  run
[...]
[start ./client]
Thread 1 "server" hit Breakpoint 1, openssl::symm::Crypter::new (t=..., mode=openssl::symm::Mode::Encrypt, key=..., iv=...) at src/symm.rs:498
[#0] 0x555555735b71 → openssl::symm::Crypter::new(t=openssl::symm::Cipher (
  0x7ffff7f044e0
), mode=openssl::symm::Mode::Encrypt, key=&[u8] {
  data_ptr: 0x555555b680a0,
  length: 0x8
}, iv=core::option::Option::None)
[#1] 0x5555556029fe → lib::protocol::rc4::Rc4::new(from=tokio::net::tcp::stream::TcpStream {
  io: tokio::io::poll_evented::PollEvented {
    io: core::option::Option::Some(mio::net::tcp::stream::TcpStream {
        inner: mio::io_source::IoSource {
          state

### analysis: Breaking the channel encryption

We know that the individual channels start with some kind of cryptographic key exchange. Decompiling lib::protocol::crypto::Crypto::key_exchange::_{{closure}}, we see calls to: rsa::padding::PaddingScheme::new_pkcs1v15_encrypt ::encrypt rsa::padding::PaddingScheme::new_pkcs1v15_encrypt rsa::key::RsaPrivateKey::decrypt core::iter::adapters::zip::zip, core::iter::traits::iterator::Iterator::map, core::iter::traits::iterator::Iterator::collect openssl::sha::sha256 tokio::io::util::async_write_ext::

Documented artifact:
0	50671	1	0	0100b23257fec2b63f599eb532763ac87781fddc3cc3b20da741cae5f1da705e9074a9ffb0e39198cf12271b354332a21ec5ed895abd26727b5e0cadd5b6141e
0	50671	1	0	0b778bb9bee681073afe9feac5f83b41879f3f34d3c718887a868d23299ce4aac7757ca7176cf414eb62240a8f5822e60349dc944e178b83a7b662ef9348e204
0	50671	1	0	5e46fcd4eca90600e4860f0504f633c92af969e6dd8b58c489a9a6068c8c6379c940b23ff19f55deec69c887e9e1c06bc8b09f39fa9708d8d1554597373af8ad
0	50671	1	0	4db4b9036aa89989a658142ca779d8dae49ee3eac14e71899268c970b4a331006cdfb31167568d11b3c595a0649cb4f8782a9b8b395eaa8c66287fe94b5d22f2
0	50671	1	0	aca5
0	8888	1	0	01001db2ee547837c2b0394f9316a3c672109c854769d9627ce715aa82ae76af4fc7d468903ffa4f7c9d4afcf139528ceb24cb5f64a192287282ee7fd076992f
0	8888	1	0	e73f0a730b98e032e90afaf73b8ddab1e821432c3e1c2c51396914f53fb304f26cbc8f85ec68462ff85dfb0979648d43003291ccb9418e7b4016f5d3325d4083
0	8888	1	0	d44c5aff410f28c841fb51c2e982244d7f7370fb6b73d6e5caba56c1b4b8f96bea190aa8d66e7e37d76fe2e5fef7f78b0de90e12e

### analysis: Breaking the channel encryption (command 2)

We know that the individual channels start with some kind of cryptographic key exchange. Decompiling lib::protocol::crypto::Crypto::key_exchange::_{{closure}}, we see calls to: rsa::padding::PaddingScheme::new_pkcs1v15_encrypt ::encrypt rsa::padding::PaddingScheme::new_pkcs1v15_encrypt rsa::key::RsaPrivateKey::decrypt core::iter::adapters::zip::zip, core::iter::traits::iterator::Iterator::map, core::iter::traits::iterator::Iterator::collect openssl::sha::sha256 tokio::io::util::async_write_ext::

```python
from Crypto.PublicKey import RSA
from Crypto.Cipher import AES, PKCS1_v1_5
from Crypto.Util.Padding import unpad
import os
import hashlib
from collections import defaultdict
from io import BytesIO
import struct

sentinel = os.urandom(256)

rsa0 = RSA.importKey("""<REDACTED_PRIVATE_KEY>""")

rsa1 = RSA.importKey("""<REDACTED_PRIVATE_KEY>""")

pkcs0 = PKCS1_v1_5.new(rsa0)
pkcs1 = PKCS1_v1_5.new(rsa1)

def parse(mid, dstport, data, key):
    while len(data) >= 20:
        plen, iv = struct.unpack(">I16s", data[:20])
        assert plen % 16 == 0
        if len(data) = 290 and len(self.s2c) >= 290:
            kex0 = self.s2c[2:258]
            kex1 = self.c2s[2:258]
            key0 = pkcs0.decrypt(kex0, sentinel)
            assert key0 != sentinel
            key1 = pkcs1.decrypt(kex1, sentinel)
            assert key1 != sentinel
            self.key = bytes([a^b for a,b in zip(key0, key1)])
            assert hashlib.sha256(self.key).digest() == self.s2c[258:290]
            assert hashlib.sha256(self.key).digest() == self.c2s[258:290]
            self.s2c = self.s2c[29
```

### analysis: Breaking the channel encryption (command 3)

We know that the individual channels start with some kind of cryptographic key exchange. Decompiling lib::protocol::crypto::Crypto::key_exchange::_{{closure}}, we see calls to: rsa::padding::PaddingScheme::new_pkcs1v15_encrypt ::encrypt rsa::padding::PaddingScheme::new_pkcs1v15_encrypt rsa::key::RsaPrivateKey::decrypt core::iter::adapters::zip::zip, core::iter::traits::iterator::Iterator::map, core::iter::traits::iterator::Iterator::collect openssl::sha::sha256 tokio::io::util::async_write_ext::

Documented artifact:
0	8888	050100
0	50671	0500
1	8888	050100
1	50671	0500
0	8888	050100030f3139322e3136382e3231392e3233331f40
1	8888	050100030f3139322e3136382e3231392e3233331f40
0	50671	05000001c0a8db01c5f5
0	8888	474554202f20485454502f312e310d0a486f73743a203139322e3136382e3231392e3233333a383030300d0a436f6e6e656374696f6e3a206b6565702d616c6976650d0a507261676d613a206e6f2d63616368650d0a43616368652d436f6e74726f6c3a206e6f2d63616368650d0a557067726164652d496e7365637572652d52657175657374733a20310d0a557365722d4167656e743a204d6f7a696c6c612f352e30202857696e646f7773204e542031302e303b2057696e36343b2078363429204170706c655765624b69742f3533372e333620284b48544d4c2c206c696b65204765636b6f29204368726f6d652f3130382e302e302e30205361666172692f3533372e33360d0a4163636570743a20746578742f68746d6c2c6170706c69636174696f6e2f7868746d6c2b786d6c2c6170706c69636174696f6e2f786d6c3b713d302e392c696d6167652f617669662c696d6167652f776562702c696d6167652f61706e672c2a2f2a3b713d302e382c6170706c69636174696f6e2f7369676e65642d657

## Source

- Repository: `pwning/public-writeup`
- Path: `rwctf2023/rev_ferrisproxy/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/rev_ferrisproxy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
