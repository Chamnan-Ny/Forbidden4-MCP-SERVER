# How to Deploy a Wii Pwn Challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A260937F6BB3DE2`
> Repository: TowerofHanoi/ToH-CTF-2025-Challenges
> Original path: infra/README.md
> Source: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/infra/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** ToH CTF 2025 Challenges
**Difficulty:** 

## Description

Let’s suppose Frank01001 finally achieved his lifelong dream: writing a CTF pwn challenge for the Nintendo Wii. It’s tested, it’s exploitable, and everything looks fantastic! However, there’s still one final thing to take care of: deployment. It’s a pwn challenge, so you need to remotely deploy it.

## Concept

Let’s suppose Frank01001 finally achieved his lifelong dream: writing a CTF pwn challenge for the Nintendo Wii. It’s tested, it’s exploitable, and everything looks fantastic! However, there’s still one final thing to take care of: deployment. It’s a pwn challenge, so you need to remotely deploy it.

## Objective

Reproduce the documented solution for How to Deploy a Wii Pwn Challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- SD Card Input
- Step 4: Fix the TAS issue
- Step 4: Fix the TAS issue (command 2)
- Step 5: Provide a way to users for interact with the challenge

## Tools

python, file, git, docker

## Phases

### analysis: SD Card Input

Dolphin allows overriding any configuration from the command line. Using the following flag, we can specify a custom SD image:

```bash
--config=Dolphin.General.WiiSDCardPath=/path/to/sdcard.raw
```

### analysis: Step 4: Fix the TAS issue

After a bit of digging (and cursing), we found a suspicious bit of code in Socket.cpp. Apparently, the Dolphin developers consider networking to be a non-deterministic source during speedruns, and thus disable it when TAS features are enabled! In other words, Dolphin deliberately disables networking when recording or playing back TAS input, to preserve determinism. Great for speedrunners — not so great for us. While we briefly considered going back to the X11 input solution, we chose a different

```cpp
// No Wii socket support while using NetPlay or TAS
#include "Core/IOS/Network/Socket.h"

#include 
#include
```

### analysis: Step 4: Fix the TAS issue (command 2)

After a bit of digging (and cursing), we found a suspicious bit of code in Socket.cpp. Apparently, the Dolphin developers consider networking to be a non-deterministic source during speedruns, and thus disable it when TAS features are enabled! In other words, Dolphin deliberately disables networking when recording or playing back TAS input, to preserve determinism. Great for speedrunners — not so great for us. While we briefly considered going back to the X11 input solution, we chose a different

```c
index e80e382930..e0bc77d942 100644
--- a/Source/Core/Core/Core.cpp
+++ b/Source/Core/Core/Core.cpp
@@ -217,6 +217,7 @@ bool IsHostThread()
 bool WantsDeterminism()
 {
   return s_wants_determinism;
+    // return false;
 }
 
 // This is called from the GUI thread. See the booting call schedule in
@@ -958,7 +959,7 @@ void UpdateWantDeterminism(Core::System& system, bool initial)
   // For now, this value is not itself configurable.  Instead, individual
   // settings that depend on it, such as GPU determinism mode. should have
   // override options for testing,
-  bool new_want_determinism = system.GetMovie().IsMovieActive() || NetPlay::IsNetPlayRunning();
+  bool new_want_determinism = /* system.GetMovie().IsMovieActive()  || */ NetPlay::IsNetPlayRunning();
   if (new_want_determinism != s_wants_determinism || initial)
   {
     NOTICE_LOG_FMT(COMMON, "Want determinism UpdateWantDeterminism(new_want_determinism);
+//   if (m_socket_manager)
+//     m_socket_manager->UpdateWantDeterminism(new_want_determinism);
   for (const auto& device : m_device_map)
     device.second->UpdateWantDeterminism(new_want_determinism);
 }
diff --git a/Source/Core/Core/IOS/Network/IP/Top.cpp b/Source/Core/Core/IOS/Network/IP/Top.cpp
index 08008f97b7..52e8796138 100644
--- a/Source/Core/Core/IOS/Network/IP/Top.cpp
+++ b/Source/Core/Core/IOS/Network/IP/Top.cpp
@@ -459,10 +459,10 @@ static DefaultInterface GetSystemDefaultInterfaceOrFallback()
 
 std::optional NetIPTopDevice::IOCtl(const IOCtlRequest& request)
 {
-  if (Core::WantsDeterminism())
-  {
-    return IPCReply(IPC_EACCES);
-  }
+//   if (Core::WantsDeterminism())
+//   {
+//     return IPCReply(IPC_EACCES);
+//   }
 
   switch (request.request)
   {
diff --git a/Source/Core/Core/IOS/Network/SSL.cpp b/Source/Core/Core/IOS/Network/SSL.cpp
index 36caab6305..789c6e3a9c 100644
--- a/Source/Core/Core/IOS/Network/SSL.cpp
+++ b/Source/Core/Core/IOS/Network/SSL.cpp
@@ -230,8 +230,8 @@ std::optional NetSSLDevice::IOCtlV(const IOCtlVRequest& request)
 
   // I don't trust SSL to be deterministic, and this is never going to sync
   // as such (as opposed to forwarding IPC results or whatever), so -
-  if (Core::WantsDeterminism())
-    return IPCReply(IPC_EACCES);
+//   if (Core::WantsDeterminism())
+//     return IPCReply(IPC_EACCES);
 
   auto& system = Core::System::GetInstance();
   auto& memory = system.GetMemory();
diff --git a/Source/Core/Core/IOS/Network/Socket.cpp b/Source/Core/Core/IOS/Network/Socket.cpp
index bae1d48778..967cb297a7 100644
--- a/Source/Core/Core/IOS/Network/Socket.cpp
+++ b/Source/Core/Core/IOS/Network/Socket.cpp
@@ -1214,9 +1214,9 @@ void WiiSockMan::AddPollCommand(const PollCommand& cmd)
 
 void WiiSockMan::UpdateWantDeterminism(bool want)
 {
-  // If we switched into movie recording, kill existing sockets.
-  if (want)
-    Clean();
+//   // If we switched into movie recording, kill existing sockets.
+//   if (want)
+//     Clean();
 }
 
 void WiiSocket::Abort(WiiSocket::sockop* op, s32 value) const
```

### analysis: Step 5: Provide a way to users for interact with the challenge

The final piece of the puzzle was allowing players to upload their own SD card images and TAS input files. For that, we built a simple Python frontend that spawns a Dolphin instance with the appropriate paths for the uploaded SD card and TAS input. Smooth, clean, and fully automated! This is our frontend, and this is the code we use to start a Dolphin instance At this point, we needed a way to avoid players uploading 512MB SD card images just to send two tiny files. Not ideal. The better idea we

```py
def run_with_timeout(sdcard_path, tas_path, nand_path):  
    env = os.environ.copy()
    subprocess.Popen([
        "timeout", "--signal=SIGKILL", "60s",
        "/usr/local/bin/dolphin-emu", "-e", "/forsaken_tower.elf", 
        "-v=OGL", f"--config=Dolphin.General.WiiSDCardPath={sdcard_path}", 
        f"--config=Dolphin.General.NANDRootPath={nand_path}",
        '-m', tas_path
        ], env=env)
```

### analysis: Step 5: Provide a way to users for interact with the challenge (command 2)

The final piece of the puzzle was allowing players to upload their own SD card images and TAS input files. For that, we built a simple Python frontend that spawns a Dolphin instance with the appropriate paths for the uploaded SD card and TAS input. Smooth, clean, and fully automated! This is our frontend, and this is the code we use to start a Dolphin instance At this point, we needed a way to avoid players uploading 512MB SD card images just to send two tiny files. Not ideal. The better idea we

```py
def make_sdcard_from_zip(zip_file_stream, output_path):
    with tempfile.TemporaryDirectory() as tmpdir:
        extract_path = os.path.join(tmpdir, "extracted")
        os.makedirs(extract_path, exist_ok=True)

        safe_extract_zip(zip_file_stream, extract_path)

        subprocess.run(["dd", "if=/dev/zero", f"of={output_path}", "bs=1M", "count=512"], check=True)
        subprocess.run(["mkfs.vfat", "-F", "32", output_path], check=True)
        # Copy files to the SD card image
        for f in os.listdir(extract_path):
            subprocess.run(["mcopy", "-i", output_path, "-s", os.path.join(extract_path, f), "::/"], check=True)

def safe_extract_zip(zip_stream, extract_path):
    with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as tmpzip:
        tmpzip.write(zip_stream.read())
        tmpzip.flush()

    with zipfile.ZipFile(tmpzip.name, 'r') as zip_ref:
        for info in zip_ref.infolist():
            name = info.filename

            # Reject absolute paths
            if os.path.isabs(name):
                raise ValueError(f"Blocked absolute path in zip: {name}")

            # Reject path traversal
            if ".." in os.path.normpath(name).split(os.path.sep):
                raise ValueError(f"Blocked path traversal in zip: {name}")

            # Reject symlinks
            is_symlink = (info.external_attr >> 16) & 0o120000 == 0o120000
            if is_symlink:
                raise ValueError(f"Blocked symlink in zip: {name}")

            extracted_path = os.path.join(extract_path, name)
            if not extracted_path.startswith(os.path.abspath(extract_path)):
                raise ValueError(f"Blocked suspicious zip path: {name}")

        zip_ref.extractall(extract_path)

    os.unlink(tmpzip.name)
```

### analysis: Step 5: Provide a way to users for interact with the challenge (command 3)

The final piece of the puzzle was allowing players to upload their own SD card images and TAS input files. For that, we built a simple Python frontend that spawns a Dolphin instance with the appropriate paths for the uploaded SD card and TAS input. Smooth, clean, and fully automated! This is our frontend, and this is the code we use to start a Dolphin instance At this point, we needed a way to avoid players uploading 512MB SD card images just to send two tiny files. Not ideal. The better idea we

Documented artifact:
qt.qpa.xcb: could not connect to display 
qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.

Available platform plugins are: vnc, minimal, eglfs, xcb, vkkhrdisplay, linuxfb, wayland, minimalegl, offscreen, wayland-egl.

Aborted (core dumped)

## Source

- Repository: `TowerofHanoi/ToH-CTF-2025-Challenges`
- Path: `infra/README.md`
- Commit: `c1e728b67ba618447b38bc69a53f81cfa64cd274`
- URL: https://github.com/TowerofHanoi/ToH-CTF-2025-Challenges/blob/c1e728b67ba618447b38bc69a53f81cfa64cd274/infra/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
