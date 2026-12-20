# PlayCAP

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80BEEEEFBBC967E7`
> Repository: ByteBandits/writeups
> Original path: teaser-dragon-ctf-2019/misc/PlayCAP/jaiverma/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/teaser-dragon-ctf-2019/misc/PlayCAP/jaiverma/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Teaser Dragon CTF 2019
**Difficulty:** 

## Description

Public teaser dragon ctf 2019 write-up for PlayCAP.

## Concept

Reproduce the documented solution for PlayCAP and recover the flag.

## Objective

Reproduce the documented solution for PlayCAP and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/4 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, wireshark, tshark

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
tshark -r ../PlayCAP.pcapng -V | less
Frame 1: 36 bytes on wire (288 bits), 36 bytes captured (288 bits) on interface 0
    Interface id: 0 (\\.\pipe\wireshark_extcap_\\.\USBPcap1_20190918154451)
        Interface name: \\.\pipe\wireshark_extcap_\\.\USBPcap1_20190918154451
    Encapsulation type: USB packets with USBPcap header (152)
    Arrival Time: Sep 18, 2019 19:16:10.716963000 IST
    [Time shift for this packet: 0.000000000 seconds]
    Epoch Time: 1568814370.716963000 seconds
    [Time delta from previous captured frame: 0.000000000 seconds]
    [Time delta from previous displayed frame: 0.000000000 seconds]
    [Time since reference or first frame: 0.000000000 seconds]
    Frame Number: 1
    Frame Length: 36 bytes (288 bits)
    Capture Length: 36 bytes (288 bits)
    [Frame is marked: False]
    [Frame is ignored: False]
    [Protocols in frame: usb]
USB URB
    [Source: host]
    [Destination: 1.8.0]
    USBPcap pseudoheader length: 28
    IRP ID: 0xffffda046b5cc010
    IRP USBD_STATUS: USBD_STATUS_SUCCESS (0x00000000)
    URB Function: URB_FUNCTION_GET_DESCRIPTOR_FROM_DEVICE (0x000b)
    IRP information: 0x00, Direction: FDO -> PDO
        0000 000. = Reserved: 0x00
        .... ...0 = Direction: FDO -> PDO (0x0)
    URB bus id: 1
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
tshark -r ../PlayCAP.pcapng -e usb.idProduct -e usb.idVendor -Tfields  | less
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```javascript
...
      checkChange(pad.buttons, 'left', 14);  // Direction buttons.
      checkChange(pad.buttons, 'right', 15);
      checkChange(pad.buttons, 'up', 12);
      checkChange(pad.buttons, 'down', 13);
      checkChange(pad.buttons, 'reset', 3);  // X
      checkChange(pad.buttons, 'select', 1);  // A
...
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
...
> +               /* Parse digital buttons */
> +               ctlr->but_y             = 0x01 &amp; data[3];
> +               ctlr->but_x             = 0x02 &amp; data[3];
> +               ctlr->but_b             = 0x04 &amp; data[3];
> +               ctlr->but_a             = 0x08 &amp; data[3];
> +               ctlr->but_sr_right_jc   = 0x10 &amp; data[3];
> +               ctlr->but_sl_right_jc   = 0x20 &amp; data[3];
> +               ctlr->but_r             = 0x40 &amp; data[3];
> +               ctlr->but_zr            = 0x80 &amp; data[3];
> +               ctlr->but_l             = 0x40 &amp; data[5];
> +               ctlr->but_zl            = 0x80 &amp; data[5];
> +               ctlr->but_minus         = 0x01 &amp; data[4];
> +               ctlr->but_plus          = 0x02 &amp; data[4];
> +               ctlr->but_rstick        = 0x04 &amp; data[4];
> +               ctlr->but_lstick        = 0x08 &amp; data[4];
> +               ctlr->but_home          = 0x10 &amp; data[4];
> +               ctlr->but_capture       = 0x20 &amp; data[4];
> +               ctlr->but_down          = 0x01 &amp; data[5];
> +               ctlr->but_up            = 0x02 &amp; data[5];
> +               ctlr->but_right         = 0x04 &amp; data[5];
> +               ctlr->but_left          = 0x08 &amp; data[5];
> +               ctlr->but_sr_left_jc    = 0x10 &amp; data[5];
> +               ctlr->but_sl_left_jc    = 0x20 &amp; data[5];
...
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
tshark -r PlayCAP.pcapng -Y "usb.transfer_type==0x01 && frame.len==91 && usb.endpoint_address.direction==IN" -e usb.capdata -Tfields > usbcap.txt
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
python3 solve.py
handleButtons("reset", true)
handleButtons("reset", true)
handleButtons("reset", true)
handleButtons("reset", true)
handleButtons("right", true)
handleButtons("right", true)
handleButtons("right", true)
handleButtons("select", true)
handleButtons("down", true)
handleButtons("down", true)
...
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `teaser-dragon-ctf-2019/misc/PlayCAP/jaiverma/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/teaser-dragon-ctf-2019/misc/PlayCAP/jaiverma/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
