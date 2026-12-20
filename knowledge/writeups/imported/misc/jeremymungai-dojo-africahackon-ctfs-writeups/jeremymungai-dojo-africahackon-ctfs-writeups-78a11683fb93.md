# Why CTF Boxes Live Behind a VPN

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4F89FD31BED1CA62`
> Repository: jeremymungai/dojo.africahackon-ctfs-writeups-
> Original path: writing/why-ctf-boxes-live-behind-a-vpn.md
> Source: https://github.com/jeremymungai/dojo.africahackon-ctfs-writeups-/blob/8dc6dddce50c2e92eb069b17cb4fb0a9b390eeb9/writing/why-ctf-boxes-live-behind-a-vpn.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

My first CTF box gave me two things: a target IP and a .ovpn file. The instructions said connect the VPN first, then start hunting. I remember staring at that file thinking the same thing most beginners think: this box exists so people can attack it. Why does it need to hide behind a VPN? Why not just give me a public IP and let me at it? It took me one expired box and a few silent, hanging curl commands to appreciate the answer, and it turns out the answer is the same reason your office laptop can reach the internal file server from home.

## Concept

My first CTF box gave me two things: a target IP and a .ovpn file. The instructions said connect the VPN first, then start hunting. I remember staring at that file thinking the same thing most beginners think: this box exists so people can attack it. Why does it need to hide behind a VPN? Why not just give me a public IP and let me at it? It took me one expired box and a few silent, hanging curl commands to appreciate the answer, and it turns out the answer is the same reason your office laptop can reach the internal file server from home.

## Objective

Reproduce the documented solution for Why CTF Boxes Live Behind a VPN and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What the .ovpn file actually is
- What connecting actually does
- When it breaks, it breaks quietly

## Tools

nmap, curl, file, git

## Phases

### analysis: What the .ovpn file actually is

The .ovpn file looks like a text file, and it is one. Open it and you find the address of the lab's VPN server, some certificates that say "this connection belongs to Jeremy", and the settings OpenVPN needs: which encryption to use, which port to talk on, how to verify nobody is impersonating the server. It is basically a key and an address in one file. Without it, the lab's network simply does not exist as far as your machine is concerned. With it, your machine can join that network from anywhe

```bash
sudo openvpn --config dojo.ovpn
```

### analysis: What connecting actually does

The moment OpenVPN connects, your machine gains a new network interface. On Linux it is usually called tun0. A "tun" interface is a virtual network card: no cable, no Wi-Fi, it exists purely in software, and everything flowing through it is encrypted on its way out. That inet line is the interesting part. Your laptop just picked up a second IP address, and it is not from your home router's range. It is an address inside the lab's own private network. From that moment, traffic to the target flows

```bash
ip a show tun0
3: tun0:  mtu 1500
    inet {target_ip}/24 scope global tun0
```

**Expected:** show tun0.

**Fallback:** If there is no output, nothing I do next will work, and at least I know why.

### analysis: When it breaks, it breaks quietly

The practical lesson nobody warned me about: when the tunnel is down, or the box expired, commands to the target do not fail fast. curl just hangs there. nmap reports nothing useful. My first instinct was that my VM was broken, and I rebooted it twice for nothing. So now every curl I run against a lab target has a timeout: m 5 means give up after five seconds. A dead box fails fast instead of freezing my terminal and my concentration. When a target stops answering, the checklist is: is the VPN t

```bash
curl -m 5 http://{target_ip}:5000
```

**Fallback:** when the tunnel is down, or the box expired, commands to the target do not fail fast.

## Lessons Learned

- The .ovpn file is your key to a private network the rest of the internet cannot see. Keep it out of screenshots and git repos; it identifies you.
- Connecting gives you a second identity (tun0, an IP in the lab's range). Verify it exists before blaming your payloads.
- Vulnerable boxes live on private networks for the same reasons company servers do: they are not meant to be reachable by strangers.
- A hanging command usually means an unreachable target, not a broken machine. Use timeouts so failure is loud and fast.

## Source

- Repository: `jeremymungai/dojo.africahackon-ctfs-writeups-`
- Path: `writing/why-ctf-boxes-live-behind-a-vpn.md`
- Commit: `8dc6dddce50c2e92eb069b17cb4fb0a9b390eeb9`
- URL: https://github.com/jeremymungai/dojo.africahackon-ctfs-writeups-/blob/8dc6dddce50c2e92eb069b17cb4fb0a9b390eeb9/writing/why-ctf-boxes-live-behind-a-vpn.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
