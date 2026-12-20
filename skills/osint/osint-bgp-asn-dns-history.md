---
id: osint-bgp-asn-dns-history
name: BGP, ASN, and passive DNS history pivots
description: "Reconstruct routing and DNS ownership timelines with RIPEstat, RIPE RIS/RouteViews, BGPStream, passive DNS, RDAP, and certificate transparency to attribute infrastructure and detect hijacks."
category: osint
triggers: ["bgp", "asn", "ripe stat", "ripestat", "bgpstream", "routeviews", "route hijack", "prefix announcement", "passive dns", "as path", "rpki", "routing history"]
tools: ["python3"]
optional_tools: ["python3", "curl", "jq", "whois", "dig", "bgpreader"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, bgp-and-asn-osint]
references: [skill:osint-category-overview, skill:bgp-and-asn-osint]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://stat.ripe.net/docs/data_api"
source_license: "Reference-documentation"
---
# BGP, ASN, and passive DNS history pivots

Use for infrastructure attribution, domain/IP timeline questions, or detecting route hijacks/leaks around an event time.

## Workflow

1. **Resolve current and historical ownership.** Use RDAP/WHOIS for IP/domain registration, RIPEstat for prefix-to-ASN mapping, ASN neighbors, and routing status, and CAIDA/RouteViews/RIPE RIS archives for historical BGP state. Record the observation time: ASN origin can change.
2. **Reconstruct routing events.** Query RIPEstat `bgp-state`, `routing-status`, `prefix-overview`, `as-overview`, and `announced-prefixes`; use `bgpstream`/`bgpreader` or RIS Live for updates around the incident window. Compare origin ASN and AS paths across collectors; look for MOAS, more-specific subprefix announcements, sudden origin changes, prepending, and withdrawals.
3. **Check validation and ownership.** Check RPKI validity, IRR route objects, and resource registration. Route hijacks often involve an unauthorized origin or a more-specific prefix; route leaks propagate a learned route from a customer/peer. Corroborate with BGP monitoring reports.
4. **Pivot through DNS history.** Use passive DNS, certificate transparency, historical WHOIS/RDAP, and CT certificates to map domains to hosting ASNs, CDNs, and changing IPs. Combine with favicon/JA3/JARM/fingerprints where available; do not treat shared CDN IPs as ownership proof.
5. **Evidence.** Save collector names, timestamps, prefixes, AS paths, origin ASNs, RPKI state, and query URLs. Present a timeline separating confirmed routing data from inferences.

## Research basis

- Primary reference: https://stat.ripe.net/docs/data_api and https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris
- Secondary reference: https://bgpstream.caida.org/ and https://bgpstream.caida.org/docs/tools/bgpreader
- Original workflow synthesis; no third-party code or extended text copied.

## Safe readiness probe

```python
import shutil

print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl", "jq", "dig", "whois"]})
print("ripestat_endpoints:", [
    "https://stat.ripe.net/data/prefix-overview/data.json?resource=<ip>",
    "https://stat.ripe.net/data/bgp-state/data.json?resource=<prefix>&timestamp=<iso8601>",
    "https://stat.ripe.net/data/routing-status/data.json?resource=<prefix>",
    "https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS<number>",
])
print("evidence: timestamp, collector, prefix, origin ASN, AS path, RPKI state")
```
