# PricelessL3ak mobile challenge - L3akCTF 2025

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B1043443F1CA18C7`
> Repository: L3AK-TEAM/L3akCTF-2025-public
> Original path: mobile/PricelessL3ak/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/mobile/PricelessL3ak/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** L 3 AkCTF 2025 Public
**Difficulty:** 

## Description

This challenge involves identifying a lifecycle intent vulnerability. The flags from the lifecycle intent serve as the decryption key for a file containing VM instructions. These instructions are executed in the background using IPC parcel communication.

## Concept

This challenge involves identifying a lifecycle intent vulnerability. The flags from the lifecycle intent serve as the decryption key for a file containing VM instructions. These instructions are executed in the background using IPC parcel communication.

## Objective

Reproduce the documented solution for PricelessL3ak mobile challenge - L3akCTF 2025 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analyzing the source code
- Analyzing the source code (command 2)
- Analyzing the source code (command 3)
- Exploiting the lifecycle intent

## Tools

python, file, radare2, jadx, z3

## Phases

### exploitation: Analyzing the source code

When examining the challenge, we're provided with an Android APK that can be decompiled using tools like JADX. The code appears to be obfuscated with ProGuard, as evidenced by the shortened class names and restructured packages. Looking at the MainActivity, we can see that it takes user input, calculates the SHA256 hash of that input, and compares it with a hardcoded hash. Strange, right? Let's go back and analyze the AndroidManifest.xml file to check for any exported components: From this, we c

```java
private void checkFlag(String str) {
        String calculateSHA256 = calculateSHA256(str);
        if (calculateSHA256 == null || !calculateSHA256.equals(TARGET_HASH)) {
            this.resultText.setText("Wrong!");
            this.resultText.setTextColor(getColor(R.color.holo_red_dark));
        } else {
            this.resultText.setText("Correct!");
            this.resultText.setTextColor(getColor(R.color.holo_green_dark));
        }
    }
```

### exploitation: Analyzing the source code (command 2)

When examining the challenge, we're provided with an Android APK that can be decompiled using tools like JADX. The code appears to be obfuscated with ProGuard, as evidenced by the shortened class names and restructured packages. Looking at the MainActivity, we can see that it takes user input, calculates the SHA256 hash of that input, and compares it with a hardcoded hash. Strange, right? Let's go back and analyze the AndroidManifest.xml file to check for any exported components: From this, we c

### exploitation: Analyzing the source code (command 3)

When examining the challenge, we're provided with an Android APK that can be decompiled using tools like JADX. The code appears to be obfuscated with ProGuard, as evidenced by the shortened class names and restructured packages. Looking at the MainActivity, we can see that it takes user input, calculates the SHA256 hash of that input, and compares it with a hardcoded hash. Strange, right? Let's go back and analyze the AndroidManifest.xml file to check for any exported components: From this, we c

```java
public class h1832fla12 extends Activity {

    public static final 
    int f1490b = 0;
    public h f1491a;
    
    @Override 
    public final void onCreate(Bundle bundle) {
        super.onCreate(bundle);
        h hVar = new h();
        hVar.f360a = this;
        c cVar = new c();
        cVar.f5a = this;
        hVar.f361b = cVar;
        this.f1491a = hVar;
        if (!"BINGO".equals(getIntent().getAction())) {
            finish();
            return;
        }
        h hVar2 = this.f1491a;
        h1832fla12 h1832fla12Var = (h1832fla12) hVar2.f360a;
        try {
            InputStream open = h1832fla12Var.getAssets().open("data.enc");
            byte[] bArr = new byte[open.available()];
            hVar2.f362c = bArr;
            open.read(bArr);
            open.close();
        } catch (Exception unused) {
            h1832fla12Var.finish();
        }
    }

    @Override 
    public final void onNewIntent(Intent intent) {
        String stringExtra;
        super.onNewIntent(intent);
        setIntent(intent);
        if ("BANGO".equals(intent.getAction())) {
            h hVar = this.f1491a;
            if (((byte[]) hVar.f362c) == null || intent.getFlags() == 0 || (stringExtra = intent.getStringExtra("f")) == null) {
                return;
            }
            int flags = intent.getFlags();
            byte[] bArr = (byte[]) hVar.f362c;
            C0003d c0003d = new C0003d(9, hVar);
            c cVar = (c) hVar.f361b;
            cVar.getClass();
            try {
                cVar.h(c0003d, stringExtra, c.j(c.g(bArr, flags)));
            } catch (Exception e2) {
                c0003d.v(" " + e2.getMessage());
            }
        }
    }
}
```

### exploitation: Exploiting the lifecycle intent

Here's the code to exploit the lifecycle intent vulnerability: after building and running the app, clicking the button successfully exploits the lifecycle intent vulnerability. We receive a popup message indicating "failed," which suggests there's an additional flag validation process occurring. We'll now proceed to decrypt the file and analyze what operations are being performed. First, the method processes the encrypted data using two parameters: the encrypted data itself and the intent flags.

```java
@Override
    public void onClick(View v) {
        String f = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaa";

        Intent openIntent = new Intent();
        openIntent.setComponent(new ComponentName("ctf.l3akctf.pricelessl3ak", "ctf.l3akctf.pricelessl3ak.h1832fla12"));
        openIntent.setAction("BINGO");
        openIntent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        startActivity(openIntent);

        Intent reopenIntent = new Intent();
        reopenIntent.setComponent(new ComponentName("ctf.l3akctf.pricelessl3ak", "ctf.l3akctf.pricelessl3ak.h1832fla12"));
        reopenIntent.setAction("BANGO");
        reopenIntent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        reopenIntent.addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP);
        reopenIntent.putExtra("f", f);

        new Handler().postDelayed(() -> {
            startActivity(reopenIntent);
        }, 1000);
    }
```

### exploitation: Exploiting the lifecycle intent (command 2)

Here's the code to exploit the lifecycle intent vulnerability: after building and running the app, clicking the button successfully exploits the lifecycle intent vulnerability. We receive a popup message indicating "failed," which suggests there's an additional flag validation process occurring. We'll now proceed to decrypt the file and analyze what operations are being performed. First, the method processes the encrypted data using two parameters: the encrypted data itself and the intent flags.

```java
reopenIntent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
reopenIntent.addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP);
```

### exploitation: Exploiting the lifecycle intent (command 3)

Here's the code to exploit the lifecycle intent vulnerability: after building and running the app, clicking the button successfully exploits the lifecycle intent vulnerability. We receive a popup message indicating "failed," which suggests there's an additional flag validation process occurring. We'll now proceed to decrypt the file and analyze what operations are being performed. First, the method processes the encrypted data using two parameters: the encrypted data itself and the intent flags.

```java
private static final long SEED = 0x30000000L;

public static byte[] decrypt(byte[] data) {
    byte[] result = data.clone();

    for (int i = result.length - 1; i >= 1; i--) {
        result[i] ^= result[i-1];
    }

    for (int i = 0; i > ((i % 4) * 8)) & 0xFF);
        result[i] ^= keyByte;
    }
    
    return result;
}
```

### exploitation: IPC Parcel Communication

The next step involves understanding how the decrypted data is processed using Android's Parcel mechanism. The c.j method is responsible for parsing the decrypted bytes into a structured format: This method parses the decrypted data by: 1 - Creating a ByteBuffer with little-endian byte order 2 - Reading chunks of 7 bytes at a time (3 bytes + 1 integer = 7 bytes total) 3 - Creating v27a8612b objects from each 7-byte chunk 4 - Returning an ArrayList of these parsed objects The v27a8612b class is a

```java
public static ArrayList j(byte[] bArr) {
    ArrayList arrayList = new ArrayList();
    ByteBuffer wrap = ByteBuffer.wrap(bArr);
    wrap.order(ByteOrder.LITTLE_ENDIAN);
    while (wrap.remaining() >= 7) {
        arrayList.add(new v27a8612b(wrap.get() & 255, wrap.get() & 255, wrap.get() & 255, wrap.getInt()));
    }
    if (arrayList.isEmpty()) {
        throw new Exception("?");
    }
    return arrayList;
}
```

### exploitation: IPC Parcel Communication (command 2)

The next step involves understanding how the decrypted data is processed using Android's Parcel mechanism. The c.j method is responsible for parsing the decrypted bytes into a structured format: This method parses the decrypted data by: 1 - Creating a ByteBuffer with little-endian byte order 2 - Reading chunks of 7 bytes at a time (3 bytes + 1 integer = 7 bytes total) 3 - Creating v27a8612b objects from each 7-byte chunk 4 - Returning an ArrayList of these parsed objects The v27a8612b class is a

```java
public class v27a8612b implements Parcelable {
    public final int f1498a; 
    public final int f1499b;  
    public final int f1500c; 
    public final int f1501d; 
    

    public v27a8612b(int i2, int i3, int i4, int i5) {
        this.f1498a = i2;
        this.f1499b = i3;
        this.f1500c = i4;
        this.f1501d = i5;
    }
    
    @Override
    public void writeToParcel(Parcel parcel, int i2) {
        parcel.writeInt(this.f1498a);
        parcel.writeInt(this.f1499b);
        parcel.writeInt(this.f1500c);
        parcel.writeInt(this.f1501d);
    }
}
```

### exploitation: IPC Parcel Communication (command 3)

The next step involves understanding how the decrypted data is processed using Android's Parcel mechanism. The c.j method is responsible for parsing the decrypted bytes into a structured format: This method parses the decrypted data by: 1 - Creating a ByteBuffer with little-endian byte order 2 - Reading chunks of 7 bytes at a time (3 bytes + 1 integer = 7 bytes total) 3 - Creating v27a8612b objects from each 7-byte chunk 4 - Returning an ArrayList of these parsed objects The v27a8612b class is a

```java
public void h(C0003d c0003d, String str, ArrayList arrayList) {
    try {
        if (((X.c) this.f6b) == null) {
            h1832fla12 h1832fla12Var = (h1832fla12) this.f5a;
            X.c cVar = new X.c();
            cVar.f353c = false;
            cVar.f352b = h1832fla12Var.getApplicationContext();
            this.f6b = cVar;
            cVar.b();
        }
        ((X.c) this.f6b).a(new C0003d(8, c0003d), str, arrayList);
    } catch (Exception e2) {
        c0003d.v("Error: " + e2.getMessage());
    }
}
```

### analysis: Reversing the VM

Looking at this VM structure, we can now rewrite our disassembler to properly analyze the bytecode: Analyzing the disassembly, we can see the first phase implements ASCII validation and normalization: This pattern repeats until address 269, processing all 30 bytes (the flag length). Each character is: Loaded from the flag string Validated to be in the printable ASCII range (0x20-0x7E) Normalized by subtracting 0x20 if valid, or set to 0x1F if invalid Stored at memory addresses 0x1000-0x101D The

```python
OPCODE_MAP = {
    0x30: "LOAD", 0x31: "STORE", 0x32: "LOAD_CHAR", 0x33: "MOVE",
    0x10: "ADD",  0x11: "SUB",   0x12: "MUL",       0x14: "MOD",
    0x20: "AND",  0x21: "OR",    0x22: "XOR",       0x23: "NOT",
    0x26: "ROL",  0x27: "ROR",   0x28: "CMP",
    0x40: "JMP",  0x41: "JZ",    0x42: "JNZ",       0x43: "JL",
    0x44: "JG",   0x45: "JLE",   0x46: "JGE",       0x4B: "NOP",
    0x70: "HALT", 0x71: "PRINT",
}
def load_instructions(path):
    ext = os.path.splitext(path)[1].lower()
    data = open(path,'rb').read()
    insts=[]; off=0
    while off+7 < len(data):
        opc,r1,r2,imm = struct.unpack_from('<BBBI', data, off)
        name = OPCODE_MAP.get(opc)
        if not name: raise ValueError(f"Unknown opcode <REDACTED_FLAG>")
        insts.append({'op_name':name,'reg1':r1,'reg2':r2,'immediate':imm})
        off += 7
    return insts

def disassemble(insts):
    for idx, inst in enumerate(insts):
        addr = idx
        op = inst['op_name']
        r1 = inst['reg1']
        r2 = inst['reg2']
        imm = inst['immediate']
        if op in ("JMP","JZ","JNZ","JL","JG","JLE","JGE"): 
            operand = str(imm)
        else:
            operand = f"r{r2}" if r2 else str(imm)
        print(f"{addr}: {op} r{r1}, {operand}")
        
insts = load_instructions("data.dec")
disassemble(insts)
```

### analysis: Reversing the VM (command 2)

Looking at this VM structure, we can now rewrite our disassembler to properly analyze the bytecode: Analyzing the disassembly, we can see the first phase implements ASCII validation and normalization: This pattern repeats until address 269, processing all 30 bytes (the flag length). Each character is: Loaded from the flag string Validated to be in the printable ASCII range (0x20-0x7E) Normalized by subtracting 0x20 if valid, or set to 0x1F if invalid Stored at memory addresses 0x1000-0x101D The

Documented artifact:
1: CMP r0, 32
2: JL r0, 7
3: CMP r0, 126
4: JG r0, 7
5: SUB r0, 32
6: JMP r0, 8
7: LOAD r0, 31
8: STORE r0, 4096
9: LOAD_CHAR r0, 1
10: CMP r0, 32
11: JL r0, 16
12: CMP r0, 126
13: JG r0, 16
14: SUB r0, 32
15: JMP r0, 17
16: LOAD r0, 31
17: STORE r0, 4097
18: LOAD_CHAR r0, 2
19: CMP r0, 32
20: JL r0, 25
21: CMP r0, 126
22: JG r0, 25
23: SUB r0, 32
24: JMP r0, 26
25: LOAD r0, 31
26: STORE r0, 4098
...

### analysis: Reversing the VM (command 3)

Looking at this VM structure, we can now rewrite our disassembler to properly analyze the bytecode: Analyzing the disassembly, we can see the first phase implements ASCII validation and normalization: This pattern repeats until address 269, processing all 30 bytes (the flag length). Each character is: Loaded from the flag string Validated to be in the printable ASCII range (0x20-0x7E) Normalized by subtracting 0x20 if valid, or set to 0x1F if invalid Stored at memory addresses 0x1000-0x101D The

```python
norm = []
for i, c in enumerate(flag):
    v = ord(c)
    if v  0x7E:
        norm.append(0x1F)  character marker
    else:
        norm.append((v - 0x20) & 0xFF)
```

## Source

- Repository: `L3AK-TEAM/L3akCTF-2025-public`
- Path: `mobile/PricelessL3ak/solution/README.md`
- Commit: `74f9e7c5868af009e76839ef874aa7746c4d145d`
- URL: https://github.com/L3AK-TEAM/L3akCTF-2025-public/blob/74f9e7c5868af009e76839ef874aa7746c4d145d/mobile/PricelessL3ak/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
