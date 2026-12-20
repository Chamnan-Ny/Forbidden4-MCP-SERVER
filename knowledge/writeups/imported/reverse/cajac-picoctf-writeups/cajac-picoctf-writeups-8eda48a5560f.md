# Pico Bank

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-69869537C0E826D4`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoMini_by_CMU-Africa/Reverse_Engineering/Pico_Bank.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_CMU-Africa/Reverse_Engineering/Pico_Bank.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/529

## Concept

Next, we do some basic file analysis of the application. The APK-format) is basically a Zip-bundle of files so we can unpack it with unzip. Some Pico Bank-related strings that might come in handy later!?

## Objective

Reproduce the documented solution for Pico Bank and recover the flag.

## Prerequisites

- Next, we open the APK-file in Android Studio. Choose Profile or Debug APK in the menu to the right in the Welcome view and select the APK-file. From the AndroidManifest.xml file we can see that the application uses API Level 34. If the Android SDK isn't installed already we need to install it. This is done as follows: In the File-menu select Settings... Under Languages & Frameworks, select Android

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Basic file analysis of the application
- Decompile the application
- Decompile the application (command 2)

## Tools

burpsuite, curl, python, strings, file, jadx

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/529

**Expected:** Level: Easy
Points: 400
Tags: Reverse Engineering, picoMini by CMU-Africa
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Prince Niyonshuti N.

Description:
In a bustling city where innovation meets finance, Pico Bank has emerged as a beacon of cutting-edge security. 
Promising state-of-the-art protection for your assets, the bank claims its mobile application is impervious 
to all forms of cyber threats. Pico Bank’s tagline, "Security Beyond the Limits," echoes through its high-
tech marketing campaigns, assuring users of their utmost safety.

As a cybersecurity enthusiast, your mission is to test these bold claims. You’ve been hired by a secretive 
organization to put Pico Bank’s mobile app through a rigorous security assessment. The flag might be in one 
or more locations, and additional information reveals that a Pico Bank user’s credentials were leaked in an 
unusual way. Your task is to crack the username and password based on the following profile information:

### analysis: Basic file analysis of the application

Next, we do some basic file analysis of the application. The APK-format) is basically a Zip-bundle of files so we can unpack it with unzip. Some Pico Bank-related strings that might come in handy later!?

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Reverse_Engineering/Pico_Bank]
└─$ file pico-bank.apk
pico-bank.apk: Android package (APK), with gradle app-metadata.properties, with APK Signing Block

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Reverse_Engineering/Pico_Bank]
└─$ unzip pico-bank.apk
Archive:  pico-bank.apk
  inflating: META-INF/com/android/build/gradle/app-metadata.properties
  inflating: classes3.dex
  inflating: DebugProbesKt.bin
 extracting: META-INF/androidx.activity_activity.version
 extracting: META-INF/androidx.annotation_annotation-experimental.version
 extracting: META-INF/androidx.appcompat_appcompat-resources.version
 extracting: META-INF/androidx.appcompat_appcompat.version
  inflating: META-INF/androidx.arch.core_core-runtime.version
 extracting: META-INF/androidx.cardview_cardview.version
 extracting: META-INF/androidx.coordinatorlayout_coordinatorlayout.version
 extracting: META-INF/androidx.core_core-ktx.version
 

 ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Reverse_Engineering/Pico_Bank]
└─$ find . -type f | xargs strings -n 6 | grep -i picobank
Base_Theme_PicoBank
Lcom/example/picobank/R$color;
!Lcom/example/picobank/R$drawable;
Lcom/example/picobank/R$id;
Lcom/example/picobank/R$layout;
Lcom/example/picobank/R$mipmap;
Lcom/example/picobank/R$string;
Lcom/example/picobank/R$style;
Lcom/example/picobank/R$xml;
Lcom/example/picobank/R;
Theme_PicoBank
Q~~~{"Landroidx/activity/R$id;":"4fcfb741","Landroidx/activity/R;":"d8988df1","Landroidx/annotation/experimental/R;":"11d6a8ac","Landroidx/appcompat/R$anim;":"d8cb519e","Landroidx/appcompat/R$attr;":"65725b2","Landroidx/appcompat/R$bool;":"91861e21","Landroidx/appcompat/R$color;":"71efa297","Landroidx/appcompat/R$dimen;":"5b627732","Landroidx/appcompat/R$drawable;":"8011633d","Landroidx/appcompat/R$id;":"518cb3e5","Landroidx/appcompat/R$integer;":"4e7cfad7","Landroidx/appcompat/R$interpolator;":"b6ae8fa7","Landroidx/appcompat/R$layout;":"7d668e19","Landroidx/appcompat/R$string;":"bf75a7c","Landroidx/appcompat/R$style;":"58f2ea9f","Landroidx/appcompat/R$styleable;":"a3508008","Landroidx/appcompat/R;":"5f612f84","Landroidx/appcompat/resources/R$drawable;":"795e0cb2","Landroidx/appcompat/resources/R$styleable;":"2ab55dae","Landroidx/appcompat/resources/R;":"9aca1132","Landroidx/arch/core/R;":"ea3f7f1f","Landroidx/cardview/R$attr;":"98b51478","Landroidx/cardview/R$color;":"a3e042f9","Landroidx/cardview/R$dimen;":"d4063294","Landroidx/cardview/R$style;":"7f3d37dc","Landroidx/cardview/R$styleable;":"f86bb108","Landroidx/cardview/R;":"3cd9cb86","Landroidx/constraintlayout/widget/R$anim;":"48472ed","Landroidx/constraintlayout/widget/R$attr;":"41271524","Landroidx/constraintlayout/widget/R$bool;":"8d9db849","Landroidx/constraintlayout/widget/R$color;":"74f9741d","Landroidx/constraintlayout/widget/R$dimen;":"c28c650e","Landroidx/constraintlayout/widget/R$drawable;":"48466e27","Landroidx/constraintlayout/widget/R$id;":"d78652db","Landroidx/c
```

### analysis: Decompile the application

Then we decompile the application with Jadx-GUI. Going through the source code we find: Credentials (johnson:tricky1990) in Source code -> com -> example.picobank -> Login -> Login(). Flag related code in Source code -> com -> example.picobank -> OTP -> OTP(). And the OTP value in Resources -> resources.arsc -> res -> values -> strings.xml.

```java
this.usernameEditText = (EditText) findViewById(R.id.username);
        this.passwordEditText = (EditText) findViewById(R.id.password);
        this.loginButton = (Button) findViewById(R.id.loginBtn);
        this.loginButton.setOnClickListener(new View.OnClickListener() { // from class: com.example.picobank.Login.1
            @Override // android.view.View.OnClickListener
            public void onClick(View v) {
                String username = Login.this.usernameEditText.getText().toString();
                String password = <REDACTED_SECRET>;
                if ("johnson".equals(username) && "tricky1990".equals(password)) {
                    Intent intent = new Intent(Login.this, (Class) OTP.class);
                    Login.this.startActivity(intent);
                    Login.this.finish();
                    return;
                }
                Toast.makeText(Login.this, "Incorrect credentials", 0).show();
            }
        });
```

### analysis: Decompile the application (command 2)

Then we decompile the application with Jadx-GUI. Going through the source code we find: Credentials (johnson:tricky1990) in Source code -> com -> example.picobank -> Login -> Login(). Flag related code in Source code -> com -> example.picobank -> OTP -> OTP(). And the OTP value in Resources -> resources.arsc -> res -> values -> strings.xml.

```java
public void verifyOtp(String otp) {
        String endpoint = "your server url/verify-otp";
        if (getResources().getString(R.string.otp_value).equals(otp)) {
            Intent intent = new Intent(this, (Class) MainActivity.class);
            startActivity(intent);
            finish();
        } else {
            Toast.makeText(this, "Invalid OTP", 0).show();
        }
        JSONObject postData = new JSONObject();
        try {
            postData.put("otp", otp);
        } catch (JSONException e) {
            e.printStackTrace();
        }
        JsonObjectRequest jsonObjectRequest = new JsonObjectRequest(1, endpoint, postData, new Response.Listener() { // from class: com.example.picobank.OTP.2
            @Override // com.android.volley.Response.Listener
            public void onResponse(JSONObject response) {
                try {
                    boolean success = response.getBoolean("success");
                    if (success) {
                        String flag = response.getString("flag");
                        String hint = response.getString("hint");
                        Intent intent2 = new Intent(OTP.this, (Class) MainActivity.class);
                        intent2.putExtra("flag", flag);
                        intent2.putExtra("hint", hint);
                        OTP.this.startActivity(intent2);
                        OTP.this.finish();
                    } else {
                        Toast.makeText(OTP.this, "Invalid OTP", 0).show();
                    }
                } catch (JSONException e2) {
                    e2.printStackTrace();
                }
```

### analysis: Decompile the application (command 3)

Then we decompile the application with Jadx-GUI. Going through the source code we find: Credentials (johnson:tricky1990) in Source code -> com -> example.picobank -> Login -> Login(). Flag related code in Source code -> com -> example.picobank -> OTP -> OTP(). And the OTP value in Resources -> resources.arsc -> res -> values -> strings.xml.

```java
OK
    9673
    Show password
```

### flag_recovery: Get the flag - Part 1

Looking for the transactions, we find the related code in Jadx-GUI under Source code -> com -> example.picobank -> MainActivity -> transactionList We note that all transactions have binary values. Let's convert them to ASCII with a small Python script. Running the script gives us the first part of the flag

```java
this.transactionList = new ArrayList();
        this.transactionList.add(new Transaction("Grocery Shopping", "2023-07-21", "$ 1110000", false));
        this.transactionList.add(new Transaction("Electricity Bill", "2023-07-20", "$ 1101001", false));
        this.transactionList.add(new Transaction("Salary", "2023-07-18", "$ 1100011", true));
        this.transactionList.add(new Transaction("Internet Bill", "2023-07-17", "$ 1101111", false));
        this.transactionList.add(new Transaction("Freelance Payment", "2023-07-16", "$ 1000011", true));
        this.transactionList.add(new Transaction("Dining Out", "2023-07-15", "$ 1010100", false));
        this.transactionList.add(new Transaction("Gym Membership", "2023-07-14", "$ 1000110", false));
        this.transactionList.add(new Transaction("Stocks Dividend", "2023-07-13", "$ 1111011", true));
        this.transactionList.add(new Transaction("Car Maintenance", "2023-07-12", "$ 110001", false));
        this.transactionList.add(new Transaction("Gift Received", "2023-07-11", "$ 1011111", true));
        this.transactionList.add(new Transaction("Rent", "2023-07-10", "$ 1101100", false));
        this.transactionList.add(new Transaction("Water Bill", "2023-07-09", "$ 110001", false));
        this.transactionList.add(new Transaction("Interest Earned", "2023-07-08", "$ 110011", true));
        this.transactionList.add(new Transaction("Medical Expenses", "2023-07-07", "$ 1100100", false));
        this.transactionList.add(new Transaction("Transport", "2023-07-06", "$ 1011111", false));
        this.transactionList.add(new Transaction("Bonus", "2023-07-05", "$ 110100", true));
        this.transactionList.add(new Transaction("Subscription Service", "2023-07-04", "$ 1100010", false));
        this.transactionList.add(new Transaction("Freelance Payment", "2023-07-03", "$ 110000", true));
        this.transactionList.add(new Transaction("Entertainment", "2023-07-02", "$ 1110101", false));
        this.transactionList.add(new Transaction("Groceries", "2023-07-01", "$ 1110100", false));
        this.transactionList.add(new Transaction("Insurance Premium", "2023-06-28", "$ 1011111", false));
        this.transactionList.add(new Transaction("Charity Donation", "2023-06-26", "$ 1100010", true));
        this.transactionList.add(new Transaction("Vacation Expense", "2023-06-26", "$ 110011", false));
        this.transactionList.add(new Transaction("Home Repairs", "2023-06-24", "$ 110001", false));
        this.transactionList.add(new Transaction("Pet Care", "2023-06-22", "$ 1101110", false));
        this.transactionList.add(new Transaction("Personal Loan", "2023-06-18", "$ 1100111", true));
        this.transactionList.add(new Transaction("Childcare", "2023-06-15", "$ 1011111", false));
        this.transactionAdapter = new TransactionAdapter(this.transactionList);
        this.transactionsRecyclerView.setAdapter(this.transactionAdapter);
    }
```

### flag_recovery: Get the flag - Part 1 (command 2)

Looking for the transactions, we find the related code in Jadx-GUI under Source code -> com -> example.picobank -> MainActivity -> transactionList We note that all transactions have binary values. Let's convert them to ASCII with a small Python script. Running the script gives us the first part of the flag

```python
#!/usr/bin/env python

transactions = [
    "1110000",  "1101001", "1100011", "1101111", "1000011",  
    "1010100", "1000110", "1111011", "110001",   "1011111", 
    "1101100", "110001", "110011",   "1100100", "1011111", 
    "110100", "1100010",  "110000",  "1110101", "1110100",
    "1011111",  "1100010", "110011",  "110001", "1101110",  
    "1100111", "1011111"
]

bin_func = lambda x: chr(int(x, 2))
flag = map(bin_func, transactions)
print("".join(flag))
```

### flag_recovery: Get the flag - Part 1 (command 3)

Looking for the transactions, we find the related code in Jadx-GUI under Source code -> com -> example.picobank -> MainActivity -> transactionList We note that all transactions have binary values. Let's convert them to ASCII with a small Python script. Running the script gives us the first part of the flag

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Reverse_Engineering/Pico_Bank]
└─$ ./transactions.py
<REDACTED_FLAG>
```

### flag_recovery: Get the flag - Part 2

We get the other part flag by POSTing to the /verify-otp endpoint and check the response. For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_CMU-Africa/Reverse_Engineering/Pico_Bank]
└─$ curl -s -X POST http://amiable-citadel.picoctf.net:62690/verify-otp --json '{"otp":"9673"}' | jq
{
  "success": true,
  "message": "OTP verified successfully",
  "flag": "s3cur3d_}",
  "hint": "The other part of the flag is hidden in the app"
}
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoMini_by_CMU-Africa/Reverse_Engineering/Pico_Bank.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_CMU-Africa/Reverse_Engineering/Pico_Bank.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
