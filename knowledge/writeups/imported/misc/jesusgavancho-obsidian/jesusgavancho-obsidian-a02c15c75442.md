# Injured Android solutions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CF544B8E462847DF`
> Repository: jesusgavancho/obsidian
> Original path: labs/mobile/injured.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/injured.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

Using a decompiler of your choice, go ahead and see the Java code of b3nac.injuredandroid.FlagOneLoginActivity: The submit flag function is called when the submit button in the content_flag_one_login.xml is clicked: The condition to start the FlagOneSuccess intent is for the editText2's text to be F1ag_0n3.

## Concept

Using a decompiler of your choice, go ahead and see the Java code of b3nac.injuredandroid.FlagOneLoginActivity: The submit flag function is called when the submit button in the content_flag_one_login.xml is clicked: The condition to start the FlagOneSuccess intent is for the editText2's text to be F1ag_0n3.

## Objective

Reproduce the documented solution for Injured Android solutions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag One - Login
- Flag One - Login (command 2)
- Flag Two - Exported Activity
- Flag Two - Exported Activity (command 2)

## Tools

python, strings, file

## Phases

### flag_recovery: Flag One - Login

Using a decompiler of your choice, go ahead and see the Java code of b3nac.injuredandroid.FlagOneLoginActivity: The submit flag function is called when the submit button in the content_flag_one_login.xml is clicked: The condition to start the FlagOneSuccess intent is for the editText2's text to be F1ag_0n3.

```java
public void submitFlag(View view) {
    if (((EditText) findViewById(R.id.editText2)).getText().toString().equals("F1ag_0n3")) {
        Intent intent = new Intent(this, FlagOneSuccess.class);
        FlagsOverview.flagOneButtonColor = true;
        startActivity(intent);
    }
}
```

### flag_recovery: Flag One - Login (command 2)

Using a decompiler of your choice, go ahead and see the Java code of b3nac.injuredandroid.FlagOneLoginActivity: The submit flag function is called when the submit button in the content_flag_one_login.xml is clicked: The condition to start the FlagOneSuccess intent is for the editText2's text to be F1ag_0n3.

Documented artifact:

### flag_recovery: Flag Two - Exported Activity

The following activity is exported (looking into the manifest): When we look at the Java code, it becomes clear that this is the activity that we need to invoke. We can invoke this activity using am as follows: When we do so, we get the flag S3c0nd_F1ag.

Documented artifact:

**Expected:** adb shell am start -n b3nac.injuredandroid/.b25lActivity

### flag_recovery: Flag Two - Exported Activity (command 2)

The following activity is exported (looking into the manifest): When we look at the Java code, it becomes clear that this is the activity that we need to invoke. We can invoke this activity using am as follows: When we do so, we get the flag S3c0nd_F1ag.

```java
public class b25lActivity extends AppCompatActivity {
    /* access modifiers changed from: protected */
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView((int) R.layout.activity_b25l);
        FlagsOverview.flagTwoButtonColor = true;
    }
}
```

**Expected:** adb shell am start -n b3nac.injuredandroid/.b25lActivity

### flag_recovery: Flag Three - Resources

Similar to the first flag, but this time string isn't embedded in the smali file, rather we have to find it in resources. Go into resources.asrc > res > values > strings.xml: We can then get the points by inserting the flag F1ag_thr33 into the edit text given in the activity.

```java
if (((EditText) findViewById(R.id.editText2)).getText().toString().equals(getString(R.string.cmVzb3VyY2VzX3lv)))
```

### flag_recovery: Flag Three - Resources (command 2)

Similar to the first flag, but this time string isn't embedded in the smali file, rather we have to find it in resources. Go into resources.asrc > res > values > strings.xml: We can then get the points by inserting the flag F1ag_thr33 into the edit text given in the activity.

Documented artifact:
F1ag_thr33

### flag_recovery: Flag Four - Login 2

This time, we need to look into what Decoder.getData() returns: We need to base64 decode the given string: We get the flag as 4_overdone_omelets.

```java
if (((EditText) findViewById(R.id.editText2)).getText().toString().equals(new String(new Decoder().getData())))
```

**Expected:** returns: We need to base64 decode the given string: We get the flag as 4_overdone_omelets.

### flag_recovery: Flag Four - Login 2 (command 2)

This time, we need to look into what Decoder.getData() returns: We need to base64 decode the given string: We get the flag as 4_overdone_omelets.

```java
public class Decoder {
    byte[] data = Base64.decode("NF9vdmVyZG9uZV9vbWVsZXRz", 0);

    public byte[] getData() {
        return this.data;
    }
}
```

**Expected:** returns: We need to base64 decode the given string: We get the flag as 4_overdone_omelets.

### flag_recovery: Flag Five - Exported Broadcast Receiver

The b3nac.injuredandroid.FlagFiveActivity calls the b3nac.injuredandroid.FlagFiveReceiver. Once the receiver is called twice, we get the flag. If you open the activity three times you get the message You are a winner {F1v3!} and the flag is auto submitted to the scoring system.

```java
// -snip-

} else if (i == 2) {
    FlagsOverview.flagFiveButtonColor = true;
    Toast.makeText(context, "You are a winner " + VGV4dEVuY3J5cHRpb25Ud28.decrypt("Zkdlt0WwtLQ="), 1).show();
}

// -snip-
```

### flag_recovery: Flag Six - Login 3

We need to reverse a custom decrypt method implemented in the VGV4dEVuY3J5cHRpb25Ud28 class. But since we already have a pretty good decompiled version of the Java code, we can copy and paste the code to an external file and run the Java code after doing some necessary fixes. This is my code: And to run the code on shell:

```java
public void submitFlag(View view) {
    String post = ((EditText) findViewById(R.id.editText3)).getText().toString();
    VGV4dEVuY3J5cHRpb25Ud28.encrypt("{This_Isn't_Where_I_Parked_My_Car}");
    VGV4dEVuY3J5cHRpb25Ud28.decrypt("k3FElEG9lnoWbOateGhj5pX6QsXRNJKh///8Jxi8KXW7iDpk2xRxhQ==");
    if (post.equals(VGV4dEVuY3J5cHRpb25Ud28.decrypt("k3FElEG9lnoWbOateGhj5pX6QsXRNJKh///8Jxi8KXW7iDpk2xRxhQ=="))) {
        Intent intent = new Intent(this, FlagOneSuccess.class);
        FlagsOverview.flagSixButtonColor = true;
        startActivity(intent);
    }
}
```

### flag_recovery: Flag Six - Login 3 (command 2)

We need to reverse a custom decrypt method implemented in the VGV4dEVuY3J5cHRpb25Ud28 class. But since we already have a pretty good decompiled version of the Java code, we can copy and paste the code to an external file and run the Java code after doing some necessary fixes. This is my code: And to run the code on shell:

```java
import java.io.UnsupportedEncodingException;
import java.security.InvalidKeyException;
import java.security.NoSuchAlgorithmException;
import java.security.spec.InvalidKeySpecException;
import javax.crypto.BadPaddingException;
import javax.crypto.Cipher;
import javax.crypto.IllegalBlockSizeException;
import javax.crypto.NoSuchPaddingException;
import javax.crypto.SecretKey;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.DESKeySpec;
import java.util.Base64;

public class VGV4dEVuY3J5cHRpb25Ud28 {
    private static final byte[] KEY = Hide.getKey();
    
    public static void main(String args[]) {
        decrypt("k3FElEG9lnoWbOateGhj5pX6QsXRNJKh///8Jxi8KXW7iDpk2xRxhQ==");
    }
    
    public static String decrypt(String value) {
        if (isBase64(value)) {
            try {
                SecretKey key = SecretKeyFactory.getInstance("DES").generateSecret(new DESKeySpec(KEY));
                byte[] encrypedPwdBytes = Base64.getDecoder().decode(value);
                Cipher cipher = Cipher.getInstance("DES");
                cipher.init(2, key);
                String decrypedText = new String(cipher.doFinal(encrypedPwdBytes));
                System.out.println("Decrypted: " + value + " -> " + decrypedText);
                return decrypedText;
            } catch (InvalidKeyException | NoSuchAlgorithmException | InvalidKeySpecException | BadPaddingException | IllegalBlockSizeException | NoSuchPaddingException e) {
                e.printStackTrace();
            }
        } else {
            System.out.println("Not a string!");
            return value;
        }
    
    	return null;
    }
    
    public static boolean isBase64(String value) {
        try {
            Base64.getDecoder().decode(value);
            return true;
        } catch (Exception e) {
            return false;
        }
    }
    
class Hide {
    private static byte[] encKey = Base64.getDecoder().decode("Q2FwdHVyM1RoMXM=");
    private static byte[] encKeyTwo = Base64.getDecoder().decode("e0NhcHR1cjNUaDFzVG9vfQ==");
    private static String remoteUrl = "9EEADi^^:?;FC652?5C@:5]7:C632D6:@]4@>^DB=:E6];D@?";

    static byte[] getKey() {
        return encKey;
    }
    
    static byte[] getAnotherKey() {
        return encKeyTwo;
    }
    
    static String getRemoteUrl() {
        return remoteUrl;
    }
}
```

### flag_recovery: Flag Six - Login 3 (command 3)

We need to reverse a custom decrypt method implemented in the VGV4dEVuY3J5cHRpb25Ud28 class. But since we already have a pretty good decompiled version of the Java code, we can copy and paste the code to an external file and run the Java code after doing some necessary fixes. This is my code: And to run the code on shell:

```bash
javac VGV4dEVuY3J5cHRpb25Ud28.java
java VGV4dEVuY3J5cHRpb25Ud28
Decrypted: k3FElEG9lnoWbOateGhj5pX6QsXRNJKh///8Jxi8KXW7iDpk2xRxhQ== -> {This_Isn't_Where_I_Parked_My_Car}
```

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `labs/mobile/injured.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/labs/mobile/injured.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
