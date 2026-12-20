# bwnfools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73665EC5E55F90FD`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/forensics/Insecure Exfil/bwnfools/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/forensics/Insecure%20Exfil/bwnfools/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

After opening the provided PCAP file, I started examining the HTTP traffic. One particular request stood out a POST to /filestreamingservice/files/..., which suggested a possible file upload. Using the Export Objects → HTTP feature in Wireshark, I found a file upload to shadowsecureupload.com. The domain name itself looked suspicious and matched the context of the challenge. Inspecting the uploaded data revealed multipart form content, including a field that identified a file named Project Seraphim.pdf This confirmed that a PDF had been exfiltrated through the upload. Using this script we can carve out the PDF from the multipart data Running the script successfully produced the PDF. Opening

## Concept

After opening the provided PCAP file, I started examining the HTTP traffic. One particular request stood out a POST to /filestreamingservice/files/..., which suggested a possible file upload. Using the Export Objects → HTTP feature in Wireshark, I found a file upload to shadowsecureupload.com. The domain name itself looked suspicious and matched the context of the challenge. Inspecting the uploaded data revealed multipart form content, including a field that identified a file named Project Seraphim.pdf This confirmed that a PDF had been exfiltrated through the upload. Using this script we can carve out the PDF from the multipart data Running the script successfully produced the PDF. Opening

## Objective

Reproduce the documented solution for bwnfools and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, file, wireshark, dig

## Phases

### exploitation: Solution

After opening the provided PCAP file, I started examining the HTTP traffic. One particular request stood out a POST to /filestreamingservice/files/..., which suggested a possible file upload. Using the Export Objects → HTTP feature in Wireshark, I found a file upload to shadowsecureupload.com. The domain name itself looked suspicious and matched the context of the challenge. Inspecting the uploaded data revealed multipart form content, including a field that identified a file named Project Serap

Documented artifact:
------WebKitFormBoundaryp8AmqEIaAlmns0Sw
Content-Disposition: form-data; name="file"; filename="Project Seraphim.pdf"
Content-Type: application/pdf

%PDF-1.7

**Expected:** revealed multipart form content, including a field that identified a file named Project Seraphim.

### exploitation: Solution (command 2)

After opening the provided PCAP file, I started examining the HTTP traffic. One particular request stood out a POST to /filestreamingservice/files/..., which suggested a possible file upload. Using the Export Objects → HTTP feature in Wireshark, I found a file upload to shadowsecureupload.com. The domain name itself looked suspicious and matched the context of the challenge. Inspecting the uploaded data revealed multipart form content, including a field that identified a file named Project Serap

```python
input_file = "multipart_data.txt"
output_file = "Project_Seraphim.pdf"

with open(input_file, "rb") as f:
data = f.read()

start = data.find(b"%PDF-")
end = data.rfind(b"%%EOF")

if start != -1 and end != -1:
	pdf_data = data[start:end+5] # include %%EOF
	with open(output_file, "wb") as out:
		out.write(pdf_data)
	print(f"✅ Extracted PDF saved as: {output_file}")
else:
	print("❌ PDF markers not found.")
```

**Expected:** revealed multipart form content, including a field that identified a file named Project Seraphim.

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/forensics/Insecure Exfil/bwnfools/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/forensics/Insecure%20Exfil/bwnfools/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
