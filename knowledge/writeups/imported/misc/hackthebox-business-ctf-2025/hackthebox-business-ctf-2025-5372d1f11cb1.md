# Synopsis (!)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-467BFA0D4DF0AE90`
> Repository: hackthebox/business-ctf-2025
> Original path: hardware/EchoesOfAuthority/README.md
> Source: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/hardware/EchoesOfAuthority/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Business CTF 2025
**Difficulty:** 

## Description

Echos Of Authority 9th May 2025 Prepared By: 0xSn4k3000 Challenge Author(s): 0xSn4k3000 Difficulty: easy

## Concept

Echos Of Authority 9th May 2025 Prepared By: 0xSn4k3000 Challenge Author(s): 0xSn4k3000 Difficulty: easy

## Objective

Reproduce the documented solution for Synopsis (!) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Knowledge of VoIP calls
- Knowledge of SIP and RTP protocol
- Knowledge of DTMF

## Tools

python, file, wireshark

## Phases

### analysis: Step 1: Open the Capture File

We are provided with a pcapng file, which contains a network traffic capture of the intercepted VoIP call. You can open and analyze this file using a tool like Wireshark. Here's a snippet of the capture: Upon inspecting the traffic, you’ll notice two primary protocols being used: 1. SIP (Session Initiation Protocol): SIP is a signaling protocol used to establish, manage, and terminate communication sessions involving voice, video, or messaging. In this capture, it handles the setup and teardown

Documented artifact:
1	0.000000000	{target_ip}	{target_ip}	SIP/SDP	529	Request: INVITE sip:1337@{target_ip}:5060 |
2	0.001143931	{target_ip}	{target_ip}	SIP	502	Status: 100 Trying |
3	0.001423047	{target_ip}	{target_ip}	SIP/SDP	832	Status: 200 OK (INVITE) |
4	0.001893480	{target_ip}	{target_ip}	SIP	369	Request: ACK sip:1337@{target_ip}:5060 |
5	0.502732305	{target_ip}	{target_ip}	RTP	214	PT=ITU-T G.711 PCMU, SSRC=0x3F993682, Seq=30575, Time=160, Mark
6	0.502769069	{target_ip}	{target_ip}	ICMP	242	Destination unreachable (Port unreachable)
7	0.523006431	{target_ip}	{target_ip}	RTP	214	PT=ITU-T G.711 PCMU, SSRC=0x3F993682, Seq=30576, Time=320
8	0.523033911	{target_ip}	{target_ip}	ICMP	242	Destination unreachable (Port unreachable)
9	0.543005067	{target_ip}	{target_ip}	RTP	214	PT=ITU-T G.711 PCMU, SSRC=0x3F993682, Seq=30577, Time=480
10	0.543032420	{target_ip}	{target_ip}	ICMP	242	Destination unreachable (Port unreachable)
11	0.562982284	{target_ip}	{target_ip}	RTP	214	PT=ITU-T G.711 PCM

### exfiltration: Step 2: Extract the Call

Wireshark is a powerful tool for network analysis, and it includes dedicated features for working with VoIP traffic. At the top menu bar, you'll find a Telephony tab that provides various tools for analyzing telephony protocols. To view VoIP activity: 1. Navigate to Telephony > VoIP Calls. 2. A new window will appear, listing all VoIP calls detected in the capture. 3. In our case, there is a single call present in the traffic: We can see that the call lasted approximately 28 seconds. To analyze

**Expected:** "Start Time","Stop Time","Initial Speaker","From","To","Protocol","Duration","Packets","State","Comments"
"0.000000","28.036433","{target_ip}","sip:1337@{target_ip}:5060","sip:1337@{target_ip}:5060","SIP","00:00:28","6","COMPLETED","INVITE 200"

### exfiltration: Step 4: Extract the Access Key

Now that we have the audio file containing the DTMF tones, we can use a simple Python script to detect the digits pressed during the call. We'll use the soundfile module to load the audio file and the dtmf module to detect the tones: Here's what's happening: soundfile reads the .wav file and returns the audio data and sampling rate. detect() from the dtmf module processes the signal and returns the detected tones. We then extract the tone characters from the detection results. When we run the sc

```python3
python3 -c "from dtmf import detect; import soundfile as sf; data, sr = sf.read('dtmf_audio.wav'); print([t.tone for t in detect(data, sr)])"
```

**Expected:** [None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, None, Non

## Source

- Repository: `hackthebox/business-ctf-2025`
- Path: `hardware/EchoesOfAuthority/README.md`
- Commit: `2fe100549cd0f344d2fd4bb055fb4df0679aecec`
- URL: https://github.com/hackthebox/business-ctf-2025/blob/2fe100549cd0f344d2fd4bb055fb4df0679aecec/hardware/EchoesOfAuthority/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
