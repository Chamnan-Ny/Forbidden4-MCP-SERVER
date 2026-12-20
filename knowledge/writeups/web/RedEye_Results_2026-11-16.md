# HTB RedEye — Live Lab Results (2026-11-16)

**Target:** `10.129.28.187`
**Domain:** `airways.htb`
**Internal:** `DC01 192.168.100.1`, `GN01 192.168.100.2`, `WKSTN01 192.168.100.3`

## Flags

| Flag | Host | Path | Value |
|---|---|---|---|
| User | WKSTN01 | `C:\Users\Administrator\Desktop\user.txt` | `669f0f54bd8f6fcb67c611861e53e7e5` |
| Root | DC01 | `C:\Users\Administrator\Desktop\root.txt` | `17949873aa5b8edef0cd62c5f8b4349a` |

## Attack path used

1. **GeoNetwork 4.4.11 pre-auth RCE**
   - `POST /geonetwork/srv/api/formatters` (missing `@PreAuthorize`, CVE-2026-63219)
   - Malicious `view.xsl` with Saxon Java extension `java.lang.Runtime.exec` (CVE-2026-58400)
   - Triggered on public record `b8c9d0e1-cdef-0123-4567-888888888888`
   - Shell as `geonetwork@GN01`

2. **PostGIS VRT file read**
   - DB creds from `/opt/geonetwork/apps/geonetwork/WEB-INF/config-db/jdbc.properties`
   - `gn_app : Gn_Sp4tial2026!ha`
   - Dropped `rread2.vrt` in `/srv/gis/spool/incoming` pointing `SourceFilename` at `/etc/airport-gis/notify.env`
   - Read the file via `gis.rread2` and `ST_Value()`:
     `gabby.t : behKRZudaZ0!` (RC channel `ops-aim`)

3. **Pivot**
   - SSH reverse tunnels from GN01 to Kali on port **8005** (port 22 was filtered)
   - Python SOCKS5 server on GN01:1080, reverse-forwarded to Kali:1080
   - `/etc/hosts` entries: `dc01`, `wkstn01`, `gn01` → `192.168.100.x`

4. **Isabel.O credential**
   - Temp password `ChangeTempP4ss123!` was valid but `STATUS_PASSWORD_MUST_CHANGE`
   - Reset to `N3wP@ssw0rd!2026` with `impacket-changepasswd`
   - Isabel is local admin on WKSTN01 → read `user.txt` over SMB

5. **TameMyCerts policy abuse (DC01)**
   - RDP as Isabel to DC01 (Remote Desktop Users membership)
   - Staged malicious `C:\PolicyFiles\User.xml` (Users had AD/WD rights)
   - Forced policy reload by setting `LastWriteTime` to +1 day
   - Requested `User` template with native `certreq` (RequestId 15)
   - Issued cert contained `Administrator@airways.htb` UPN + SID `S-1-5-21-829808936-2739584302-670142182-500`

6. **PKINIT + root**
   - DC01 clock was ~7h ahead; used `faketime '+7 hours'` for certipy
   - `certipy-ad auth` → Administrator TGT + NT hash `c15cb8f78e8d2be4b3abefb3808844c2`
   - SMB with hash → `C:\Users\Administrator\Desktop\root.txt`

## Notes / differences from the provided write-up

- The write-up's ESC13/ADFS relay chain was not required for this instance:
  Isabel's temp password was directly valid (expired), and she already had RDP access to DC01.
- The write-up's flags are instance-specific; this live run produced different values.
- Isabel's password was changed on the live machine to `N3wP@ssw0rd!2026`, and
  `C:\PolicyFiles\User.xml` was created on DC01.
