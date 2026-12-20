# Plaid CTF 2014: curlcore

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-95BA50E6358BA349`
> Repository: ctfs/write-ups-2014
> Original path: plaid-ctf-2014/curlcore/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/curlcore/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Plaid CTF 2014
**Difficulty:** 

## Description

Unzip the provided tarball. This results in the following file/directory structure: curlcore.sh is a shell script that was used to create the tarball. It contains this piece of code: Apparently, https://curlcore.local.plaidctf.com/flag.html was requested while the dump was created. The flag we’re looking for is probably part of the response. Open tmp/capture in Wireshark. It shows that https://curlcore.local.plaidctf.com/flag.html was indeed requested, but since it was downloaded over HTTPS the plain text response isn’t available as part of the capture. We _do_ know that TLS_RSA_WITH_AES_256_CBC_SHA is used, i.e. the data is encrypted with AES-256 and the key is exchanged using basic RSA enc

## Concept

Unzip the provided tarball. This results in the following file/directory structure: curlcore.sh is a shell script that was used to create the tarball. It contains this piece of code: Apparently, https://curlcore.local.plaidctf.com/flag.html was requested while the dump was created. The flag we’re looking for is probably part of the response. Open tmp/capture in Wireshark. It shows that https://curlcore.local.plaidctf.com/flag.html was indeed requested, but since it was downloaded over HTTPS the plain text response isn’t available as part of the capture. We _do_ know that TLS_RSA_WITH_AES_256_CBC_SHA is used, i.e. the data is encrypted with AES-256 and the key is exchanged using basic RSA enc

## Objective

Reproduce the documented solution for Plaid CTF 2014: curlcore and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

curl, gdb, file, wireshark, openssl

## Phases

### analysis: Write-up

Unzip the provided tarball. This results in the following file/directory structure: curlcore.sh is a shell script that was used to create the tarball. It contains this piece of code: Apparently, https://curlcore.local.plaidctf.com/flag.html was requested while the dump was created. The flag we’re looking for is probably part of the response. Open tmp/capture in Wireshark. It shows that https://curlcore.local.plaidctf.com/flag.html was indeed requested, but since it was downloaded over HTTPS the

```bash
tree
.
├── curlcore.sh
├── lib
│   └── x86_64-linux-gnu
│       ├── ld-2.17.so
│       ├── libc-2.17.so
│       ├── libcom_err.so.2.1
│       ├── libcrypt-2.17.so
│       ├── libcrypto.so.1.0.0
│       ├── libdl-2.17.so
│       ├── libgcrypt.so.11.7.0
│       ├── libgpg-error.so.0.10.0
│       ├── libkeyutils.so.1.4
│       ├── libnsl-2.17.so
│       ├── libnss_compat-2.17.so
│       ├── libnss_files-2.17.so
│       ├── libnss_nis-2.17.so
│       ├── libpthread-2.17.so
│       ├── libresolv-2.17.so
│       ├── libssl.so.1.0.0
│       └── libz.so.1.2.8
├── tmp
│   ├── capture
│   ├── corefile
│   └── coremaps
└── usr
    ├── bin
    │   └── curl
    └── lib
        └── x86_64-linux-gnu
            ├── libasn1.so.8.0.0
            ├── libcurl.so.4.3.0
            ├── libgnutls.so.26.22.6
            ├── libgssapi.so.3.0.0
            ├── libgssapi_krb5.so.2.2
            ├── libhcrypto.so.4.1.0
            ├── libheimbase.so.1.0.0
            ├── libheimntlm.so.0.1.0
            ├── libhx509.so.5.0.0
            ├── libidn.so.11.6.11
            ├── libk5crypto.so.3.1
            ├── libkrb5.so.26.0.0
            ├── libkrb5.so.3.3
            ├── libkrb5support.so.0.1
            ├── liblber-2.4.so.2.8.3
            ├── libldap_r-2.4.so.2.8.3
            ├── libp11-kit.so.0.0.0
            ├── libroken.so.18.1.0
            ├── librtmp.so.0
            ├── libsasl2.so.2.0.25
            ├── libsqlite3.so.0.8.6
            ├── libtasn1.so.3.2.0
            └── libwind.so.0.0.0

7 directories, 45 files
```

**Expected:** RSA Session-ID:19AB5EDC02F097D5074890E44B483A49B083B043682993F046A55F265F11B5F4 Master-Key:191E5042E6B31371AA65258E13B2DC714D984DF8D68FAD678FF0A2FC49476D65C3A161F718572C3F5DB8566A0DE89E58

### analysis: Write-up (command 2)

Unzip the provided tarball. This results in the following file/directory structure: curlcore.sh is a shell script that was used to create the tarball. It contains this piece of code: Apparently, https://curlcore.local.plaidctf.com/flag.html was requested while the dump was created. The flag we’re looking for is probably part of the response. Open tmp/capture in Wireshark. It shows that https://curlcore.local.plaidctf.com/flag.html was indeed requested, but since it was downloaded over HTTPS the

```bash
sleep 1
OUTPUT="`/usr/bin/env -i /bin/dash -c 'ulimit -c unlimited; curl -k https://curlcore.local.plaidctf.com/flag.html & PID=$!; sleep 5; printf "generate-core-file\ninfo proc mappings\ndetach\n" | sudo gdb attach $PID; wait'`"
sleep 1
```

**Expected:** RSA Session-ID:19AB5EDC02F097D5074890E44B483A49B083B043682993F046A55F265F11B5F4 Master-Key:191E5042E6B31371AA65258E13B2DC714D984DF8D68FAD678FF0A2FC49476D65C3A161F718572C3F5DB8566A0DE89E58

### analysis: Write-up (command 3)

Unzip the provided tarball. This results in the following file/directory structure: curlcore.sh is a shell script that was used to create the tarball. It contains this piece of code: Apparently, https://curlcore.local.plaidctf.com/flag.html was requested while the dump was created. The flag we’re looking for is probably part of the response. Open tmp/capture in Wireshark. It shows that https://curlcore.local.plaidctf.com/flag.html was indeed requested, but since it was downloaded over HTTPS the

Documented artifact:
struct ssl_session_st
  {
  // […]
  int master_key_length;
  unsigned char master_key[SSL_MAX_MASTER_KEY_LENGTH];
  /* session_id - valid? */
  unsigned int session_id_length;
  unsigned char session_id[SSL_MAX_SSL_SESSION_ID_LENGTH];
  // […]
}

**Expected:** RSA Session-ID:19AB5EDC02F097D5074890E44B483A49B083B043682993F046A55F265F11B5F4 Master-Key:191E5042E6B31371AA65258E13B2DC714D984DF8D68FAD678FF0A2FC49476D65C3A161F718572C3F5DB8566A0DE89E58

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `plaid-ctf-2014/curlcore/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/plaid-ctf-2014/curlcore/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
