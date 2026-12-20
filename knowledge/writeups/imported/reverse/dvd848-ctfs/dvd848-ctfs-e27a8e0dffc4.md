# None Shall Pass

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DDA166B73588AA08`
> Repository: Dvd848/CTFs
> Original path: 2024_GoogleCTF_BQ/None_Shall_Pass.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/None_Shall_Pass.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2024 GoogleCTF BQ
**Difficulty:** 

## Description

Can you find the password to this Android App? An Android application was attached.

## Concept

Can you find the password to this Android App? An Android application was attached.

## Objective

Reproduce the documented solution for None Shall Pass and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, strings, ghidra, jadx, pycryptodome

## Phases

### exploitation: Solution

We start by using jadx to unpack the APK: In the application's main activity (output\sources\io\brewfault\noneshallpass\MainActivity.java), we find the following logic: So, we need to provide a password, which will allow us to decrypt the AES-encrypted encryptedFlag. How do we know what's the correct password? Well, hopefully checkPassword will give us a hint. This function is located in the native code, so we need to use a native decompiler such as Ghidra or IDA to inspect it: This function ref

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/None_Shall_Pass]
└─$ /home/user/utils/reversing/jadx/build/jadx/bin/jadx -d output NoneShallPass.apk
INFO  - loading ...
INFO  - processing ...
ERROR - finished with errors, count: 2
```

**Expected:** output\sources\io\brewfault\noneshallpass\MainActivity.

### exploitation: Solution (command 2)

We start by using jadx to unpack the APK: In the application's main activity (output\sources\io\brewfault\noneshallpass\MainActivity.java), we find the following logic: So, we need to provide a password, which will allow us to decrypt the AES-encrypted encryptedFlag. How do we know what's the correct password? Well, hopefully checkPassword will give us a hint. This function is located in the native code, so we need to use a native decompiler such as Ghidra or IDA to inspect it: This function ref

```java
package io.brewfault.noneshallpass;

import android.os.Bundle;
import android.util.Base64;
import android.util.Log;
import android.view.View;
import android.widget.Button;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;
import io.brewfault.noneshallpass.databinding.ActivityMainBinding;
import java.io.UnsupportedEncodingException;
import java.nio.charset.StandardCharsets;
import java.security.InvalidAlgorithmParameterException;
import java.security.InvalidKeyException;
import java.security.NoSuchAlgorithmException;
import javax.crypto.BadPaddingException;
import javax.crypto.Cipher;
import javax.crypto.IllegalBlockSizeException;
import javax.crypto.NoSuchPaddingException;
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.SecretKeySpec;

/* loaded from: classes.dex */
public class MainActivity extends AppCompatActivity {
    private ActivityMainBinding binding;
    private TextView flagText;
    private TextView inputText;
    private Button submitButton;
    private String userText;
    private String logTag = "NONESHALLPASS";
    private byte[] encIv = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15};
    private String encryptedFlag = "SowTrUiy0uSeQrZxZOvp5mYd4yAvPB+UhVwFzHU/ULetHhO2mlulk0Zjx9l+FaNhQMgCbWoM/m/BzOc+ZfHppnVkZ4s5oTT3d9KtFYdb6b0=";

    public native boolean checkPassword(String str);

    static {
        System.loadLibrary("noneshallpass");
    }

    private String decryptFlag(String str) {
        try {
            SecretKeySpec secretKeySpec = new SecretKeySpec(str.getBytes(StandardCharsets.UTF_8), "AES");
            IvParameterSpec ivParameterSpec = new IvParameterSpec(this.encIv);
            Cipher cipher = Cipher.getInstance("AES/CBC/PKCS7Padding");
            cipher.init(2, secretKeySpec, ivParameterSpec);
            return new String(cipher.doFinal(Base64.decode(this.encryptedFlag.getBytes(StandardCharsets.UTF_8), 0)), "UTF-8");
        } catch (UnsupportedEncodingException | InvalidAlgorithmParameterException | InvalidKeyException | NoSuchAlgorithmException | BadPaddingException | IllegalBlockSizeException | NoSuchPaddingException e) {
            Log.w(this.logTag, "Failed to decrypt flag with " + e);
            return "";
        }
    }

    @Override // androidx.fragment.app.FragmentActivity, androidx.activity.ComponentActivity, androidx.core.app.ComponentActivity, android.app.Activity
    protected void onCreate(Bundle bundle) {
        super.onCreate(bundle);
        ActivityMainBinding inflate = ActivityMainBinding.inflate(getLayoutInflater());
        this.binding = inflate;
        setContentView(inflate.getRoot());
        Button button = (Button) findViewById(R.id.submitButton);
        this.submitButton = button;
        button.setOnClickListener(new View.OnClickListener() { // from class: io.brewfault.noneshallpass.MainActivity$$ExternalSyntheticLambda0
            @Override // android.view.View.OnClickListener
            public final void onClick(View view) {
                MainActivity.this.m146lambda$onCreate$0$iobrewfaultnoneshallpassMainActivity(view);
            }
        });
    }

    /* renamed from: lambda$onCreate$0$io-brewfault-noneshallpass-MainActivity, reason: not valid java name */
    /* synthetic */ void m146lambda$onCreate$0$iobrewfaultnoneshallpassMainActivity(View view) {
        TextView textView = (TextView) findViewById(R.id.submitText);
        this.inputText = textView;
        this.userText = textView.getText().toString();
        this.flagText = (TextView) findViewById(R.id.flagTextBox);
        if (checkPassword(this.userText)) {
            this.flagText.setText("Password correct! The flag is:\n" + decryptFlag(this.userText));
        } else {
            this.flagText.setText("I MOVE FOR NO MAN");
        }
    }
}
```

**Expected:** output\sources\io\brewfault\noneshallpass\MainActivity.

### exploitation: Solution (command 3)

We start by using jadx to unpack the APK: In the application's main activity (output\sources\io\brewfault\noneshallpass\MainActivity.java), we find the following logic: So, we need to provide a password, which will allow us to decrypt the AES-encrypted encryptedFlag. How do we know what's the correct password? Well, hopefully checkPassword will give us a hint. This function is located in the native code, so we need to use a native decompiler such as Ghidra or IDA to inspect it: This function ref

```c
bool __fastcall Java_io_brewfault_noneshallpass_MainActivity_checkPassword(__int64 a1, __int64 a2, __int64 a3)
{
  __int64 i; // rbx
  char *user_input; // r15
  size_t user_input_len; // rax
  unsigned __int8 *buffer; // r14
  int num_match; // ebp
  const char *current_password; // r12
  size_t current_password_len; // rax
  unsigned __int8 encoded_encrypted_user_input[8]; // [rsp+8h] [rbp-50h] BYREF
  __int64 v12; // [rsp+10h] [rbp-48h]
  void *ptr; // [rsp+18h] [rbp-40h]
  unsigned __int64 v14; // [rsp+20h] [rbp-38h]

  v14 = __readfsqword(0x28u);
  i = 0LL;
  user_input = (char *)(*(__int64 (__fastcall **)(__int64, __int64, _QWORD))(*(_QWORD *)a1 + 1352LL))(a1, a3, 0LL);
  user_input_len = strlen(user_input);
  buffer = (unsigned __int8 *)malloc(user_input_len);
  doEncryption(montyPythonKey, user_input, buffer);
  strlen(user_input);
  simple_b64_encode(encoded_encrypted_user_input, (unsigned int)buffer);
  num_match = 0;
  do
  {
    current_password = passwords[i];
    current_password_len = strlen(current_password);
    if ( (encoded_encrypted_user_input[0] & 1) != 0 )
    {
      if ( current_password_len != v12 )
        goto LABEL_2;
    }
    else if ( current_password_len != (unsigned __int64)encoded_encrypted_user_input[0] >> 1 )
    {
      goto LABEL_2;
    }
    num_match += std::string::compare(encoded_encrypted_user_input, 0LL, -1LL, current_password, current_password_len) == 0;
LABEL_2:
    ++i;
  }
  while ( i != 256 );
  free(buffer);
  if ( (encoded_encrypted_user_input[0] & 1) != 0 )
    operator delete(ptr);
  return num_match > 0;
}
```

**Expected:** output\sources\io\brewfault\noneshallpass\MainActivity.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_GoogleCTF_BQ/None_Shall_Pass.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/None_Shall_Pass.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
