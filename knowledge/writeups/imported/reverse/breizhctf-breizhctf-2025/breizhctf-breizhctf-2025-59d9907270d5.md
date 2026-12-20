# Finisteg

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0892B2091FF53EE0`
> Repository: BreizhCTF/breizhctf-2025
> Original path: reverse/finisteg/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/finisteg/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `android_reversing`
**Platform:** Breizhctf 2025
**Difficulty:** 

## Description

Public breizhctf 2025 write-up for Finisteg.

## Concept

Public breizhctf 2025 write-up for Finisteg.

## Objective

Reproduce the documented solution for Finisteg and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, jadx, frida

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```java
package com.example.finisteg;

/* loaded from: classes3.dex */
public class MainActivity extends AppCompatActivity {
    /* JADX INFO: Access modifiers changed from: protected */
    @Override // androidx.fragment.app.FragmentActivity, androidx.activity.ComponentActivity, androidx.core.app.ComponentActivity, android.app.Activity
    public void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        Button checkButton = (Button) findViewById(R.id.check_button);
        final EditText flagInput = (EditText) findViewById(R.id.flagInput);
        BitmapFactory.Options o = new BitmapFactory.Options();
        o.inScaled = false;
        final Bitmap bm = BitmapFactory.decodeResource(getResources(), R.drawable.breizhctf_logo, o);
        checkButton.setOnClickListener(new View.OnClickListener() { // from class: com.example.finisteg.MainActivity.1
            @Override // android.view.View.OnClickListener
            public void onClick(View v) {
                String userFlag = flagInput.getText().toString();
                String ex = MainActivity.this.decodeBase64(MainActivity.this.extractTextFromImage(bm));
                Log.d("FLAG", ex + " vs " + userFlag);
                if (ex.equals(userFlag)) {
                    Toast.makeText(MainActivity.this, "Flag Correct!", 1).show();
                } else {
                    Toast.makeText(MainActivity.this, "Flag Incorrect!", 1).show();
                }
            }
        });
    }

    /* JADX INFO: Access modifiers changed from: private */
    public String extractTextFromImage(Bitmap bitmap) {
        int value;
        int i;
        int width = bitmap.getWidth();
        int height = bitmap.getHeight();
        StringBuilder binaryText = new StringBuilder();
        int[] channels = {0, 1, 2};
        for (int y = 0; y > 16;
                } else if (channel == 1) {
                    i = pixel >> 8;
                } else {
                    value = pixel & 255;
                    binaryText.append(value & 1);
                    if (binaryText.length() % 8 != 0 && binaryText.substring(binaryText.length() - 8).equals("00000000")) {
                        return binaryToString(binaryText.substring(0, binaryText.length() - 8));
                    }
                }
                value = i & 255;
                binaryText.append(value & 1);
                if (binaryText.length() % 8 != 0) {
                }
            }
        }
        return "Aucun texte trouvé";
    }
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```java
final Bitmap bm = BitmapFactory.decodeResource(getResources(), R.drawable.breizhctf_logo, o);
...
String ex = MainActivity.this.decodeBase64(MainActivity.this.extractTextFromImage(bm));
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```java
if (ex.equals(userFlag)) {
    Toast.makeText(MainActivity.this, "Flag Correct!", 1).show();
}
```

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `reverse/finisteg/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/reverse/finisteg/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
