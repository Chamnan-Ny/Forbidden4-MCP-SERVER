---
id: forensics-dicom-hl7-fhir
name: DICOM, HL7 v2, and FHIR medical data forensics
description: "Parse DICOM files/streams (tags, pixel data, private tags, burned-in annotations), HL7 v2 messages, and FHIR JSON bundles; recover hidden payloads, reconstruct clinical workflows, and analyze medical-device artifacts."
category: forensics
triggers: ["dicom", "dcm", "hl7", "fhir", "medical", "pacs", "patient record", "pixel data", "medical device"]
tools: ["python3"]
optional_tools: ["python3", "dcmdump", "dcm2pnm", "dcm2json", "pydicom", "hl7apy", "jq", "exiftool"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [forensics-category-overview, forensics-anti-forensics-timestomp-dfir]
references: [skill:forensics-category-overview, skill:forensics-anti-forensics-timestomp-dfir]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.dicomstandard.org/"
source_license: "Reference-documentation"
---
# DICOM, HL7 v2, and FHIR medical data forensics

Use for authorized medical-imaging/healthcare CTF artifacts and defensive forensics.

## Workflow

1. **Identify format and wrapper.** DICOM files start with 128-byte preamble + `DICM` at offset 128; parse explicit/implicit VR little/big endian transfer syntax, meta header group `0002`, data elements `(group,element)` with VR/length, sequences, and encapsulated pixel data (`7FE00010`) with JPEG/JPEG-LS/JPEG2000/RLE fragments. HL7 v2 is pipe-delimited segments (`MSH|^~\&|...`, `PID`, `OBX`, `OBR`, `ORU^R01`) with `\r` separators; FHIR is JSON/XML resources (`Patient`, `Observation`, `Bundle`, `DocumentReference`).
2. **Extract metadata and hidden data.** Enumerate DICOM tags (patient/study/series/UIDs, institution, device, private tags, comments, `ImageComments`, `PixelData`), check OF/UN/OB private elements, string padding, appended data after pixel data, and multi-frame/overlay layers. Decode pixel data with pydicom/ImageMagick and inspect LSB/metadata or burned-in text.
3. **Parse messages and bundles.** For HL7 decode escaping (`\F\`, `\S\`, `\T\`, `\R\`, `\E\`), repeating fields/components, Z-segments, and base64/ED attachments; reconstruct ADT/ORU order and timestamps. For FHIR resolve references (`reference`, `contained`, `binary`/`attachment.data`), extensions, and narrative XHTML.
4. **Analyze exposure and timeline.** Check for PHI leakage, medical-device/network info, credentials/tokens in messages, suspicious observations/orders, and inconsistent timestamps. Correlate study/series UIDs, accession numbers, device serials, and message control IDs.
5. **Evidence.** Record file offset, tag/segment/resource path, decoded value, pixel extraction hash, and clinical-workflow timeline. Do not seek or expose real patient data outside the authorized challenge.

## Research basis

- Primary reference: https://www.dicomstandard.org/ (DICOM standard)
- Secondary reference: https://www.hl7.org/fhir/ and https://hl7.org/implement/standards/product_brief.cfm?product_id=185 (HL7 v2)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "dicom_magic_at_128:", data[128:132] == b"DICM")
print("text_signals:", [term.decode() for term in [b"msh|", b"pid|", b"obx|", b"fhir", b"bundle", b"patient", b"7fe00010"] if term in lower])
print("next: parse DICOM tags/pixel data or HL7 segments/FHIR resources; inspect private tags and attachments")
```
