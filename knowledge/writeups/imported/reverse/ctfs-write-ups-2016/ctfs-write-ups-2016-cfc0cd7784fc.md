# Cyber Security Challenge 2016: Phishing is not a crime

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C0DA183DB84A2BEE`
> Repository: ctfs/write-ups-2016
> Original path: cyber-security-challenge-belgium-2016-qualifiers/Mobile Security/Dexter/README.md
> Source: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Mobile%20Security/Dexter/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Cyber Security Challenge Belgium 2016 Qualifiers
**Difficulty:** 

## Description

Category: Mobile Security Points: 100 Challenge designer: Jeroen Beckers Description: Can you get into Dexter's laboratory? Application file

## Concept

Category: Mobile Security Points: 100 Challenge designer: Jeroen Beckers Description: Can you get into Dexter's laboratory? Application file

## Objective

Reproduce the documented solution for Cyber Security Challenge 2016: Phishing is not a crime and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

wget, python, file

## Phases

### analysis: Write-up

When launching the application, you see a countdown going from 60 to 0, an input field and a submit button. Let's see what this application does: Unzip the APK, Dex2jar the embedded “classes.dex” file and decompile the resulting JAR back to java code: 1. It downloads an APK file from /chall.php and saves it as tf2.apk 2. It extracts the tf2.apk file and loads the contained classes.dex file 3. When submitting a code, the application first verifies the code using the open() method loaded from the

```bash
unzip dexter.apk
  Archive:  dexter.apk
    inflating: AndroidManifest.xml
    extracting: assets/app.apk
    inflating: assets/classes.dex
    inflating: assets/classes_original.dex
    (…)
./d2j-dex2jar.sh classes.dex
    dex2jar classes.dex -> ./classes-dex2jar.jar
```

### analysis: Write-up (command 2)

When launching the application, you see a countdown going from 60 to 0, an input field and a submit button. Let's see what this application does: Unzip the APK, Dex2jar the embedded “classes.dex” file and decompile the resulting JAR back to java code: 1. It downloads an APK file from /chall.php and saves it as tf2.apk 2. It extracts the tf2.apk file and loads the contained classes.dex file 3. When submitting a code, the application first verifies the code using the open() method loaded from the

```java
public static void downloadFile(String paramString, File paramFile)
  {
    int i;
    for (;;)
    {
      try
      {
        Object localObject = (HttpURLConnection)new URL(paramString).openConnection();
        ((HttpURLConnection)localObject).connect();
        paramString = ((HttpURLConnection)localObject).getInputStream();
        paramFile = new FileOutputStream(paramFile);
        ((HttpURLConnection)localObject).getContentLength();
        String str = ((HttpURLConnection)localObject).getHeaderField("Content-Disposition");
        if ((str != null) && (str.indexOf("=") != -1))
        {
          id = str.split("=")[1];
          id = id.split("\\.")[0];
          id = id.split("\"")[1];
          time = Date.parse(((HttpURLConnection)localObject).getHeaderField("Date")) / 1000L;
          localObject = new byte[1048576];
          i = paramString.read((byte[])localObject);
          if (i <= 0) {
            break;
          }
          paramFile.write((byte[])localObject, 0, i);
          continue;
        }
        Log.d("dexter", "ID IS NULLL");
      }
      catch (Exception paramString)
      {
        failed = true;
        return;
      }
    }
    Log.d("dexter", "Written file! bytes = " + i);
    paramFile.close();
  }
```

### analysis: Write-up (command 3)

When launching the application, you see a countdown going from 60 to 0, an input field and a submit button. Let's see what this application does: Unzip the APK, Dex2jar the embedded “classes.dex” file and decompile the resulting JAR back to java code: 1. It downloads an APK file from /chall.php and saves it as tf2.apk 2. It extracts the tf2.apk file and loads the contained classes.dex file 3. When submitting a code, the application first verifies the code using the open() method loaded from the

```java
public static boolean open(String paramString)
  {
    if (paramString.length() != 10) {}
    for (;;)
    {
      return false;
      if ((paramString.substring(0, 2).equals("2b")) && (paramString.charAt(2) == '8') && (new StringBuilder(paramString).reverse().toString().substring(4, 7).equals("72f"))) {}
      try
      {
        MessageDigest localMessageDigest = MessageDigest.getInstance("SHA1");
        localMessageDigest.reset();
        localMessageDigest.update(paramString.getBytes(Charset.forName("UTF8")));
        boolean bool = "50566615ff8e8e8eec6e8d60539dd4eb6f44a1ad".equals(new BigInteger(1, localMessageDigest.digest()).toString(16));
        if (!bool) {}
      }
      catch (NoSuchAlgorithmException paramString)
      {
        for (;;)
        {
          paramString.printStackTrace();
        }
      }
    }
    return true;
  }
```

## Source

- Repository: `ctfs/write-ups-2016`
- Path: `cyber-security-challenge-belgium-2016-qualifiers/Mobile Security/Dexter/README.md`
- Commit: `c7fa308d7bec1c276edaed93905e8605ed199aaf`
- URL: https://github.com/ctfs/write-ups-2016/blob/c7fa308d7bec1c276edaed93905e8605ed199aaf/cyber-security-challenge-belgium-2016-qualifiers/Mobile%20Security/Dexter/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
