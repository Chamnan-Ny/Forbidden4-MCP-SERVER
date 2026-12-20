# h1-702 CTF

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B0B9DE785F93242A`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/h1-702-ctf-2018/voidmercy/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/h1-702-ctf-2018/voidmercy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2018
**Difficulty:** 

## Description

After reading this prompt, we must first address a very important issue. Problem Writer, why on earth did you chop up the flag? I had really hoped that this problem was a simple grep -r "flag" Sadly, life is not so sweet. We were told the flag was "chopped up". In other words, the Problem Writer was trying to cook while being food and sleep deprived, and sucked so hard at it that he/she chopped the flag into many pieces instead of chopping his soylent. Lets employ our newfound knowledge and power to decompile the classes.dex file in the APK and view it in jd-gui. After not having touched Java for quite a while, I took a moment to refresh myself in Java by doing what every programmer does. Taking a look at the classes, there are really only two that look interesting: MainActivity and FourthPart. and I struggled very hard to analyze these two files. It was very difficult indeed. After star

## Concept

After reading this prompt, we must first address a very important issue. Problem Writer, why on earth did you chop up the flag? I had really hoped that this problem was a simple grep -r "flag" Sadly, life is not so sweet. We were told the flag was "chopped up". In other words, the Problem Writer was trying to cook while being food and sleep deprived, and sucked so hard at it that he/she chopped the flag into many pieces instead of chopping his soylent. Lets employ our newfound knowledge and power to decompile the classes.dex file in the APK and view it in jd-gui. After not having touched Java for quite a while, I took a moment to refresh myself in Java by doing what every programmer does. Taking a look at the classes, there are really only two that look interesting: MainActivity and FourthPart. and I struggled very hard to analyze these two files. It was very difficult indeed. After star

## Objective

Reproduce the documented solution for h1-702 CTF and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge 1
- Challenge 1 (command 2)
- Challenge 1 (command 3)
- Challenge 2

## Tools

nmap, netcat, python, gdb, file

## Phases

### analysis: Challenge 1

After reading this prompt, we must first address a very important issue. Problem Writer, why on earth did you chop up the flag? I had really hoped that this problem was a simple grep -r "flag" Sadly, life is not so sweet. We were told the flag was "chopped up". In other words, the Problem Writer was trying to cook while being food and sleep deprived, and sucked so hard at it that he/she chopped the flag into many pieces instead of chopping his soylent. Lets employ our newfound knowledge and powe

```java
package com.hackerone.mobile.challenge1;

import android.os.Bundle;
import android.support.v7.app.AppCompatActivity;
import android.util.Log;
import android.widget.TextView;

public class MainActivity
  extends AppCompatActivity
{
  static
  {
    System.loadLibrary("native-lib");
  }
  
  void doSomething()
  {
    Log.d("Part 1", "The first part of your flag is: \"<REDACTED_FLAG>
  
  protected void onCreate(Bundle paramBundle)
  {
    super.onCreate(paramBundle);
    setContentView(2131296283);
    ((TextView)findViewById(2131165278)).setText("Reverse the apk!");
    doSomething();
  }
  
  public native void oneLastThing();
  
  public native String stringFromJNI();
}
```

**Expected:** Someone chopped up the flag and hide it through out this challenge! Can you find all the parts and put them back together?
...
Fourth part: much_wow
...
This is the second part: "_static_"
...
part 3: analysis_
...
Last part: _and_cool

### analysis: Challenge 1 (command 2)

After reading this prompt, we must first address a very important issue. Problem Writer, why on earth did you chop up the flag? I had really hoped that this problem was a simple grep -r "flag" Sadly, life is not so sweet. We were told the flag was "chopped up". In other words, the Problem Writer was trying to cook while being food and sleep deprived, and sucked so hard at it that he/she chopped the flag into many pieces instead of chopping his soylent. Lets employ our newfound knowledge and powe

```java
package com.hackerone.mobile.challenge1;

public class FourthPart
{
  String eight()
  {
    return "w";
  }
  
  String five()
  {
    return "_";
  }
  
  String four()
  {
    return "h";
  }
  
  String one()
  {
    return "m";
  }
  
  String seven()
  {
    return "o";
  }
  
  String six()
  {
    return "w";
  }
  
  String three()
  {
    return "c";
  }
  
  String two()
  {
    return "u";
  }
}
```

**Expected:** Someone chopped up the flag and hide it through out this challenge! Can you find all the parts and put them back together?
...
Fourth part: much_wow
...
This is the second part: "_static_"
...
part 3: analysis_
...
Last part: _and_cool

### analysis: Challenge 1 (command 3)

After reading this prompt, we must first address a very important issue. Problem Writer, why on earth did you chop up the flag? I had really hoped that this problem was a simple grep -r "flag" Sadly, life is not so sweet. We were told the flag was "chopped up". In other words, the Problem Writer was trying to cook while being food and sleep deprived, and sucked so hard at it that he/she chopped the flag into many pieces instead of chopping his soylent. Lets employ our newfound knowledge and powe

Documented artifact:
The first part of your flag is: "<REDACTED_FLAG>"

**Expected:** Someone chopped up the flag and hide it through out this challenge! Can you find all the parts and put them back together?
...
Fourth part: much_wow
...
This is the second part: "_static_"
...
part 3: analysis_
...
Last part: _and_cool

### analysis: Challenge 2

From this prompt, we can deduce that the problem writer is a sadist who "locks" stuff up in a ~~sex~~ dungeon. Okay, but actually, we can be pretty sure that this is the "reverse the code/key" type of problem. So lets install this APK with my painstakingly installed Android Studio. We can see that the pin is only 6 digits. That's only 10^6 possibilities. I immediately think to myself, that's EASILY brute forcable, and brute force is the method of choice for lazy people like me. First off, we pra

Documented artifact:
06-28 01:58:50.971 3286-3286/com.hackerone.mobile.challenge2 D/PinLock: Pin complete: 696969
06-28 01:58:50.971 3286-3286/com.hackerone.mobile.challenge2 D/TEST: 000000000000000000000000000000007D70E389AC175D277D70E389AC175D27
06-28 01:58:50.972 3286-3286/com.hackerone.mobile.challenge2 I/org.libsodium.jni.NaCl: librarypath=/system/lib64
06-28 01:58:50.974 3286-3286/com.hackerone.mobile.challenge2 D/PROBLEM: Unable to decrypt text

**Expected:** Looks like this app is all locked up. Think you can figure out the combination?
...
public native void resetCoolDown();

### analysis: Challenge 2 (command 2)

From this prompt, we can deduce that the problem writer is a sadist who "locks" stuff up in a ~~sex~~ dungeon. Okay, but actually, we can be pretty sure that this is the "reverse the code/key" type of problem. So lets install this APK with my painstakingly installed Android Studio. We can see that the pin is only 6 digits. That's only 10^6 possibilities. I immediately think to myself, that's EASILY brute forcable, and brute force is the method of choice for lazy people like me. First off, we pra

```java
package com.hackerone.mobile.challenge2;

import android.os.Bundle;
import android.support.v7.app.AppCompatActivity;
import android.util.Log;
import com.andrognito.pinlockview.IndicatorDots;
import com.andrognito.pinlockview.PinLockListener;
import com.andrognito.pinlockview.PinLockView;
import java.nio.charset.StandardCharsets;
import org.libsodium.jni.crypto.SecretBox;
import org.libsodium.jni.encoders.Hex;

public class MainActivity
  extends AppCompatActivity
{
  private static final char[] hexArray = "0123456789ABCDEF".toCharArray();
  String TAG = "PinLock";
  private byte[] cipherText;
  IndicatorDots mIndicatorDots;
  private PinLockListener mPinLockListener = new PinLockListener()
  {
    public void onComplete(String paramAnonymousString)
    {
      Object localObject = MainActivity.this.TAG;
      StringBuilder localStringBuilder = new StringBuilder();
      localStringBuilder.append("Pin complete: ");
      localStringBuilder.append(paramAnonymousString);
      Log.d((String)localObject, localStringBuilder.toString());
      paramAnonymousString = MainActivity.this.getKey(paramAnonymousString);
      Log.d("TEST", MainActivity.bytesToHex(paramAnonymousString));
      paramAnonymousString = new SecretBox(paramAnonymousString);
      localObject = "aabbccddeeffgghhaabbccdd".getBytes();
      try
      {
        localObject = paramAnonymousString.decrypt((byte[])localObject, MainActivity.this.cipherText);
        paramAnonymousString = new java/lang/String;
        paramAnonymousString.((byte[])localObject, StandardCharsets.UTF_8);
        Log.d("DECRYPTED", paramAnonymousString);
      }
      catch (RuntimeException paramAnonymousString)
      {
        Log.d("PROBLEM", "Unable to decrypt text");
        paramAnonymousString.printStackTrace();
      }
    }
    
    public void onEmpty()
    {
      Log.d(MainActivity.this.TAG, "Pin empty");
    }
    
    public void onPinChange(int paramAnonymousInt, String paramAnonymousString)
    {
      String str = MainActivity.this.TAG;
      StringBuilder localStringBuilder = new StringBuilder();
      localStringBuilder.append("Pin changed, new length ");
      localStringBuilder.append(paramAnonymousInt);
      localStringBuilder.append(" with intermediate pin ");
      localStringBuilder.append(paramAnonymousString);
      Log.d(str, localStringBuilder.toString());
    }
  };
  PinLockView mPinLockView;
  
  static
  {
    System.loadLibrary("native-lib");
  }
  
  public static String bytesToHex(byte[] paramArrayOfByte)
  {
    char[] arrayOfChar = new char[paramArrayOfByte.length * 2];
    for (int i = 0; i >> 4)]);
      arrayOfChar[(k + 1)] = ((char)hexArray[(j & 0xF)]);
    }
    return new String(arrayOfChar);
  }
  
  public native byte[] getKey(String paramString);
  
  protected void onCreate(Bundle paramBundle)
  {
    super.onCreate(paramBundle);
    setContentView(2131296283);
    this.cipherText = new Hex().decode("9646D13EC8F8617D1CEA1CF4334940824C700ADF6A7A3236163CA2C9604B9BE4BDE770AD698C02070F571A0B612BBD3572D81F99");
    this.mPinLockView = ((PinLockView)findViewById(2131165263));
    this.mPinLockView.setPinLockListener(this.mPinLockListener);
    this.mIndicatorDots = ((IndicatorDots)findViewById(2131165241));
    this.mPinLockView.attachIndicatorDots(this.mIndicatorDots);
  }
  
  public native void resetCoolDown();
}
```

**Expected:** Looks like this app is all locked up. Think you can figure out the combination?
...
public native void resetCoolDown();

### analysis: Challenge 2 (command 3)

From this prompt, we can deduce that the problem writer is a sadist who "locks" stuff up in a ~~sex~~ dungeon. Okay, but actually, we can be pretty sure that this is the "reverse the code/key" type of problem. So lets install this APK with my painstakingly installed Android Studio. We can see that the pin is only 6 digits. That's only 10^6 possibilities. I immediately think to myself, that's EASILY brute forcable, and brute force is the method of choice for lazy people like me. First off, we pra

Documented artifact:
localObject = "aabbccddeeffgghhaabbccdd".getBytes();
      try
      {
        localObject = paramAnonymousString.decrypt((byte[])localObject, MainActivity.this.cipherText);
        paramAnonymousString = new java/lang/String;
        paramAnonymousString.((byte[])localObject, StandardCharsets.UTF_8);
        Log.d("DECRYPTED", paramAnonymousString);
      }
      catch (RuntimeException paramAnonymousString)
      {
        Log.d("PROBLEM", "Unable to decrypt text");
        paramAnonymousString.printStackTrace();
      }
//ciphertext:
this.cipherText = new Hex().decode("9646D13EC8F8617D1CEA1CF4334940824C700ADF6A7A3236163CA2C9604B9BE4BDE770AD698C02070F571A0B612BBD3572D81F99");

**Expected:** Looks like this app is all locked up. Think you can figure out the combination?
...
public native void resetCoolDown();

### analysis: Challenge 3

Honestly, who in the world loses an APK file, but instead finds whatever the heck a .odex and .oat file is? Lets turn to our best friend... Google! This link tells us that we can decompile these files! Decompiled files for defiled people like me? Perfect. Using the info from that link and the dex2jar tool, I converted that garbage into a .jar file and threw it into jd-gui. Here is the code for you lazy people who don't want to decompile it (aka all of you). Using every ounce of thinking power I

```java
package com.hackerone.mobile.challenge3;

import android.os.Bundle;
import android.support.v7.app.AppCompatActivity;
import android.text.Editable;
import android.text.TextWatcher;
import android.widget.EditText;
import android.widget.TextView;

public class MainActivity
  extends AppCompatActivity
{
  private static char[] key;
  private EditText editText;
  
  static
  {
    char[] arrayOfChar = new char[13];
    arrayOfChar[0] = 0x74;
    arrayOfChar[1] = 0x68;
    arrayOfChar[2] = 0x69;
    arrayOfChar[3] = 0x73;
    arrayOfChar[4] = 0x5f;
    arrayOfChar[5] = 0x69;
    arrayOfChar[6] = 0x73;
    arrayOfChar[7] = 0x5f;
    arrayOfChar[8] = 0x61;
    arrayOfChar[9] = 0x5f;
    arrayOfChar[10] = 0x6b;
    arrayOfChar[11] = 0x33;
    arrayOfChar[12] = 0x79;
    key = arrayOfChar;
  }
  
  public static boolean checkFlag(String paramString)
  {
    if (paramString.length() == 0) {
      return false;
    }
    if ((paramString.length() > "<REDACTED_FLAG>".length()) && (!paramString.substring(0, "<REDACTED_FLAG>".length()).equals("<REDACTED_FLAG>"))) {
      return false;
    }
    if (paramString.charAt(paramString.length() - 1) != '}') {
      return false;
    }
    Object localObject = hexStringToByteArray(new StringBuilder("kO13t41Oc1b2z4F5F1b2BO33c2d1c61OzOdOtO").reverse().toString().replace("O", "0").replace("t", "7").replace("B", "8").replace("z", "a").replace("F", "f").replace("k", "e"));
    localObject = encryptDecrypt(key, (byte[])localObject);
    return (paramString.length() <= paramString.length()) || (paramString.substring("<REDACTED_FLAG>
  
  private static String encryptDecrypt(char[] paramArrayOfChar, byte[] paramArrayOfByte)
  {
    StringBuilder localStringBuilder = new StringBuilder();
    for (int i = 0; i < paramArrayOfByte.length; i++) {
      localStringBuilder.append((char)(paramArrayOfByte[i] ^ paramArrayOfChar[(i % paramArrayOfChar.length)]));
    }
    return localStringBuilder.toString();
  }
  
  public static byte[] hexStringToByteArray(String paramString)
  {
    int i = paramString.length();
    byte[] arrayOfByte = new byte[i / 2];
    for (int j = 0; j < i; j += 2) {
      arrayOfByte[(j / 2)] = ((byte)(byte)((Character.digit(paramString.charAt(j), 16) << 4) + Character.digit(paramString.charAt(j + 1), 16)));
    }
    return arrayOfByte;
  }
  
  protected void onCreate(final Bundle paramBundle)
  {
    super.onCreate(paramBundle);
    setContentView(2131296283);
    paramBundle = (EditText)findViewById(2131165236);
    paramBundle.addTextChangedListener(new TextWatcher()
    {
      public void afterTextChanged(Editable paramAnonymousEditable) {}
      
      public void beforeTextChanged(CharSequence paramAnonymousCharSequence, int paramAnonymousInt1, int paramAnonymousInt2, int paramAnonymousInt3) {}
      
      public void onTextChanged(CharSequence paramAnonymousCharSequence, int paramAnonymousInt1, int paramAnonymousInt2, int paramAnonymousInt3)
      {
        MainActivity.checkFlag(paramBundle.getText().toString());
      }
    });
  }
}
```

**Expected:** We could not find the original apk, but we got this. Can you make sense of it?
...
secr3t_littl3_th4ng

### analysis: Challenge 3 (command 2)

Honestly, who in the world loses an APK file, but instead finds whatever the heck a .odex and .oat file is? Lets turn to our best friend... Google! This link tells us that we can decompile these files! Decompiled files for defiled people like me? Perfect. Using the info from that link and the dex2jar tool, I converted that garbage into a .jar file and threw it into jd-gui. Here is the code for you lazy people who don't want to decompile it (aka all of you). Using every ounce of thinking power I

Documented artifact:
return (paramString.length() <= paramString.length()) || (paramString.substring("<REDACTED_FLAG>".length(), paramString.length() - 1).equals(localObject));

**Expected:** We could not find the original apk, but we got this. Can you make sense of it?
...
secr3t_littl3_th4ng

### analysis: Challenge 3 (command 3)

Honestly, who in the world loses an APK file, but instead finds whatever the heck a .odex and .oat file is? Lets turn to our best friend... Google! This link tells us that we can decompile these files! Decompiled files for defiled people like me? Perfect. Using the info from that link and the dex2jar tool, I converted that garbage into a .jar file and threw it into jd-gui. Here is the code for you lazy people who don't want to decompile it (aka all of you). Using every ounce of thinking power I

Documented artifact:
Object localObject = hexStringToByteArray(new StringBuilder("kO13t41Oc1b2z4F5F1b2BO33c2d1c61OzOdOtO").reverse().toString().replace("O", "0").replace("t", "7").replace("B", "8").replace("z", "a").replace("F", "f").replace("k", "e"));
    localObject = encryptDecrypt(key, (byte[])localObject);

**Expected:** We could not find the original apk, but we got this. Can you make sense of it?
...
secr3t_littl3_th4ng

### analysis: Challenge 4

Wow, what a lame and boring challenge prompt. Learn from the other problems will ya? Seems like we will have to make the program read the flag in /data/local/tmp/challenge4 and exfiltrate it. Lets run the app first and see what it does. Here is what it looks like: Whoops, just kidding. I played that a little too much hehe. Here is what you start with: We are the red square and are trying to get to the green square (exit). We can swipe to move. After each maze solved, the maze gets harder. Okay n

```java
public class MazeMover
{
  public static void onReceive(Context paramContext, Intent paramIntent)
  {
    if (MainActivity.getMazeView() == null)
    {
      Log.i("MazeMover", "Not currently trying to solve the maze");
      return;
    }
    GameManager localGameManager = MainActivity.getMazeView().getGameManager();
    Object localObject = paramIntent.getExtras();
    if (localObject != null) {
      if (paramIntent.hasExtra("get_maze"))
      {
        localObject = new Intent();
        ((Intent)localObject).putExtra("walls", localGameManager.getMaze().getWalls());
        paramIntent = new ArrayList();
        paramIntent.add(Integer.valueOf(localGameManager.getPlayer().getX()));
        paramIntent.add(Integer.valueOf(localGameManager.getPlayer().getY()));
        paramIntent.add(Integer.valueOf(localGameManager.getExit().getX()));
        paramIntent.add(Integer.valueOf(localGameManager.getExit().getY()));
        ((Intent)localObject).putExtra("positions", paramIntent);
        ((Intent)localObject).setAction("com.hackerone.mobile.challenge4.broadcast.MAZE_MOVER");
        paramContext.sendBroadcast((Intent)localObject);
      }
      else if (paramIntent.hasExtra("move"))
      {
        int i = ((Bundle)localObject).getChar("move");
        int j = -1;
        int k = 0;
        int m = k;
        switch (i)
        {
        case 105: 
        default: 
          j = 0;
          m = k;
          break;
        case 108: 
          j = 0;
          m = 1;
          break;
        case 106: 
          j = 1;
          m = k;
          break;
        case 104: 
          m = -1;
          j = 0;
        }
        localObject = new Point(m, j);
        paramIntent = new Intent();
        if (localGameManager.movePlayer((Point)localObject)) {
          paramIntent.putExtra("move_result", "good");
        } else {
          paramIntent.putExtra("move_result", "bad");
        }
        paramIntent.setAction("com.hackerone.mobile.challenge4.broadcast.MAZE_MOVER");
        paramContext.sendBroadcast(paramIntent);
      }
      else if (paramIntent.hasExtra("cereal"))
      {
        ((GameState)paramIntent.getSerializableExtra("cereal")).initialize(paramContext);
      }
    }
  }
}
```

**Expected:** To solve this, you need to write your exploit as an APK.

### analysis: Challenge 4 (command 2)

Wow, what a lame and boring challenge prompt. Learn from the other problems will ya? Seems like we will have to make the program read the flag in /data/local/tmp/challenge4 and exfiltrate it. Lets run the app first and see what it does. Here is what it looks like: Whoops, just kidding. I played that a little too much hehe. Here is what you start with: We are the red square and are trying to get to the green square (exit). We can swipe to move. After each maze solved, the maze gets harder. Okay n

```java
registerReceiver(new BroadcastReceiver()new IntentFilter
{
  public void onReceive(Context paramAnonymousContext, Intent paramAnonymousIntent)
  {
    MazeMover.onReceive(paramAnonymousContext, paramAnonymousIntent);
  }
}, new IntentFilter("com.hackerone.mobile.challenge4.broadcast.MAZE_MOVER"));
```

**Expected:** To solve this, you need to write your exploit as an APK.

### analysis: Challenge 4 (command 3)

Wow, what a lame and boring challenge prompt. Learn from the other problems will ya? Seems like we will have to make the program read the flag in /data/local/tmp/challenge4 and exfiltrate it. Lets run the app first and see what it does. Here is what it looks like: Whoops, just kidding. I played that a little too much hehe. Here is what you start with: We are the red square and are trying to get to the green square (exit). We can swipe to move. After each maze solved, the maze gets harder. Okay n

```java
((GameState)paramIntent.getSerializableExtra("cereal")).initialize(paramContext);
```

**Expected:** To solve this, you need to write your exploit as an APK.

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/h1-702-ctf-2018/voidmercy/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/h1-702-ctf-2018/voidmercy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
