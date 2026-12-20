---
id: forensics-voip-sip-rtp-pcap
name: VoIP SIP/RTP/RTCP and STUN/TURN pcap forensics
description: "Decode SIP signaling, SDP negotiation, RTP/RTCP media, DTLS-SRTP, STUN/TURN, and SRTP keys from VoIP captures; reconstruct calls, extract audio, and recover hidden payloads."
category: forensics
triggers: ["voip", "sip", "sdp", "rtp", "rtcp", "srtp", "stun", "turn", "dtls-srtp", "pbx"]
tools: ["python3"]
optional_tools: ["python3", "tshark", "wireshark", "sipdump", "sipp", "sox", "ffmpeg", "scapy"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 90
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, forensics-advanced-pcap-custom-protocol]
references: [skill:forensics-category-overview, skill:forensics-advanced-pcap-custom-protocol]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.rfc-editor.org/rfc/rfc3261"
source_license: "Reference-documentation"
---
# VoIP SIP/RTP/RTCP and STUN/TURN pcap forensics

Use for authorized VoIP/SIP/RTP captures or telephony CTF artifacts.

## Workflow

1. **Separate signaling and media.** SIP runs on UDP/TCP 5060/5061 and carries `INVITE`, `200 OK`, `ACK`, `BYE`, `CANCEL`, `REGISTER`, `OPTIONS`, `NOTIFY`/`SUBSCRIBE`; SDP in the body lists media IP/port, codec payload types, RTP profile, `a=crypto` or DTLS fingerprint. Map each call via Call-ID, tags, CSeq, and contact/from/to URIs.
2. **Reassemble media.** Extract RTP streams by SSRC and payload type, handle RFC 2833/4733 DTMF events, jitter, out-of-order packets, and RTCP SR/RR/SDES reports. Decode payloads (PCMU/8000, PCMA, G.722, Opus, GSM) with tshark export or Python; convert to audio and inspect spectrograms or DTMF/voice markers.
3. **Analyze security and NAT traversal.** Check STUN binding requests/responses and TURN `Allocate`/`ChannelBind`/`CreatePermission` (credentials, realm, XOR-mapped addresses), ICE candidates, DTLS-SRTP handshakes and fingerprints, and whether SRTP keys appear in SDP or logs. For plain RTP, inspect for injected/modified codec payloads.
4. **Recover signaling secrets.** Look for SIP digest challenges (`401`/`407`, nonce, response, realm) and crack weak passwords offline; inspect provisioning files, `REGISTER` auth, and exposed extensions. Correlate caller/callee, call duration, and suspicious transfers/conferences.
5. **Evidence.** Record frame numbers, Call-ID, SIP URIs, media 5-tuples/SSRC, codec, DTMF digits, extracted audio hash, and any SDP/STUN credentials. Do not place calls or transmit SIP messages outside the lab.

## Research basis

- Primary reference: https://www.rfc-editor.org/rfc/rfc3261 (SIP) and https://www.rfc-editor.org/rfc/rfc3550 (RTP/RTCP)
- Secondary reference: https://www.rfc-editor.org/rfc/rfc5766 (TURN) and https://www.rfc-editor.org/rfc/rfc3711 (SRTP)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"invite", b"sip/2.0", b"rtp", b"stun", b"turn", b"a=crypto", b"rtpmap", b"dtmf"]
hits = [t.decode() for t in terms if t in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "voip_signals:", hits)
print("next: tshark -r capture -Y 'sip || rtp || rtcp || stun || dtls' -V")
```
