# NAGA & PIOWIND 2014 APP应用攻防竞赛第二阶段第一题题解

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-85D8AD2533E4647A`
> Repository: wnagzihxa1n/CTF-Mobile-Tutorial
> Original path: 2014 NAGA&PIOWIND APP应用攻防竞赛/crackme.l1.sign/WriteUp.md
> Source: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2014%20NAGA&PIOWIND%20APP应用攻防竞赛/crackme.l1.sign/WriteUp.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2014 NAGA&PIOWIND APP应用攻防竞赛
**Difficulty:** 

## Description

Public 2014 naga&piowind app应用攻防竞赛 write-up for NAGA & PIOWIND 2014 APP应用攻防竞赛第二阶段第一题题解.

## Concept

Public 2014 naga&piowind app应用攻防竞赛 write-up for NAGA & PIOWIND 2014 APP应用攻防竞赛第二阶段第一题题解.

## Objective

Reproduce the documented solution for NAGA & PIOWIND 2014 APP应用攻防竞赛第二阶段第一题题解 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
protected void onCreate(Bundle arg3) {
    super.onCreate(arg3);
    this.setContentView(2130903040);
    this.txt_name = this.findViewById(2131165184);
    this.txt_passwd = this.findViewById(2131165185);
    this.btn_login = this.findViewById(2131165186);
    this.btn_reset = this.findViewById(2131165187);
    this.txt_result = this.findViewById(2131165188);
    this.btn_login.setOnClickListener(new View$OnClickListener() {
        public void onClick(View arg7) {
            String v0 = MainActivity.this.txt_name.getText().toString();
            String v1 = MainActivity.this.txt_passwd.getText().toString();
            if("".equals(v0)) {
                System.out.println("name is null or \'\'");
                MainActivity.this.txt_result.setText("账户为空");
            }
            else if("".equals(v1)) {
                System.out.println("passwd is null or \'\'");
                MainActivity.this.txt_result.setText("密码为空");
            }
            else {
                System.out.println("name:" + v0);
                System.out.println("passwd:" + v1);
                System.out.println("Please treat me gently, you have to go a long way.");
                MainActivit

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
auto fp, dex_addr, end_addr;  
fp = fopen("E:\\libcrackme.so", "wb");  
for(dex_addr = 0xA35C8000; dex_addr < 0xA3609000; dex_addr++)  
    fputc(Byte(dex_addr), fp);

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
LOAD:00005B50             ; jstring __fastcall Java_com_crackme_MainActivity_crackme(JNIEnv *env, int a2, jstring a3, jstring a4)
LOAD:00005B50             EXPORT Java_com_crackme_MainActivity_crackme
LOAD:00005B50             Java_com_crackme_MainActivity_crackme
LOAD:00005B50 F8 B5       PUSH            {R3-R7,LR}
LOAD:00005B52             ; 7:   v4 = a4;
LOAD:00005B52 1E 1C       MOVS            R6, R3  ; R6 = R3 = password
LOAD:00005B54             ; 9:   v6 = (*env)->GetStringUTFChars(env, a3, 0);
LOAD:00005B54 03 68       LDR             R3, [R0] ; R3 = [R0] = *env
LOAD:00005B56 A9 25 AD 00 MOVS            R5, #0x2A4 ; R5 = 0x2A4
LOAD:00005B5A 5B 59       LDR             R3, [R3,R5] ; R3 = GetStringUTFChars()
LOAD:00005B5C 11 1C       MOVS            R1, R2  ; R1 = R2 = username
LOAD:00005B5E             ; 8:   vEnv = env;
LOAD:00005B5E 00 22       MOVS            R2, #0  ; R2 = 0
LOAD:00005B60 04 1C       MOVS            R4, R0  ; R4 = R0 = env
LOAD:00005B62 98 47       BLX             R3      ; R0 = (*env)->GetStringUTFChars(env, username, 0)
LOAD:00005B64 23 68       LDR             R3, [R4] ; R3 = [R4] = *env
LOAD:00005B66 07 1C       MOVS            R7, R0  ; R7 = R0 = s

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
LOAD:0000536C             ; const JNINativeInterface *__fastcall malloc_Heap(int a1, const char *a2, const char *a3)
LOAD:0000536C             malloc_Heap
LOAD:0000536C
LOAD:0000536C             n= -0x24
LOAD:0000536C             len_UserName= -0x20
LOAD:0000536C             len_Password= -0x1C
LOAD:0000536C
LOAD:0000536C F0 B5       PUSH            {R4-R7,LR}
LOAD:0000536E 85 B0       SUB             SP, SP, #0x14 ; 抬高栈顶
LOAD:00005370             ; 15:   v3 = a3;
LOAD:00005370 16 1C       MOVS            R6, R2  ; R6 = R2 = szPassword
LOAD:00005372             ; 16:   v4 = a1;
LOAD:00005372 04 1C       MOVS            R4, R0  ; R4 = R0 = "Failure"
LOAD:00005374             ; 17:   v5 = a2;
LOAD:00005374 0D 1C       MOVS            R5, R1  ; R5 = R1 = szUserName
LOAD:00005376             ; 18:   result = (const JNINativeInterface *)sub_5328(a1);
LOAD:00005376 FF F7 D7 FF BL              sub_5328 ; R0 = sub_5328(pFailure)

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
LOAD:0000537A             ; 19:   if ( v3 )
LOAD:0000537A 00 2E       CMP             R6, #0  ; if(szPassword == 0)
LOAD:0000537C 2F D0       BEQ             loc_53DE

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
LOAD:0000537E             ; 21:     if ( v5 )
LOAD:0000537E 00 2D       CMP             R5, #0  ; if(szUserName == 0)
LOAD:00005380 2D D0       BEQ             loc_53DE

## Source

- Repository: `wnagzihxa1n/CTF-Mobile-Tutorial`
- Path: `2014 NAGA&PIOWIND APP应用攻防竞赛/crackme.l1.sign/WriteUp.md`
- Commit: `354e2c28876a5b977e7fa497910c1afbf787d988`
- URL: https://github.com/wnagzihxa1n/CTF-Mobile-Tutorial/blob/354e2c28876a5b977e7fa497910c1afbf787d988/2014%20NAGA&PIOWIND%20APP应用攻防竞赛/crackme.l1.sign/WriteUp.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
