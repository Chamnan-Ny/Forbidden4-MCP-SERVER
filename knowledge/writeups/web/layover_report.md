# HTB — Layover (10.129.68.75)

**OS:** Linux (Ubuntu 24.04, LXD estate) · **Difficulty:** Hard / Season 12
**Entry point:** 10.129.68.75 (RDP → `airside-ws01` jumpbox)

## Flags

| Flag | Value |
|------|-------|
| user (`aporter@portal:~/user.txt`) | `55e3db2c6e945b82071bf62db9496b14` |
| root (`portal:/root/root.txt`) | `9b047c419223205ccda22d966b95d32d` |

## Credentials recovered

| Where | User | Secret |
|-------|------|--------|
| RDP jumpbox (given by box) | `contractor` | `Contractor2026!` |
| Portal web (sniffed from open Wi-Fi) | `jenny` | `Fl1ghtDeck2026!` |
| Craft DB | `craftuser` | `CraftDB_pw_2026` |
| Craft security key | — | `IGckihiFK64_lrSgJJ6QLkiPz-ow13Lr` |
| SSH / user on portal | `aporter` | `Skyp0rt_Relay!26` |

## Attack path

1. **Recon** — only `22/tcp` (OpenSSH 9.6p1 Ubuntu 24.04) and `3389/tcp` (xrdp). RDP cert CN: `jumpbox.lxd`.
2. **Initial access** — RDP as `contractor:Contractor2026!` onto `airside-ws01` (XFCE).
3. **Wi-Fi sniffing** — `wlan2` joined the open `HTB International WiFi` (10.13.37.182/24); `wlan3` in monitor mode on channel 6 with `tshark` captured:
   `POST http://portal.international.htb/miles/login.php` → `username=jenny&password=Fl1ghtDeck2026!`
4. **CraftCMS RCE** — authenticated to Craft 5.9.8 as `jenny`, used the `element-search` `AttributeTypecastBehavior` / `Psy\Readline\Hoa\ConsoleProcessus` gadget (CVE-2026-28695) for blind RCE as `www-data`.
5. **Loot** — read `/var/www/portal/.env` (security key + DB creds) and dumped the `craft` DB (`mysqldump --result-file`). Decrypted `htbairways_settings.mailRelayPassword` with `yii\base\Security::decryptByKey()` → `Skyp0rt_Relay!26` for `aporter`.
6. **User** — `ssh aporter@10.13.37.10` → `~/user.txt`.
7. **Root** — CUPS 2.4.16 running as root on `127.0.0.1:631`. CVE-2026-34990: coerced `cupsd` to connect to a rogue IPP server (`CUPS-Create-Local-Printer`), captured its `Authorization: Local` token, used it to add a persistent printer with `device-uri=file:///etc/sudoers.d/aporter-pwn`, printed a gzip’d `aporter ALL=(ALL) NOPASSWD: ALL` job → `sudo -n cat /root/root.txt`.

## Notes
- Shell on jumpbox persisted via `/usr/local/bin/rev2.sh` + `/etc/systemd/system/rev.service` (callback to attack box).
- `10.13.37.10` (portal) is only reachable from the jumpbox; the jumpbox can reach the attack box at `10.10.14.76`.
