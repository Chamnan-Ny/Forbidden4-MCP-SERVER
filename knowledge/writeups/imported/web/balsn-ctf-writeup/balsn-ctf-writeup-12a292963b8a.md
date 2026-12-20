# Trend Micro CTF 2019 Quals

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E4B26EC3DE5C23F1`
> Repository: balsn/ctf_writeup
> Original path: 20190906-trendmicroctfqual/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190906-trendmicroctfqual/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `deserialization`
**Platform:** 20190906 Trendmicroctfqual
**Difficulty:** 

## Description

1. Replace RGC with UPX nd unpack it 2. Reverse the binary. It will write the following content to /etc/resolve.conf 4. It's encrypted/encoded in Caesar cipher. <REDACTED_FLAG>

## Concept

1. Replace RGC with UPX nd unpack it 2. Reverse the binary. It will write the following content to /etc/resolve.conf 4. It's encrypted/encoded in Caesar cipher. <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Trend Micro CTF 2019 Quals and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 200 - Reverse
- 100 - ADB protocol in PCAP
- 100 - ADB protocol in PCAP (command 2)
- 300

## Tools

python, file, wireshark, git

## Phases

### analysis: 200 - Reverse

1. Replace RGC with UPX nd unpack it 2. Reverse the binary. It will write the following content to /etc/resolve.conf 4. It's encrypted/encoded in Caesar cipher. <REDACTED_FLAG>

**Expected:** nameserver {target_ip}
search somethingsomethingdarkside.org

### analysis: 100 - ADB protocol in PCAP

Wireshark has a feature decode as. Choose ADB so we can further analyze the command. On packet No.1297, we found this suspicous commands: Apparently this ransomware locker.apk is the key to this challenge. We then extract this APK starting from No. 717. Note that some of the packets are transmitted via SIGCOMP compression. Wireshark seems to fail to decode individual packet. Thus, we have to manully remove those annoying text commands DATA and WRTE in the data segment. Anyway, we first follow th

```python
#!/usr/bin/env python3

h = open('hex', 'r').read().strip()

write = b'WRTE'.hex()
a = h.split(write)[1:]
for idx, i in enumerate(a):
    b = bytes.fromhex(i)
    data = b[5*4 + (8 if idx == 0 else 0):]
    if idx == 16:
        data = data.replace(b'DATA\xe9\x90\x00\x00', b'')
    print(data.hex(), end='')
```

**Expected:** shell:pm 'install' '/data/local/tmp/Locker.apk'
shell:rm -f '/data/local/tmp/Locker.apk'
shell:am start -n com.locker.updater/.MainActivity

### analysis: 100 - ADB protocol in PCAP (command 2)

Wireshark has a feature decode as. Choose ADB so we can further analyze the command. On packet No.1297, we found this suspicous commands: Apparently this ransomware locker.apk is the key to this challenge. We then extract this APK starting from No. 717. Note that some of the packets are transmitted via SIGCOMP compression. Wireshark seems to fail to decode individual packet. Thus, we have to manully remove those annoying text commands DATA and WRTE in the data segment. Anyway, we first follow th

```java
public String getPassword() {
    if (this == null)
      Ff19366e4.access$0(); 
    Exist.started();
    byte[] arrayOfByte = new byte[24];
    arrayOfByte[0] = 24;
    arrayOfByte[1] = 2;
    arrayOfByte[2] = 0;
    arrayOfByte[3] = 31;
    arrayOfByte[4] = 3;
    arrayOfByte[5] = 41;
    arrayOfByte[6] = 11;
    arrayOfByte[7] = 32;
    arrayOfByte[8] = 44;
    arrayOfByte[9] = 47;
    arrayOfByte[10] = 9;
    arrayOfByte[11] = 39;
    arrayOfByte[12] = 47;
    arrayOfByte[13] = 36;
    arrayOfByte[14] = 14;
    arrayOfByte[15] = 50;
    arrayOfByte[16] = 3;
    arrayOfByte[17] = 32;
    arrayOfByte[18] = 37;
    arrayOfByte[19] = 42;
    arrayOfByte[20] = 45;
    arrayOfByte[21] = 47;
    arrayOfByte[22] = 100;
    arrayOfByte[23] = 47;
    arrayOfByte;
    for (byte b = 0; b < arrayOfByte.length; b++) {
      new byte[6][0] = 76;
      new byte[6][1] = 79;
      new byte[6][2] = 67;
      new byte[6][3] = 75;
      new byte[6][4] = 69;
      new byte[6][5] = 82;
      arrayOfByte[b] = (byte)(arrayOfByte[b] ^ new byte[6][b % 6]);
    } 
    return new String(arrayOfByte, StandardCharsets.UTF_8);
  }
```

**Expected:** shell:pm 'install' '/data/local/tmp/Locker.apk'
shell:rm -f '/data/local/tmp/Locker.apk'
shell:am start -n com.locker.updater/.MainActivity

### analysis: 300

In this challenge, we have a blueprint.war file. Unzip this war file, we will get the class files and we can decompile it. Person.java: package com.trendmicro; import org.xml.sax.SAXException; import javax.xml.parsers.ParserConfigurationException; import java.io.IOException; import org.w3c.dom.Node; import org.w3c.dom.NodeList; import org.w3c.dom.Document; import javax.xml.parsers.DocumentBuilder; import java.io.InputStream; import javax.xml.parsers.DocumentBuilderFactory; import java.io.ByteArr

Documented artifact:
So our target is to unserialize the Person object, then trigger the XXE to read the key.

After that, we can use the key to do SpEL injection and run the `getFlag()`.

Payload:

**Expected:** CustomOIS.java:
...
Office.java:
...
Server.java:

### analysis: 300 (command 2)

In this challenge, we have a blueprint.war file. Unzip this war file, we will get the class files and we can decompile it. Person.java: package com.trendmicro; import org.xml.sax.SAXException; import javax.xml.parsers.ParserConfigurationException; import java.io.IOException; import org.w3c.dom.Node; import org.w3c.dom.NodeList; import org.w3c.dom.Document; import javax.xml.parsers.DocumentBuilder; import java.io.InputStream; import javax.xml.parsers.DocumentBuilderFactory; import java.io.ByteArr

**Expected:** CustomOIS.java:
...
Office.java:
...
Server.java:

### analysis: 300 (command 3)

In this challenge, we have a blueprint.war file. Unzip this war file, we will get the class files and we can decompile it. Person.java: package com.trendmicro; import org.xml.sax.SAXException; import javax.xml.parsers.ParserConfigurationException; import java.io.IOException; import org.w3c.dom.Node; import org.w3c.dom.NodeList; import org.w3c.dom.Document; import javax.xml.parsers.DocumentBuilder; import java.io.InputStream; import javax.xml.parsers.DocumentBuilderFactory; import java.io.ByteArr

Documented artifact:
=> `Sorry Fo0lMe0nce5hameOnUFoo1MeUCantGetF0oledAgain. I cannot let you have the Flag!.`

And run the `getFlag()`: http://flagmarshal.xyz/Office?key=Fo0lMe0nce5hameOnUFoo1MeUCantGetF0oledAgain&nametag='%2bT(com.trendmicro.jail.Flag).getFlag()%2b'

`<REDACTED_FLAG>`

### 400

We were asked to pwn a modified ChakraCore Javascript engine. By looking at the diff file:

**Expected:** CustomOIS.java:
...
Office.java:
...
Server.java:

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20190906-trendmicroctfqual/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20190906-trendmicroctfqual/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
