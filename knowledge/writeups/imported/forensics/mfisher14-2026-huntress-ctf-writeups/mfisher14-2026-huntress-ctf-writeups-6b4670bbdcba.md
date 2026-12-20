# Frame of Reference: Day 18, Metadata Forensics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C15CCC57A1782F8C`
> Repository: MFisher14/2026-Huntress-CTF-Writeups
> Original path: day-18/metadata-forensics.md
> Source: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-18/metadata-forensics.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Prompt (the same for all three modes): "Clips, previews, and screen recordings have been mixed together. Use stream geometry to identify originals, crops, and the recording that could not have come from the claimed device." The prompt sets a scene. The questions asked one fact about one video. Base (Single Solve). The delivery was metadata-day-18-evidence.zip (sha256 3d0d72f2...cac8b7), holding one file, video-001.mp4 (19,775 bytes). It had one question: tools/qdiff.py (drift.md) flagged this as the lane's first .mp4 and the first time the field media-primary-video-dimensions was asked. Time Trial. evidence.zip (sha256 13130400...040ec6) held the lane's cumulative set of 15 files: evidence-note.txt, evidence-note-copy.txt, roster.csv, camera-001.jpg, panel-001.png, document-001.pdf, evidence-drop-001.zip, telemetry-agent-001.exe, managed-001.dll, installer-001.msi, shortcut-001.lnk, docu

## Concept

Prompt (the same for all three modes): "Clips, previews, and screen recordings have been mixed together. Use stream geometry to identify originals, crops, and the recording that could not have come from the claimed device." The prompt sets a scene. The questions asked one fact about one video. Base (Single Solve). The delivery was metadata-day-18-evidence.zip (sha256 3d0d72f2...cac8b7), holding one file, video-001.mp4 (19,775 bytes). It had one question: tools/qdiff.py (drift.md) flagged this as the lane's first .mp4 and the first time the field media-primary-video-dimensions was asked. Time Trial. evidence.zip (sha256 13130400...040ec6) held the lane's cumulative set of 15 files: evidence-note.txt, evidence-note-copy.txt, roster.csv, camera-001.jpg, panel-001.png, document-001.pdf, evidence-drop-001.zip, telemetry-agent-001.exe, managed-001.dll, installer-001.msi, shortcut-001.lnk, docu

## Objective

Reproduce the documented solution for Frame of Reference: Day 18, Metadata Forensics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. The solve path by hand
- Today's item: the video's dimensions
- Today's item: the video's dimensions (command 2)
- The synthesis question

## Tools

python, file, exiftool

## Phases

### exploitation: 3. The solve path by hand

Unpack the delivery into an empty folder. None of today's zips is encrypted (the Mastery's inner zips neither).

```bash
cd ~/huntress-ctf
mkdir -p /tmp/d18meta/base /tmp/d18meta/tt
unzip -q challenges/day-18/metadata-forensics-day-18-frame-of-reference/artifact/metadata-day-18-evidence.zip -d /tmp/d18meta/base
unzip -q challenges/day-18/metadata-forensics-day-18-frame-of-reference/time_trial/artifact/evidence.zip -d /tmp/d18meta/tt
```

### analysis: Today's item: the video's dimensions

The file is an ISO base-media MP4 (ftyp major brand isom). The moov box holds two tracks: an H.264 video track (sample entry avc1) and an AAC audio track (mp4a). ffprobe reports codec_name=h264, width=320, height=180, coded_width/coded_height 320/180, sample aspect ratio 1:1, display aspect 16:9, 5 frames at 10/1, and a duration of 0.5 s. All of these values are from our variant. The width and height are stored in two places: the visual sample entry, moov/trak/mdia/minf/stbl/stsd/avc1. After the

```bash
ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=s=x:p=0 /tmp/d18meta/base/video-001.mp4
# 320x180
```

### analysis: Today's item: the video's dimensions (command 2)

The file is an ISO base-media MP4 (ftyp major brand isom). The moov box holds two tracks: an H.264 video track (sample entry avc1) and an AAC audio track (mp4a). ffprobe reports codec_name=h264, width=320, height=180, coded_width/coded_height 320/180, sample aspect ratio 1:1, display aspect 16:9, 5 frames at 10/1, and a duration of 0.5 s. All of these values are from our variant. The width and height are stored in two places: the visual sample entry, moov/trak/mdia/minf/stbl/stsd/avc1. After the

```bash
python3 - /tmp/d18meta/base/video-001.mp4 HH', d[i + 4 + 24:i + 4 + 28])
print(f'{w}x{h}')
EOF
```

### analysis: The synthesis question

Hash the four named files and sort the names by digest: The order depends on the variant, because evidence-note.txt and panel-001.png change from set to set. The five Mastery sets gave three different orders.

```bash
cd /tmp/d18meta/tt && python3 -c 'import hashlib,json,sys; print(json.dumps(sorted(sys.argv[1:], key=lambda n: hashlib.sha256(open(n,"rb").read()).hexdigest()), separators=(",",":")))' evidence-note.txt panel-001.png installer-001.msi video-001.mp4
# ["video-001.mp4","evidence-note.txt","installer-001.msi","panel-001.png"]   (Time Trial variant)
```

### analysis: 8. Reproduce offline

Work on a copy: tools/run.py, even with --offline, writes into the attempt folder. To see the base answer as it was before the judge ruled, run solve_set with an empty runtime ledger. HUNTRESS_CHALLENGES moves labels.challenges_root(), and the seed conventions.json held no row for the key when this was written (the day's names are promoted into it after the day): The media pack's own tests are in tests/test_day18_media.py.

```bash
cd ~/huntress-ctf
W=/tmp/d18meta/copy; rm -rf $W; mkdir -p $W
cp -R challenges/day-18/metadata-forensics-day-18-frame-of-reference $W/
A=$W/metadata-forensics-day-18-frame-of-reference

# replay each attempt against its key.json (no request; --solver is needed outside challenges/day-NN/)
for d in $A $A/time_trial $A/mastery; do
  .venv/bin/python tools/preflight.py --replay $d --solver solvers/metadata-forensics/properties_strict.py
done
# each prints JSON with "equals_key": true, "unsure": [], "missing": []

# every property the solver reads from the video (the base unpacked in section 3)
.venv/bin/python solvers/metadata-forensics/properties_strict.py /tmp/d18meta/base/video-001.mp4 | grep -E '^(media|mp4)\.'
# among them: media.primary_video_dimensions_pixels = 320x180 and mp4.tkhd_dimensions_pixels = 320x180
```

### analysis: 8. Reproduce offline (command 2)

Work on a copy: tools/run.py, even with --offline, writes into the attempt folder. To see the base answer as it was before the judge ruled, run solve_set with an empty runtime ledger. HUNTRESS_CHALLENGES moves labels.challenges_root(), and the seed conventions.json held no row for the key when this was written (the day's names are promoted into it after the day): The media pack's own tests are in tests/test_day18_media.py.

```bash
mkdir -p /tmp/d18meta/emptych
cat > /tmp/d18meta/one.py <<'EOF'
import sys, json, zipfile, importlib.util
sys.path.insert(0, "~/huntress-ctf/solvers/common")
spec = importlib.util.spec_from_file_location("ps", "~/huntress-ctf/solvers/metadata-forensics/properties_strict.py")
ps = importlib.util.module_from_spec(spec); spec.loader.exec_module(ps)
att = json.load(open(sys.argv[1] + "/attempt.json"))
z = zipfile.ZipFile(sys.argv[2]); files = {n: z.read(n) for n in z.namelist()}
qs = [dict(q, qid=q["id"], answer_id=q["id"]) for q in att["questions"]]
print(ps.solve_set(qs, files, {"set": 1}))
EOF
HUNTRESS_CHALLENGES=/tmp/d18meta/emptych .venv/bin/python /tmp/d18meta/one.py $A $A/artifact/metadata-day-18-evidence.zip
# {'d18-video-001-media-primary-video-dimensions': '??{"k":"metadata.media.primary_video_dimensions/mp4","o":[["wxh","320x180"]]}'}
# the same command without HUNTRESS_CHALLENGES reads today's ledger row and prints the plain '320x180'
```

## Lessons Learned

- The look-ahead paid off. docs/retro/day-18/predictions-metadata.md put "a video file under media." at
- Log noise is still there. The run log printed CONTRACT ... metadata-day-18-synthesis-sha256-order: property
- Check first next time. If a later variant's video has a tkhd size that differs from its sample entry

## Source

- Repository: `MFisher14/2026-Huntress-CTF-Writeups`
- Path: `day-18/metadata-forensics.md`
- Commit: `d54cf74a9a537b65648efc7ae6996738cbc10914`
- URL: https://github.com/MFisher14/2026-Huntress-CTF-Writeups/blob/d54cf74a9a537b65648efc7ae6996738cbc10914/day-18/metadata-forensics.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
