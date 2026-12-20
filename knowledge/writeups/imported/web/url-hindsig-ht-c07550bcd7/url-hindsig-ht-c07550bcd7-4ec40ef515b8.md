# Solving Magnet Forensics CTF with Plaso, Timesketch, and Colab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DBC0A09EEC29697F`
> Repository: url/hindsig-ht-c07550bcd7
> Original path: https://hindsig.ht/blog/solving-magnet-forensics-ctf-with-plaso-timesketch-colab/
> Source: https://hindsig.ht/blog/solving-magnet-forensics-ctf-with-plaso-timesketch-colab/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Solving Magnet Forensics CTF With Plaso Timesketch Colab.html
**Difficulty:** 

## Description

I’m going to focus on how to find the answers to the CTF questions after all the processing has been done. I’ll quickly summarize the processing steps I did to get to the state when I pick up my walkthrough. I started off by processing the provided E01 image with a basic log2timeline command; nothing special added: Once that finished, I went to Timesketch, made a new sketch, and uploaded the MUS2019-CTF.plaso file I just made. The *.plaso* file is a database containing the results of my log2timeline run; Timesketch can read it and provide a nice, collaborative interface for reviewing and exploring that data. Most of what I’m going to show you is done in Colab by accessing the Timesketch API

## Concept

I’m going to focus on how to find the answers to the CTF questions after all the processing has been done. I’ll quickly summarize the processing steps I did to get to the state when I pick up my walkthrough. I started off by processing the provided E01 image with a basic log2timeline command; nothing special added: Once that finished, I went to Timesketch, made a new sketch, and uploaded the MUS2019-CTF.plaso file I just made. The *.plaso* file is a database containing the results of my log2timeline run; Timesketch can read it and provide a nice, collaborative interface for reviewing and exploring that data. Most of what I’m going to show you is done in Colab by accessing the Timesketch API

## Objective

Reproduce the documented solution for Solving Magnet Forensics CTF with Plaso, Timesketch, and Colab and recover the flag.

## Prerequisites

- First, you can run this notebook and play along instead of reading it here. The Timesketch GitHub has Colab (Timesketch and Colab) that walks through how to install, connect, and explore a Sketch using Colab. Please check it out if you want a more thorough explanation of the setup; I’m just going to show the commands you need to run to get it working: In [1]: Out [1]: Install: pip install timesketch

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Forensics Preprocessing
- Timesketch & Colab Setup
- Timesketch & Colab Setup (command 2)
- Connect to Timesketch

## Tools

python, strings, file

## Phases

### analysis: Forensics Preprocessing

I’m going to focus on how to find the answers to the CTF questions after all the processing has been done. I’ll quickly summarize the processing steps I did to get to the state when I pick up my walkthrough. I started off by processing the provided E01 image with a basic log2timeline command; nothing special added: Once that finished, I went to Timesketch, made a new sketch, and uploaded the MUS2019-CTF.plaso file I just made. The *.plaso* file is a database containing the results of my log2time

**Expected:** ryan:~$ log2timeline.py MUS2019-CTF.plaso MUS-CTF-19-DESKTOP-001.E01

### analysis: Timesketch & Colab Setup

First, you can run this notebook and play along instead of reading it here. The Timesketch GitHub has Colab (Timesketch and Colab) that walks through how to install, connect, and explore a Sketch using Colab. Please check it out if you want a more thorough explanation of the setup; I’m just going to show the commands you need to run to get it working: In [1]: Out [1]:

```python
# Install the TimeSketch API client if you don't have it

!
pip install timesketch
-
api
-
client

# Import some things we'll need

from
 timesketch_api_client 
import
 client

import
 pandas 
as
 pd

pd.options.display.max_colwidth 
=
 60
```

### analysis: Timesketch & Colab Setup (command 2)

First, you can run this notebook and play along instead of reading it here. The Timesketch GitHub has Colab (Timesketch and Colab) that walks through how to install, connect, and explore a Sketch using Colab. Please check it out if you want a more thorough explanation of the setup; I’m just going to show the commands you need to run to get it working: In [1]: Out [1]:

```python
Requirement already satisfied: timesketch-api-client in /usr/local/lib/python2.7/dist-packages (20190124)

Requirement already satisfied: requests in /usr/local/lib/python2.7/dist-packages (from timesketch-api-client) (2.18.4)

Requirement already satisfied: beautifulsoup4 in /usr/local/lib/python2.7/dist-packages (from timesketch-api-client) (4.6.3)

Requirement already satisfied: idna=2.5 in /usr/local/lib/python2.7/dist-packages (from requests->timesketch-api-client) (2.6)

Requirement already satisfied: urllib3=1.21.1 in /usr/local/lib/python2.7/dist-packages (from requests->timesketch-api-client) (1.22)

Requirement already satisfied: certifi>=2017.4.17 in /usr/local/lib/python2.7/dist-packages (from requests->timesketch-api-client) (2019.3.9)

Requirement already satisfied: chardet=3.0.2 in /usr/local/lib/python2.7/dist-packages (from requests->timesketch-api-client) (3.0.4)
```

### analysis: Connect to Timesketch

By default, this will connect to the public demo Timesketch server, which David Cowen has graciously allowed to host a copy of the Plaso timeline of the MUS2019-CTF. Thanks Dave! In [2]: Now that we’ve connected to the Timesketch server, we need to select the Sketch that has the CTF timeline. First we’ll list the available sketches, then print their names: In [3]: Out [3]: Then we’ll select the MUS2019-CTF sketch: In [4]: Lastly, I’ll briefly explain a few parameters of the explore function, whi

**Expected:** #@title Client Information { run: "auto"}

SERVER
 =
 'https://demo.timesketch.org'
 #@param {type: "string"}

USER
 =
 'demo'
 #@param {type: "string"}

PASSWORD
 =
 'demo'
 #@param {type: "string"}

ts_client 
=
 client.TimesketchApi(
SERVER
, 
USER
, 
PASSWORD
)
...
sketches 
=
 ts_client.list_sketches()

for
 i, sketch 
in
 enumerate
(sketches):

  print
(
'[
{0
:d
}
] 
{1
:s
}
'
.format(i, sketch.name))
...
[0] MUSCTF 2019

[1] The Greendale incident - 2019

[2] The Greendale investigation
...
ctf 
=
 sketches[
0
]

### analysis: Q: What is the name of the file associated with MFT entry number 102698?

Since Plaso parses out the MFT entry (or as it calls it, inode) into its own field, let’s do a query for all records with that value: In [5]: Out [5]: Multiple results, as is expected since Plaso creates multiple records for different types of timestamps, but they all point to the same filename: /Users/Administrator/Downloads/TeamViewer_Setup.exe

**Expected:** ts_results 
=
 ctf.explore(

    'inode:102698'
, 

    return_fields
=
'datetime,timestamp_desc,data_type,inode,filename'
, 

    as_pandas
=
True
)

ts_results[[
'datetime'
,
'timestamp_desc'
,
'data_type'
,
'inode'
,
'filename'
]]

### analysis: Q: What is the file name that represented MFT entry 60725 with a sequence number of 10?

The quick way to answer this is to just search for the MFT entry number (60725) and look for references to sequence number 10 in the message field: In [6]: Out [6]: That’s a bunch of rows, so let’s filter it down by searching for messages that contain ‘60725-10’: In [7]: Out [7]: That filename is really long and cut off; let’s just select that field, then deduplicate using set(): In [8]: Out [8]: Another way to solve this is to query for the file reference number directly. That’s not as easy as

**Expected:** ts_results 
=
 ctf.explore(

    '60725'
, 

    return_fields
=
'datetime,timestamp_desc,data_type,filename,message'
, 

    as_pandas
=
True
)

ts_results[[
'datetime'
,
'timestamp_desc'
,
'data_type'
,
'filename'
,
'message'
]]
...
ts_results[ts_results.message.str.contains(
'60725-10'
)]
...
set
(ts_results[ts_results.message.str.contains(
'60725-10'
)].filename)
...
{u'telemetry.P-ARIA-194626ba46434f9ab441dd7ebda2aa64-5f64bebb-ac28-4cc7-bd52-570c8fe077c9-7717.json.new'}
...
ts_results 
=
 ctf.explore(

    '60725'
, 

    return_fields
=
'datetime,timestamp_desc,data_type,file_reference,filename,message'
, 

    as_pandas
=
True
)

ts_results[[
'datetime'
,
'timestamp_desc'
,
'data_type'
,
'file_reference'
,
'filename'
,
'message'
]]
...
# Drop any rows with NaN, since they aren't what we're looking for and will 

# break the below function.

ts_results 
=
 ts_results.dropna()

pd.options.display.max_colwidth 
=
 110

# Replace the file_reference hex value with the human-readable MFT-Seq version. 

# This is basically what Plaso does to display the result in the 'message' 

# string we searched for. 

ts_results[
'file_reference'
] 
=
 ts_results[
'file_reference'
].map(

### analysis: Q: Which file name represents the USN record where the USN number is 546416480?

Like other questions, the quick, generic way to answer is to just search for the unique detail; in this case, search in Timesketch for ‘546416480’. I’ll show the more targeted way below, but it’s pretty simple: In [11]: Out [11]:

**Expected:** ts_results 
=
 ctf.explore(

    'update_sequence_number:546416480'
, 

    return_fields
=
'datetime,timestamp_desc,data_type,update_sequence_number,filename'
, 

    as_pandas
=
True
)

ts_results[[
'datetime'
,
'timestamp_desc'
,
'data_type'
,
'update_sequence_number'
,
'filename'
]]

### analysis: Q: What is the MFT sequence number associated with the file “\Users\Administrator\Desktop\FTK_Imager_Lite_3.1.1\FTK Imager.exe”?

We’ll handle this question like other ones involving the file reference address, except in this case we first need to find the MFT entry number (or inode) from the file name. Searching for the whole file path in Timesketch is problematic (slashes among other things), so let’s search for the file name and then verify the path is right: In [12]: Out [12]: In the second row of the results, we can find the correct path we’re looking for in the message and see that the corresponding inode is 99916. W

**Expected:** ts_results 
=
 ctf.explore(

    'FTK Imager.exe'
, 

    return_fields
=
'datetime,timestamp_desc,data_type,inode,message'
, 

    as_pandas
=
True
)

ts_results[[
'datetime'
,
'timestamp_desc'
,
'data_type'
,
'inode'
,
'message'
]]

### analysis: Q: What is the Volume Serial Number of the Desktop’s OS volume?

I know the VSN can be found in multiple places, but the first one I thought of was as part of a Prefetch file, so let’s do it that way. I’ll search for all ‘volume creation’ Prefetch records, since I don’t really care about which particular one, beyond that it’s from the OS drive. In [13]: Out [13]: 210 rows | 7 columns You can see the VSN in a readable format at the end of the device_path or in the message string. I’m only seeing one value here, so we don’t need to determine which drive was the

**Expected:** ts_results 
=
 ctf.explore(

    'data_type:"windows:volume:creation"'
, 

    return_fields
=
'datetime,timestamp_desc,data_type,device_path,hostname,serial_number,message'
, 

    as_pandas
=
True
)

pd.options.display.max_colwidth 
=
 70

ts_results[[
'datetime'
,
'timestamp_desc'
,
'data_type'
,
'device_path'
,
'hostname'
,
'serial_number'
,
'message'
]]
...
'{0:08X}'
.format(
3438183451
)
...
'CCEE841B'

### analysis: Q: Which user installed Team Viewer?

We can start searching very broadly, then focus in on anything that stands out. Let’s just search everything we have for “TeamViewer”: In [15]: Out [15]: 666 rows | 4 columns That returned a lot of results (600+). We could page through them all, but why not see if there are any interesting clusters first? That sounds like a job for a visualization! You can do this multiple ways; I’ll do it in Python in a second, but the explanation is a bit complicated. The easier way is to do the search in TIme

**Expected:** ts_results 
=
 ctf.explore(

    'TeamViewer'
, 

    return_fields
=
'datetime,timestamp_desc,data_type,message'
, 

    as_pandas
=
True
)

ts_results[[
'datetime'
,
'timestamp_desc'
,
'data_type'
,
'message'
]]
...
ts_results 
=
 ts_results.set_index(
'datetime'
)

ts_results[
'2018'
:].message.resample(
'D'
).count().plot()
...

...
ts_results 
=
 ctf.explore(

    'TeamViewer'
, 

    return_fields
=
'datetime,timestamp_desc,data_type,filename,message'
, 

    as_pandas
=
True
)

ts_results 
=
 ts_results.set_index(
'datetime'
)

ts_results[
'2019-02-20'
:][[
'timestamp_desc'
,
'data_type'
,
'filename'
,
'message'
]]

### analysis: Q: How Many Times

At least how many times did the teamviewer_desktop.exe run? Prefetch is a great artifact for “how many times did something run”-type questions, so let’s look for Prefetch execution entries for the program in question: In [18]: Out [18]:

**Expected:** ts_results 
=
 ctf.explore(

    'data_type:"windows:prefetch:execution" AND teamviewer_desktop.exe'
, 

    return_fields
=
'datetime,timestamp_desc,data_type,executable,run_count,message'
, 

    as_pandas
=
True
)

ts_results[[
'datetime'
,
'timestamp_desc'
,
'data_type'
,
'executable'
,
'run_count'
,
'message'
]]

### analysis: Q: Execute Where

After looking at the TEAMVIEWER_DESKTOP.EXE prefetch file, which path was the executable in at the time of execution? We did all the work for this question with the previous query (the answer is in the message string), but we can explicitly query for the path: In [19]: Out [19]:

**Expected:** ts_results 
=
 ctf.explore(

    'data_type:"windows:prefetch:execution" AND teamviewer_desktop.exe'
, 

    return_fields
=
'datetime,timestamp_desc,data_type,executable,run_count,path'
, 

    as_pandas
=
True
)

ts_results[[
'datetime'
,
'timestamp_desc'
,
'data_type'
,
'executable'
,
'run_count'
,
'path'
]]

## Source

- Repository: `url/hindsig-ht-c07550bcd7`
- Path: `https://hindsig.ht/blog/solving-magnet-forensics-ctf-with-plaso-timesketch-colab/`
- Commit: ``
- URL: https://hindsig.ht/blog/solving-magnet-forensics-ctf-with-plaso-timesketch-colab/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
