# Johannesburg - Hideout

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-086AD0DB7256D544`
> Repository: Dvd848/CTFs
> Original path: 2021_GoogleCTF_BQ/9_Johannesburg_-_Hideout.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_GoogleCTF_BQ/9_Johannesburg_-_Hideout.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2021 GoogleCTF BQ
**Difficulty:** 

## Description

Johannesburg is hot, and you are on your way to the secret lair. It seems like it is well fortified, even though you are expected under the alias of the assassin, perhaps it will be a better idea to sneak inside the lair, unseen? You climb up on a brick wall, and jump over it. On the other side you spot a lot of guards, quick, hide in a bush. Now you have to sneak past the guards into the main building's entrance. Challenge: Konski-Hiakawa Law of Droids (reversing) In this challenge, you have to find the flag using memory forensics. Good luck! Note, surround the flag with <REDACTED_FLAG>'re looking for. Two files were attached: bzImage and gCTF.apk.

## Concept

Johannesburg is hot, and you are on your way to the secret lair. It seems like it is well fortified, even though you are expected under the alias of the assassin, perhaps it will be a better idea to sneak inside the lair, unseen? You climb up on a brick wall, and jump over it. On the other side you spot a lot of guards, quick, hide in a bush. Now you have to sneak past the guards into the main building's entrance. Challenge: Konski-Hiakawa Law of Droids (reversing) In this challenge, you have to find the flag using memory forensics. Good luck! Note, surround the flag with <REDACTED_FLAG>'re looking for. Two files were attached: bzImage and gCTF.apk.

## Objective

Reproduce the documented solution for Johannesburg - Hideout and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

strings, file, ghidra, jadx

## Phases

### exploitation: Solution

We start by extracting the apk file and poking around: We get two interesting files. MainActivity.java: native-lib.cpp: Assuming we want to arrive to Log.v("WATCHOUT", "You are the winner"), we need validateCTF to return 0. So, we inspect the code for Java_gctf_researchctf_MainActivity_validateCTF and see that we need to return the 10 characters which are saved in /data/data/gctf.researchctf/files/SusanSue.txt so that strcmp will return 0. SusanSue.txt is set by onCreate to Sctf:key:, then by st

```bash
┌──(user@kali)-[/media/sf_CTFs/google/9_Johannesburg_-_Hideout]
└─$ ~/utils/android/jadx/build/jadx/bin/jadx -d output gCTF.apk
INFO  - loading ...
INFO  - processing ...
ERROR - finished with errors, count: 1
```

**Expected:** ┌──(user@kali)-[~/CTFs/google/9_Johannesburg_-_Hideout]
└─$ ~/utils/reversing/vmlinux-to-elf/vmlinux-to-elf bzImage outputKernel.elf
[+] Kernel successfully decompressed in-memory (the offsets that follow will be given relative to the decompressed binary)
[+] Version string: Linux version 3.10.0+ (vldinesh@lab) (gcc version 4.9.x 20150123 (prerelease) (GCC) ) #31 SMP PREEMPT Sun Jul 4 11:14:54 IST 2021
[+] Guessed architecture: x86_64 successfully in 2.68 seconds
[+] Found kallsyms_token_table at file offset 0x00bb5bd0
[+] Found kallsyms_token_index at file offset 0x00bb5f28
[+] Found kallsyms_markers at file offset 0x00bb57c8
[+] Found kallsyms_names at file offset 0x00b56348
[+] Found kallsyms_num_syms at file offset 0x00b56340
[i] Null addresses overall: 0.0060983 %
[+] Found kallsyms_addresses at file offset 0x00b16260
[+] Successfully wrote the new ELF kernel to outputKernel.elf

### exploitation: Solution (command 2)

We start by extracting the apk file and poking around: We get two interesting files. MainActivity.java: native-lib.cpp: Assuming we want to arrive to Log.v("WATCHOUT", "You are the winner"), we need validateCTF to return 0. So, we inspect the code for Java_gctf_researchctf_MainActivity_validateCTF and see that we need to return the 10 characters which are saved in /data/data/gctf.researchctf/files/SusanSue.txt so that strcmp will return 0. SusanSue.txt is set by onCreate to Sctf:key:, then by st

```java
package gctf.researchctf;

import android.app.Activity;

import android.os.Bundle;
import android.os.Environment;
import android.util.Log;
import android.view.View;
import android.widget.EditText;
import android.widget.TextView;
import android.widget.Toast;

import java.io.File;
import java.io.FileOutputStream;

import static android.os.Environment.DIRECTORY_DOWNLOADS;

public class MainActivity extends Activity {
    private EditText tv = null;
    // Used to load the 'native-lib' library on application startup.
    static {
        System.loadLibrary("native-lib");
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);

        setContentView(R.layout.activity_main);
        try{
            File bf = new File(Environment.getExternalStoragePublicDirectory(DIRECTORY_DOWNLOADS), "Raven.txt");
            File f = new File(getApplicationContext().getFilesDir(), "SusanSue.txt");
            FileOutputStream fos = new FileOutputStream(f);
            fos.write("Sctf:key:".getBytes());
            fos.close();
            FileOutputStream bkfos = new FileOutputStream(bf);
            bkfos.write("BKUP:KEY:SecretKey:P@$$".getBytes());
            bkfos.close();

        }catch(Exception e){
            e.printStackTrace();
        }
        tv = findViewById(R.id.editTextTextPersonName);
        tv.setText(stringFromJNI());
    }

    /**
     * A native method that is implemented by the 'native-lib' native library,
     * which is packaged with this application.
     */
    public native String stringFromJNI();

    public native String getCTF(String enteredKey);

    public native int validateCTF(String enteredKey);

    public void read(View view) {
        try{
            File f = new File(getApplicationContext().getFilesDir(), "SusanSue.txt");
            int s = validateCTF(tv.getText().toString());
            if(s == 0){
                Log.v("WATCHOUT", "You are the winner");
                Toast.makeText(getApplicationContext(), "YOU ARE THE WINNER!!!!", Toast.LENGTH_LONG).show();
            }else{
                Log.v("WATCHOUT", "Please keep trying");
                Toast.makeText(getApplicationContext(), "Please keep trying!!!!", Toast.LENGTH_LONG).show();
            }
        }catch (Exception e){
            e.printStackTrace();
        }

    }
}
```

**Expected:** ┌──(user@kali)-[~/CTFs/google/9_Johannesburg_-_Hideout]
└─$ ~/utils/reversing/vmlinux-to-elf/vmlinux-to-elf bzImage outputKernel.elf
[+] Kernel successfully decompressed in-memory (the offsets that follow will be given relative to the decompressed binary)
[+] Version string: Linux version 3.10.0+ (vldinesh@lab) (gcc version 4.9.x 20150123 (prerelease) (GCC) ) #31 SMP PREEMPT Sun Jul 4 11:14:54 IST 2021
[+] Guessed architecture: x86_64 successfully in 2.68 seconds
[+] Found kallsyms_token_table at file offset 0x00bb5bd0
[+] Found kallsyms_token_index at file offset 0x00bb5f28
[+] Found kallsyms_markers at file offset 0x00bb57c8
[+] Found kallsyms_names at file offset 0x00b56348
[+] Found kallsyms_num_syms at file offset 0x00b56340
[i] Null addresses overall: 0.0060983 %
[+] Found kallsyms_addresses at file offset 0x00b16260
[+] Successfully wrote the new ELF kernel to outputKernel.elf

### exploitation: Solution (command 3)

We start by extracting the apk file and poking around: We get two interesting files. MainActivity.java: native-lib.cpp: Assuming we want to arrive to Log.v("WATCHOUT", "You are the winner"), we need validateCTF to return 0. So, we inspect the code for Java_gctf_researchctf_MainActivity_validateCTF and see that we need to return the 10 characters which are saved in /data/data/gctf.researchctf/files/SusanSue.txt so that strcmp will return 0. SusanSue.txt is set by onCreate to Sctf:key:, then by st

```cpp
#include 
#include 

extern "C" JNIEXPORT jstring JNICALL
Java_gctf_researchctf_MainActivity_stringFromJNI(
        JNIEnv* env,
        jobject /* this */) {
    std::string hello = "Hello from C++";
    FILE* tgt_filez_handle = NULL;

    //tgt_filez_handle = fopen(reinterpret_cast(tgt_filez), "w");
    tgt_filez_handle = fopen("/data/data/gctf.researchctf/files/SusanSue.txt", "w");
    const char s[] = {'g', 'C', 'T', 'F', ':', 'K', 'E', 'Y', ':', '\0'};
    fputs(s, tgt_filez_handle);
    fclose(tgt_filez_handle);
    return env->NewStringUTF(hello.c_str());
}

extern "C"
JNIEXPORT jstring JNICALL
Java_gctf_researchctf_MainActivity_getCTF(JNIEnv *env, jobject thiz, jstring entered_key) {
    FILE* tgt_file_handle = fopen("/data/data/gctf.researchctf/files/SusanSue.txt", "r");
    char *content = static_cast(calloc(256, sizeof(char)));

    //fgets(content, 256, tgt_file_handle);
    fscanf(tgt_file_handle, "%s", content);
    fclose(tgt_file_handle);

    return env->NewStringUTF(content);
}

extern "C"
JNIEXPORT jint JNICALL
Java_gctf_researchctf_MainActivity_validateCTF(JNIEnv *env, jobject thiz, jstring entered_key) {
    FILE* tgt_file_handle = fopen("/data/data/gctf.researchctf/files/SusanSue.txt", "r");
    char *content = static_cast(calloc(10, sizeof(char)));

    fgets(content, 10, tgt_file_handle);
    //fscanf(tgt_file_handle, "%s", content);
    fclose(tgt_file_handle);

    const char* ch = env->GetStringUTFChars(entered_key, 0);

    env->ReleaseStringUTFChars(entered_key, ch);
    //__android_log_print(ANDROID_LOG_VERBOSE, APPNAME, "entered ", reinterpret_cast(ch));
    //printf("", ch);
    //__android_log_print(ANDROID_LOG_VERBOSE, APPNAME, "CONTENT ", reinterpret_cast(content));
    //printf("", content);
    int comp = strcmp(content, reinterpret_cast(ch));
    //printf("", comp);
    return comp;
}
```

**Expected:** ┌──(user@kali)-[~/CTFs/google/9_Johannesburg_-_Hideout]
└─$ ~/utils/reversing/vmlinux-to-elf/vmlinux-to-elf bzImage outputKernel.elf
[+] Kernel successfully decompressed in-memory (the offsets that follow will be given relative to the decompressed binary)
[+] Version string: Linux version 3.10.0+ (vldinesh@lab) (gcc version 4.9.x 20150123 (prerelease) (GCC) ) #31 SMP PREEMPT Sun Jul 4 11:14:54 IST 2021
[+] Guessed architecture: x86_64 successfully in 2.68 seconds
[+] Found kallsyms_token_table at file offset 0x00bb5bd0
[+] Found kallsyms_token_index at file offset 0x00bb5f28
[+] Found kallsyms_markers at file offset 0x00bb57c8
[+] Found kallsyms_names at file offset 0x00b56348
[+] Found kallsyms_num_syms at file offset 0x00b56340
[i] Null addresses overall: 0.0060983 %
[+] Found kallsyms_addresses at file offset 0x00b16260
[+] Successfully wrote the new ELF kernel to outputKernel.elf

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_GoogleCTF_BQ/9_Johannesburg_-_Hideout.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_GoogleCTF_BQ/9_Johannesburg_-_Hideout.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
