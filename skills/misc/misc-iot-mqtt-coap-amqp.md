---
id: misc-iot-mqtt-coap-amqp
name: MQTT, CoAP, and AMQP IoT protocol exploitation
description: "Analyze MQTT/CoAP/AMQP brokers, packet captures, and configuration artifacts for auth bypass, ACL gaps, retained-message leaks, SSRF/RCE bridges, and unprotected telemetry in authorized labs."
category: misc
triggers: ["mqtt", "mosquitto", "coap", "amqp", "iot protocol", "broker", "pubsub", "telemetry", "retained message"]
tools: ["python3"]
optional_tools: ["python3", "mosquitto_sub", "mosquitto_pub", "tshark", "curl", "amqpcli"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, misc-hardware-rf-sdr-ics-pipeline]
references: [skill:misc-category-overview, skill:misc-hardware-rf-sdr-ics-pipeline]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://mqtt.org/"
source_license: "Reference-documentation"
---
# MQTT, CoAP, and AMQP IoT protocol exploitation

Use for authorized IoT/CTF captures, broker configs, or offline packet artifacts.

## Workflow

1. **Identify broker and transport.** MQTT uses TCP 1883/8883 (TLS), MQTT over WebSocket, `CONNECT`/`CONNACK`, `PUBLISH`/`SUBSCRIBE`, QoS 0/1/2, retained messages, will messages, and client IDs. CoAP uses UDP 5683/5684 with `CON`/`NON` messages, method codes, token, options, and blockwise transfer; AMQP 0-9-1 uses 5672/5671 with protocol headers, channels, exchange/queue/bind, and delivery frames.
2. **Extract credentials and ACL gaps.** Search captures/configs for anonymous access, default `mosquitto` users, client-cert absence, topic wildcards (`#`, `+`), retained secrets, and broker bridges/webhooks. For CoAP inspect resource discovery `/.well-known/core`, OBSERVE/subscribe, DTLS/OSCORE; for AMQP inspect vhost/guest defaults and management API.
3. **Map topics/exchanges and payloads.** Reconstruct message flows, sensor/actuator commands, firmware/URL fields, and JSON/Protobuf/Sparkplug B payloads. Look for command injection via topic names, payload deserialization, URL fetches from broker bridges, and leaked tokens/coordinates.
4. **Test safely in lab.** Against an authorized lab broker/device, verify read-only subscription, retained message access, or a controlled publish/state change; do not publish to public brokers or real IoT devices.
5. **Evidence.** Record broker endpoint, protocol version, client ID/auth result, topic/channel/exchange, QoS, payload bytes, timestamps, and controlled marker/state proof. Document TLS/auth/ACL remediation.

## Research basis

- Primary reference: https://mqtt.org/ and https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html
- Secondary reference: https://www.rfc-editor.org/rfc/rfc7252 (CoAP) and https://www.rabbitmq.com/amqp-0-9-1-reference
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"mqtt", b"mosquitto", b"coap", b"amqp", b"publish", b"subscribe", b"broker", b"retained"]
hits = [t.decode() for t in terms if t in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "iot_protocol_signals:", hits)
print("next: tshark -r capture -Y 'mqtt || coap || amqp' -V; inspect broker config/ACL and retained messages")
```
