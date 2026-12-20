# Stonks   Replication Guide (Windows)

> Imported from `/mnt/hgfs/CTF/HTB/Stonks - Replication Guide (Windows).pdf`
> Category: `forensics`

## Page 1

Stonks: Windows Data Deduplication Forensics
                             Full Replication Guide (Windows VM)




                                             June 2026


Contents
“Stonks” Data-Deduplication Forensics — Full Replication Guide                                        1
  1. How Windows Data Deduplication works (read this first) . . . . . . . . . . . . . . . . . . . 1
  2. Lab setup: VM + tools . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2
  3. Open the evidence in FTK Imager . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3
  4. Part A — Deduplication questions (Q1–Q6) . . . . . . . . . . . . . . . . . . . . . . . . . . 3
  5. Part B — Find the deleted report in the MFT (Q7–Q10) . . . . . . . . . . . . . . . . . . . . 5
  6. Part C — Recover the file from the ChunkStore (Q11–Q13) . . . . . . . . . . . . . . . . . . 6
  7. Part D — Prove the fraud (Q14–Q15) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8
  8. Answer key . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9
  9. Appendix: structures, scripts, cheat-sheets . . . . . . . . . . . . . . . . . . . . . . . . . . 10


“Stonks” Data-Deduplication Forensics — Full Replication Guide
A beginner-friendly, end-to-end walkthrough for solving this challenge in a Windows VM using standard
DFIR tools. Every question is answered, every command is copy-pasteable, and the file-recovery script
is included in full.
     What the case is about: A real-estate company (Aurora Land Development Ltd) inflated
     its profits. The honest “internal” financial statement that showed the real loss was deleted.
     But the volume used Windows Data Deduplication, so the file’s bytes still live inside the
     dedup ChunkStore. We recover them and prove the fraud.



1. How Windows Data Deduplication works (read this first)
If you understand these four ideas, every question becomes easy.
1. Optimization. Dedup scans a volume, breaks files into variable-sized chunks (~32 KB–128 KB,
~64 KB average), and stores one copy of each unique chunk. Files that share data then point at the
same chunks → disk savings.
2. The file becomes a “reparse stub”. After a file is optimized, its normal data is removed from
the file record. The file keeps a tiny reparse point (NTFS attribute type 0xC0, tag 0x80000013 =
IO_REPARSE_TAG_DEDUP). The reparse data is a recipe that says “my real bytes are chunks X, Y, Z in
the ChunkStore.” The file also gets the SPARSE + REPARSE_POINT attribute flags. On a live system
the filesystem filter driver re-assembles (“rehydrates”) the file transparently when you open it — but
in a dead image you must do it yourself.
3. The ChunkStore. Everything lives in a hidden folder on the deduplicated volume:
<Volume>\System Volume Information\Dedup\
    ChunkStore\{GUID}.ddp\


                                                  1

## Page 2

Data\   00000001.00000001.ccc   <- the actual chunk bytes (big)
        Data\   00000001.00000000.0X.cd <- "Cdir" redirection tables
        Stream\ 00010000.00000001.ccc   <- "stream maps" (one per optimized file)
        Stream\ 00010000.00000000.0X.cd
    Settings\   dedupConfig.xml, Dedup.0X.cfg
    State\      dedupStatistics.xml, chunkStoreStatistics.xml, optimizationState.xml
    Logs\
  • A .ccc file is a Chunk Container. Inside it, every record starts with the magic Ckhr followed by an
    88-byte header, then the bytes.
  • A .cd file is a Chunk Directory (magic Cdir) — a redirection table of offsets.
  • A stream map (magic Smap, inside a Ckhr record in the Stream container) is the per-file recipe:
    an ordered list of chunks with each chunk’s length and location in the Data container.
4. Configuration & history live in plain files. Excluded extensions, savings statistics, schedules
and timestamps are all in the XML files under Settings\ and State\, in the Windows Event Log
(Microsoft-Windows-Deduplication/Operational), and in the registry / Task Scheduler.



2. Lab setup: VM + tools
Spin up a Windows 10/11 VM (or Windows Server 2019/2022 if you also want to try native rehydration
in Part C, Method B). Install these free tools.

  Tool                             Use here                         Where to get it

  FTK Imager (free)                Open the .ad1 image, browse      exterro.com/ftk-downloads
                                   volumes, export files
  Eric Zimmerman’s EZ Tools        Parse $MFT and .evtx to CSV      ericzimmerman.github.io
  (MFTECmd, EvtxECmd)
  Timeline Explorer (EZ Tools)     View/filter the CSVs from        ericzimmerman.github.io
                                   above
  Registry Explorer (EZ Tools)     Browse SYSTEM/SOFTWARE           ericzimmerman.github.io
                                   hives
  HxD (hex editor)                 Read raw $MFT records &          mh-nexus.de/en/hxd
                                   chunk headers
  Python 3                         Run the recovery script (no      python.org/downloads
                                   extra modules needed)
  Notepad++ or VS Code             Read the UTF-16 dedup XML        notepad-plus-plus.org
                                   config files
  7-Zip                            Unzip EZ Tools / peek inside     7-zip.org
                                   the .docx


    EZ Tools tip: download with the official PowerShell helper, and always extract with 7-Zip
    (Windows’ built-in unzip blocks the DLLs):
    # Run in PowerShell; downloads all EZ tools into C:\Tools
    iwr https://raw.githubusercontent.com/EricZimmerman/Get-ZimmermanTools/master/Get-
     ↪  ZimmermanTools.ps1 -OutFile
     ↪  $env:TEMP\gzt.ps1
    & $env:TEMP\gzt.ps1 -Dest C:\Tools -NetVersion 9

    The evidence file is evidence.ad1 (inside Stonks.zip, password hacktheblue). .ad1 is
    AccessData’s logical image format — FTK Imager opens it natively.




                                                  2

## Page 3

3. Open the evidence in FTK Imager
  1. Unzip Stonks.zip (password hacktheblue) → evidence.ad1.
  2. FTK Imager → File > Add Evidence Item… > Image File > browse to evidence.ad1 > Finish.
  3. In the Evidence Tree you’ll see two NTFS volumes:
        • Partition 2 [40095MB] : NONAME [NTFS] → this is C: (the system volume).
        • Partition 3 [512MB] : Data [NTFS] → this is D: — the deduplicated volume with all the
          company folders (Finance, HR, Legal, …) and the ChunkStore.
  4. Export the files you’ll analyse. Right-click an item > Export Files…. Export at least:
        • From D: → the whole [root]\System Volume Information\Dedup\ folder, the [root]\$MFT,
          and [root]\Finance\Reports\Annual\2024\.
        • From C: → Windows\System32\winevt\logs\ (the Deduplication and System logs), Win-
          dows\System32\config\ (SYSTEM, SOFTWARE), and Windows\System32\Tasks\Microsoft\Windows\Ded
     Put exports somewhere simple, e.g. C:\Case\D\… and C:\Case\C\…. The script in Part C
     assumes paths like that.
     Deleted files are visible in FTK Imager with a red X on the icon — you’ll literally
     see Internal Consolidated Financial Statements 2024.docx marked deleted in
     D:\Finance\Reports\Annual\2024\. But to recover its contents we need the ChunkStore
     (Part C), because its data is gone from the file record.



4. Part A — Deduplication questions (Q1–Q6)
Timezone note (important!)

This machine’s timezone is SE Asia Standard Time (UTC+7) (you can confirm it in Registry Explorer:
SYSTEM\ControlSet001\Control\TimeZoneInformation). - Event logs store time in UTC. Event
Viewer shows it in your local time, which can confuse you — switch your VM to UTC, or just read the raw
SystemTime (always UTC). - Scheduled-task times are written in local time (no “Z” suffix). Below,
event-log answers are given in UTC; the Task answer (Q6) is local.



Q1 — When was Data Deduplication first installed?

Artifact: System.evtx, Event ID 7045 (“A service was installed in the system”). When the dedup
feature is added, Windows installs its services.
Tool — Event Viewer (built-in): Event Viewer > Action > Open Saved Log… > select System.evtx
> Filter Current Log… > Event ID 7045. Look for Data Deduplication Service.
Tool — EZ Tools (faster to search):
C:\Tools\EvtxECmd\EvtxECmd.exe -f "C:\Case\C\winevt\logs\System.evtx" --csv C:\Case\out --csvf
 ↪  system.csv
# Open system.csv in Timeline Explorer, filter Map/Payload for "Data Deduplication Service"

Result: three services install back-to-back:
2025-09-18 09:56:40Z Data Deduplication Service                  (svchost -k ddpsvc)
2025-09-18 09:56:41Z Dedup                              (system32\drivers\dedup.sys)
2025-09-18 09:56:41Z   Data Deduplication Volume Shadow Copy Service      (svchost -
k ddpvssvc)
     ✔ Q1 = 2025-09-18 09:56:40 UTC (16:56:40 local). The driver/VSS service follow one
     second later.




                                                  3

## Page 4

Q2 — How many bytes were saved after the first optimization job?

Artifact: Microsoft-Windows-Deduplication%4Operational.evtx, Event ID 6153 (“optimization
job completed”). The event payload contains a SavedSpace field.
Tool — Event Viewer: open the log, filter Event ID 6153, click the earliest one, open the Details >
Friendly/XML view, read SavedSpace.
Tool — EZ Tools:
C:\Tools\EvtxECmd\EvtxECmd.exe -f
 ↪  "C:\Case\C\winevt\logs\Microsoft-Windows-Deduplication%4Operational.evtx" --csv
 ↪  C:\Case\out --csvf dedup_op.csv
# Timeline Explorer: filter EventId = 6153, sort by time ascending, read SavedSpace in the
 ↪  Payload column

First 6153 event:
2025-09-18 10:11:07Z JobType=1 (Optimization) SavedSpace=6805707 OptimizedFileCount=166 Savin
    ✔ Q2 = 6,805,707 bytes.
    Event-ID mini-reference for this log: 6153 job completed (has SavedSpace/OptimizedFileCount),
    6158/6148 optimization started/running, 6160/6156 scrubbing, 6170/6157 un-optimization,
    4119 “insufficient disk space” change-log warning (benign here), 4101 service checkpoint.



Q3 — When was Dedup most recently re-enabled on D:?

Artifact: D:\System Volume Information\Dedup\Settings\dedupConfig.xml. Every time the vol-
ume’s dedup config is written (e.g. Enable-DedupVolume / Set-DedupVolume), the changeTime property
is updated. It’s a Windows FILETIME (100-ns ticks since 1601).
Open dedupConfig.xml in Notepad++ (it’s UTF-16). You’ll see:
<property name='changeTime' type='VT_UI8' value='134028128759740533'></property>

Convert the FILETIME:
[DateTime]::FromFileTimeUtc(134028128759740533).ToString("yyyy-MM-dd HH:mm:ss 'UTC'")
# -> 2025-09-20 03:34:35 UTC

Cross-check: the Operational log shows a manual optimization job kicking off seconds later at 2025-
09-20 03:34:49Z — exactly what you’d expect right after a re-enable.
    ✔ Q3 = 2025-09-20 03:34:35 UTC (10:34:35 local).



Q4 — Which file extensions are NOT optimized?

Artifact: same dedupConfig.xml. Two properties exclude files from optimization:
<property name='excludeFileExtensions'        value='mp4|avi|iso|bak|tif'></property>
<property name='excludeFileExtensionsDefault' value='edb|jrs'></property>

Both lists are skipped entirely. (Don’t confuse these with noCompressionFileExtensions — those files
are optimized, just stored without extra compression.)
Combine and sort alphabetically:
    ✔ Q4 = avi, bak, edb, iso, jrs, mp4, tif (user-set: avi, bak, iso, mp4, tif — plus the built-in
    defaults edb, jrs)




                                                  4

## Page 5

Q5 — How many files were optimized?

Artifact: D:\System Volume Information\Dedup\State\dedupStatistics.xml:
<property name='optimizedFileCount' type='VT_UI8' value='168'></property>

This matches the OptimizedFileCount in the latest 6153 event.
    ✔ Q5 = 168 files.



Q6 — When does the next Throughput Optimization job run?

Artifact: the scheduled task definition file (no extension): C:\Windows\System32\Tasks\Microsoft\Windows\De
Open it in a text editor — it’s XML:
<CalendarTrigger>
  <StartBoundary>2025-09-20T06:50:00</StartBoundary>
  <Enabled>true</Enabled>
  <ScheduleByWeek><WeeksInterval>1</WeeksInterval></ScheduleByWeek>
</CalendarTrigger>
...
<Command>%systemroot%\system32\ddpcli.exe</Command>
<Arguments>enqueue /opt /scheduled /vol * /priority normal /throttle none /memory
 ↪  50</Arguments>

It’s a weekly task and the registry shows it had never run yet (TaskCache LastRunTime = 0), so the
next run = the StartBoundary. The time has no “Z”, so it is local time.
    ✔ Q6 = 2025-09-20 06:50:00 (local, UTC+7) — i.e. 2025-09-19 23:50:00 UTC.
    Optional cross-check in Registry Explorer: open the SOFTWARE hive → Microsoft\Windows
    NT\CurrentVersion\Schedule\TaskCache\Tree\Microsoft\Windows\Deduplication\ThroughputOptimi
    to get the task GUID, then look under …\TaskCache\Tasks\{GUID}\DynamicInfo.



5. Part B — Find the deleted report in the MFT (Q7–Q10)
Parse the MFT (Q7, Q8)

Run MFTECmd on the D: $MFT you exported:
C:\Tools\MFTECmd\MFTECmd.exe -f "C:\Case\D\$MFT" --csv C:\Case\out --csvf mft.csv

Open mft.csv in Timeline Explorer and type Internal Consolidated in the search box. You’ll find
one row:

  EntryNumber             InUse                      ParentPath            FileName

  46                      False (deleted)            .\Finance\Reports\Annual\2024
                                                                          Internal
                                                                          Consolidated
                                                                          Financial
                                                                          Statements
                                                                          2024.docx


InUse = False confirms the record is deleted. Note the sibling files (Audited …) are live — only the
honest internal version was removed.
    ✔ Q7 = Internal Consolidated Financial Statements 2024.docx ✔ Q8 = MFT entry
    number 46


                                                 5

## Page 6

Read the raw record in HxD (Q9, Q10)

This is the most reliable way to get the exact attribute flags and offsets. Open the exported $MFT in
HxD.
Each MFT record is 1024 bytes, so record 46 starts at 46 × 1024 = 47104 = 0x0000B800. In HxD:
Search > Go to > Offset (hex) > B800. You’ll see the ASCII FILE0 signature.
Walk the attributes (each attribute header = type DWORD at +0x00, length DWORD at +0x04). Starting
at the first-attribute offset (0x38 inside the record → file offset 0xB838):

                File offset   Attribute type   Name                           Length

                0xB838        0x10             $STANDARD_INFORMATION          0x60 (96)
                0xB898        0x30             $FILE_NAME                     0xC8 (200)
                0xB960        0x80             $DATA (non-resident, sparse)   0x50 (80)
                0xB9B0        0xC0             $REPARSE_POINT                 0xA0 (160)


At 0xB9B0 you’ll see the bytes C0 00 00 00 — that is where the $REPARSE_POINT attribute begins.
     ✔ Q10 = 0x0000B9B0 (= record 46 start 0xB800 + attribute offset 0x1B0)
FILE_ATTRIBUTE flags (Q9): the flags live in the $STANDARD_INFORMATION content at content-offset
+0x20. For record 46 that is file offset 0xB870. Read the 4 bytes there:
0xB870:    20 06 00 00        ->   0x00000620
Decode 0x620:
0x020   FILE_ATTRIBUTE_ARCHIVE
0x200   FILE_ATTRIBUTE_SPARSE_FILE
0x400   FILE_ATTRIBUTE_REPARSE_POINT
The SPARSE_FILE + REPARSE_POINT pair is the classic fingerprint of a dedup-optimized file.
     ✔ Q9 (ascending by hex): 1. FILE_ATTRIBUTE_ARCHIVE — 0x20 2. FILE_ATTRIBUTE_SPARSE_FILE
     — 0x200 3. FILE_ATTRIBUTE_REPARSE_POINT — 0x400
While you’re at 0xB9B0, the reparse content (starting +0x18 at 0xB9C8) begins 13 00 00 80 = tag
0x80000013 (DEDUP), and a little further in you can spot E1 61 01 00 = 0x000161E1 = 90593, the
file’s real size — handy as a sanity check for Part C.



6. Part C — Recover the file from the ChunkStore (Q11–Q13)
The deleted file’s bytes are gone from its record but still sit as chunks in the Data container. We follow
the recipe: reparse data → stream map (Smap) → list of chunks → pull each chunk out of the
Data container → concatenate.

Method A — reconstruct with a script (recommended, works on any image)

Save the script below as recover_dedup.py, edit the paths at the top to match your FTK exports, and
run python recover_dedup.py. No third-party modules needed.
#!/usr/bin/env python3
# recover_dedup.py - Rebuild a Windows Data-Deduplication optimized file
# from an exported NTFS $MFT + the ChunkStore container files.

import struct, hashlib, os

# ---- EDIT THESE PATHS to match what you exported with FTK Imager ----



                                                      6

## Page 7

MFT_PATH   = r"C:\Case\D\$MFT"
DDP_DIR    = r"C:\Case\D\System Volume
 ↪  Information\Dedup\ChunkStore\{6F89FF76-AE45-4802-BD0E-4075177C075F}.ddp"
DATA_CCC   = os.path.join(DDP_DIR, "Data",   "00000001.00000001.ccc")   # actual chunk bytes
STREAM_CCC = os.path.join(DDP_DIR, "Stream", "00010000.00000001.ccc")   # stream maps
TARGET_REC = 46                              # MFT entry of the file to recover
OUT_PATH   = r"C:\Case\recovered.docx"
# ---------------------------------------------------------------------

REC_SIZE = 1024      # NTFS MFT record size
CHUNK_HDR = 88       # 'Ckhr' data-chunk header length (0x58)

mft    = open(MFT_PATH,   "rb").read()
stream = open(STREAM_CCC, "rb").read()
data   = open(DATA_CCC,   "rb").read()

def reparse_buffer(recno):
    """Return the IO_REPARSE_TAG_DEDUP data buffer from an MFT record."""
    r = mft[recno*REC_SIZE:(recno+1)*REC_SIZE]
    assert r[:4] == b"FILE", "record %d is not a FILE record" % recno
    off = struct.unpack_from("<H", r, 0x14)[0]             # first attribute
    while off + 8 <= REC_SIZE:
        atype = struct.unpack_from("<I", r, off)[0]
        if atype == 0xFFFFFFFF: break
        alen = struct.unpack_from("<I", r, off+4)[0]
        if alen == 0: break
        if atype == 0xC0:                                  # $REPARSE_POINT (resident)
            csize = struct.unpack_from("<I", r, off+0x10)[0]
            coff = struct.unpack_from("<H", r, off+0x14)[0]
            content = r[off+coff: off+coff+csize]
            tag = struct.unpack_from("<I", content, 0)[0]
            rlen = struct.unpack_from("<H", content, 4)[0]
            return tag, content[8:8+rlen]                  # 8-byte reparse header skipped
        off += alen
    raise SystemExit("no $REPARSE_POINT on record %d" % recno)

tag, buf = reparse_buffer(TARGET_REC)
assert tag == 0x80000013, "record %d is not a dedup reparse point" % TARGET_REC
file_size = struct.unpack_from("<Q", buf, 0x08)[0]        # real logical size
smap_off = struct.unpack_from("<I", buf, 0x40)[0]         # stream-map offset in Stream
 ↪  container

# ---- parse the stream map (Smap): ordered list of chunks ----
assert stream[smap_off:smap_off+4] == b"Ckhr"
p = stream.find(b"Smap", smap_off, smap_off+0x200) + 8    # skip 'Smap' + 4-byte version
chunks, prev = [], 0
while p + 0x40 <= len(stream):
    one = struct.unpack_from("<I", stream, p+4)[0]
    doff = struct.unpack_from("<I", stream, p+8)[0]       # offset in Data container
    dcid = struct.unpack_from("<I", stream, p+12)[0]      # data container id
    cum = struct.unpack_from("<Q", stream, p+16)[0]       # cumulative size so far
    clen = struct.unpack_from("<Q", stream, p+0x38)[0]    # this chunk's length
    if not (one == 1 and 0 < dcid < 16 and 0 < doff < len(data) and cum > prev and clen > 0):
        break                                             # reached the next record
    chunks.append((doff, clen)); prev = cum
    p += 0x40

# ---- pull each chunk's bytes out of the Data container and join ----
out = b""
for doff, clen in chunks:
    assert data[doff:doff+4] == b"Ckhr"
    dlen = struct.unpack_from("<I", data, doff+12)[0]     # chunk data length (authoritative)



                                               7

## Page 8

out += data[doff+CHUNK_HDR: doff+CHUNK_HDR+dlen]

open(OUT_PATH, "wb").write(out)
print("number of chunks      :", len(chunks))
print("first chunk length    :", chunks[0][1], "bytes")
print("recovered size        :", len(out), " (expected", file_size, ")")
print("starts with PK (docx) :", out[:4] == b"PK\x03\x04")
print("SHA-256               :", hashlib.sha256(out).hexdigest())

Expected output:
number of chunks      : 2
first chunk length    : 61095 bytes
recovered size        : 90593 (expected 90593)
starts with PK (docx) : True
SHA-256            : e51e773e5404f29cc2816cff3fbdcc8b2c28f9e8040a6e7fe926b21336b66513
     ✔ Q11 = 2 chunks ✔ Q12 = 61,095 bytes (first chunk; 0xEEA7) ✔ Q13 = SHA-256 e51e
     773e5404f29cc2816cff3fbdcc8b2c28f9e8040a6e7fe926b21336b66513
Verify the hash with native Windows tools:
Get-FileHash C:\Case\recovered.docx -Algorithm SHA256
# or:
certutil -hashfile C:\Case\recovered.docx SHA256

     Why this works without decompression: a .docx is already a ZIP, so dedup stored these
     chunks uncompressed — the first chunk literally starts with PK\x03\x04. If you ever recover
     a file whose chunks are compressed, the Ckhr header flags will indicate it and you’d zlib/LZ-
     decompress each chunk before joining. (You can recover the live Audited docx the same
     way — just set TARGET_REC = 44.)

Method B — let Windows rehydrate it (native, the “gold standard”)

If you instead had a full disk/volume image (E01 or raw .dd) rather than this logical AD1, the cleanest
route is to let Windows do the work: 1. Write the volume image to a VHD and attach it (Disk Management
> Attach VHD), or mount the E01 read/write with Arsenal Image Mounter. 2. On a Windows Server
2016+ VM, install the feature once: powershell             Install-WindowsFeature -Name FS-Data-
Deduplication 3. Bring the volume online. Reading any optimized file now transparently rehydrates it.
To force it: powershell      Expand-DedupFile -Path "D:\Finance\Reports\Annual\2024\Internal
Consolidated Financial Statements 2024.docx" Because our evidence is a logical AD1 (it contains
files, not a mountable dedup volume), Method A is the reliable path for this challenge — and it’s
also the only way to answer the chunk-count / chunk-length questions, which require reading the stream
map directly.



7. Part D — Prove the fraud (Q14–Q15)
Q14 — Who drafted the report?

A .docx is a ZIP. Author metadata lives in docProps/core.xml.
# peek inside the recovered docx
Add-Type -AssemblyName System.IO.Compression.FileSystem
$z = [IO.Compression.ZipFile]::OpenRead("C:\Case\recovered.docx")
$e = $z.GetEntry("docProps/core.xml")
$r = New-Object IO.StreamReader($e.Open()); $r.ReadToEnd(); $r.Close(); $z.Dispose()

You’ll see:



                                                  8

## Page 9

<dc:creator>Elaine Chua - Senior Accountant</dc:creator>
<cp:lastModifiedBy>Elaine Chua - Senior Accountant</cp:lastModifiedBy>
<dcterms:created>2025-09-16T15:59:00Z</dcterms:created>

(Or simply: right-click recovered.docx > Properties > Details, or open in Word > File > Info.)
      ✔ Q14 = Elaine Chua (Senior Accountant).

Q15 — How much was profit overstated?

Open both the recovered Internal (real) report and the Audited (public) report in Word and compare
the consolidated income statement. The prior-year (2023) column is identical in both — only FY2024
was doctored:

                  FY2024 line item                 Audited (public)   Internal (actual)

                  Revenue                               10,082,467           6,083,427
                  Profit before taxation                 3,312,702          (1,432,882)
                  Profit for the year                   2,672,196          (1,647,555)
                  Total comprehensive income             2,398,074          (1,921,677)


Overstatement = 2,672,196 - (-1,647,555) = 4,319,751
The audited statements booked a profit of 2,672,196 where the company actually made a loss of
1,647,555.
      ✔ Q15 = profit for the year overstated by 4,319,751.



8. Answer key

  #                                  Question                          Answer

  1                                  Dedup feature first installed     2025-09-18 09:56:40 UTC
  2                                  Bytes saved after first           6,805,707
                                     optimization job
  3                                  Most recently re-enabled on D:    2025-09-20 03:34:35 UTC
  4                                  Extensions not optimized          avi, bak, edb, iso, jrs, mp4,
                                     (A→Z)                             tif
  5                                  Files optimized                   168
  6                                  Next Throughput Optimization      2025-09-20 06:50:00
                                     run                               (local, UTC+7)
  7                                  Deleted report                    Internal Consolidated
                                                                       Financial Statements
                                                                       2024.docx
  8                                  MFT entry number                  46
  9                                  FILE_ATTRIBUTE flags (asc.        ARCHIVE 0x20,
                                     hex)                              SPARSE_FILE 0x200,
                                                                       REPARSE_POINT 0x400
  10                                 $REPARSE_POINT offset in          0x0000B9B0
                                     $MFT
  11                                 Number of dedup chunks            2
  12                                 First chunk data length           61,095 bytes


                                                    9

## Page 10

#                            Question                      Answer

  13                           SHA-256 of recovered report   e51e773e5404f29cc2816cf
                                                             f3fbdcc8b2c28f9e8040a6e
                                                             7fe926b21336b66513
  14                           Author                        Elaine Chua
  15                           Profit overstated by          4,319,751




9. Appendix: structures, scripts, cheat-sheets
9.1 NTFS MFT record cheat-sheet

Record header (per 1024-byte record)
  0x00 "FILE" signature
  0x14 WORD offset to first attribute
  0x16 WORD flags (bit0 = in-use; bit1 = directory)       <- 0x0000 means DELETED
  0x18 DWORD used size of record
Attribute header
 0x00 DWORD type (0x10=$STD_INFO, 0x30=$FILE_NAME, 0x80=$DATA, 0xC0=$REPARSE_POINT, 0xFFFFFFFF=
  0x04 DWORD length (use this to jump to the next attribute)
  0x08 BYTE non-resident flag
  0x10 DWORD content size     (resident only)
  0x14 WORD content offset (resident only)
$STANDARD_INFORMATION content
  +0x20 DWORD FILE_ATTRIBUTE flags     <- Q9 reads this
$REPARSE_POINT content
  +0x00 DWORD reparse tag (0x80000013 = dedup)
  +0x04 WORD reparse data length
  +0x08 ...   reparse data buffer

9.2 Dedup ChunkStore cheat-sheet

.cd file -> "Cdir": redirection table (array of DWORD offsets into the .ccc)
.ccc file -> container of records; each record begins "Ckhr" + 88-byte header + payload
Stream container record -> contains an "Smap" (stream map) = ordered chunk list for ONE file
Data   container record -> the actual chunk bytes (here: uncompressed)

Dedup reparse data buffer (inside the file's $REPARSE_POINT):
  +0x08 QWORD real file size
  +0x18 16B     ChunkStore GUID (= the .ddp folder name)
  +0x40 DWORD stream-map offset in the Stream container
  +0x44 DWORD stream container id

Smap entry (0x40 bytes each, right after "Smap"+version):
  +0x04 DWORD flag (==1 for a valid entry)
  +0x08 DWORD offset of the chunk's record in the Data container
  +0x0C DWORD data container id
  +0x10 QWORD cumulative file size up to & incl. this chunk
  +0x38 QWORD this chunk's length
Data chunk ("Ckhr") header:
  +0x0C DWORD chunk data length
  +0x58 ...     chunk bytes (88 = 0x58 byte header)




                                             10

## Page 11

9.3 FILETIME → date (two ways)

# PowerShell
[DateTime]::FromFileTimeUtc(134028128759740533).ToString("u")

# Python
from datetime import datetime, timedelta
print(datetime(1601,1,1) + timedelta(microseconds=134028128759740533//10))



9.4 No FTK Imager? Open the AD1 on Linux

FTK Imager is the easy way, but if you want a scriptable route, the AD1 (v3/v4) format is parseable in
Python with the community library pyad1 (by pcbje) or the C tool AD1-tools (by al3ks1s, also mounts
AD1 via FUSE). On Python 3 you need two tiny fixes to pyad1/reader.py: compare the logical-image
path as bytes (b'Custom Content Image([Multi])') and guard _ReadLastFrom against an empty
segment list. Then iterate and write each file out. (For a Windows-only workflow you don’t need this —
FTK Imager handles AD1 natively.)

9.5 Troubleshooting

  • assert data[doff:doff+4] == b"Ckhr" fails → your DATA_CCC/STREAM_CCC paths are swapped,
    or you exported a different .ccc. There is exactly one Data container and one Stream container
    here (dataContainerCount=1, streamMapContainerCount=1 in chunkStoreStatistics.xml).
  • Recovered size ≠ 90593 → you edited CHUNK_HDR; it must stay 88.
  • $MFT won’t export / shows as a folder → in FTK Imager expand [root], the $MFT is a hidden
    system file at the volume root; right-click > Export Files.
  • Event Viewer times look “wrong” → it’s rendering UTC in your local timezone; set the VM to
    UTC or read the raw SystemTime.
  • EZ Tools won’t run / missing DLL → you unzipped with Windows Explorer; re-extract with 7-Zip.


Prepared as a training walkthrough for the “Stonks” Data Deduplication forensics scenario. All figures
and artifacts were verified against the provided evidence.ad1.




                                                 11
