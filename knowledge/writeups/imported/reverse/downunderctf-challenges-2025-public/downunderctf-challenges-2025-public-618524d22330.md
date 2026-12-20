# swiftpasswordmanager crackme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4935903945EB577B`
> Repository: downunderctf/Challenges_2025_Public
> Original path: rev/swiftpasswordmanager-crackme/solve/WRITEUP.md
> Source: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/rev/swiftpasswordmanager-crackme/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Challenges 2025 Public
**Difficulty:** 

## Description

Looking for usages of Binding.onChange(_:) in the app leads to the follow function which is used to check the password/flag when the password field is updated in an entry: This function implements a series of checks on the characters, mostly based on Swift String methods. e.g. the following checks that the char at index 2 is a C e.g. the following checks that the characters at index 14, 15, and 24 satisfy

## Concept

Looking for usages of Binding.onChange(_:) in the app leads to the follow function which is used to check the password/flag when the password field is updated in an entry: This function implements a series of checks on the characters, mostly based on Swift String methods. e.g. the following checks that the char at index 2 is a C e.g. the following checks that the characters at index 14, 15, and 24 satisfy

## Objective

Reproduce the documented solution for swiftpasswordmanager crackme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** $s20SwiftPasswordManager11ContentViewV4bodyQrvg0A7CrossUI10TupleView3VyAE0E0PAEE5frame8minWidth05idealM003maxM00L6Height0nP00oP09alignmentQrSiSg_ARSdSgA2rsE9AlignmentVtFQOyAE6VStackVyAE0I5View1VyAE06EitherE0VyAGyAiEE10backgroundyQrqd__AeHRd__lFQOyAiEE7paddingyQrARFQOyAE6HStackVyAGyAiEE4fontyQrAE4FontOFQOyAE4TextV_Qo_AE6SpacerVAiEE15foregroundColoryQrAE5ColorVFQOyA9__Qo_GG_Qo__A14_Qo_AiEEA1_yQrARFQOyAWyAE0I5View6VyAWyAE0I5View2VyA15_AiEE12cornerRadiusyQrSiFQOyAE9TextFieldV_Qo_GGA29_AWyA23_yA15_A3_yA23_yA27_AE6ButtonVGGGGA29_AWyA23_yA15_A15_GGAiEEA1_yQrAE4EdgeO3SetV_ARtFQOyA31__Qo_GG_Qo_A11_GAYyAWyAGyA11_A15_A11_GGGGGG_Qo_AE08OptionalE0VyAYyAC12modalOverlay7contentQrxyXE_tAeHRzlFQOy_AYyAC14passwordDialogQrvpQOy_Qo_GQo_GGA55_yAYyACA56_A57_QrxyXE_tAeHRzlFQOy_AYyAC10errorAlertQrvpQOy_Qo_GQo_GGGyXEfU0_A51_yXEfU_A43_yXEfU0_A34_yXEfU1_A32_yXEfU_ySScfU_

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
char __fastcall closure #1 in closure #1 in closure #3 in closure #2 in closure #1 in closure #2 in ContentView.body.getter(
        __int64 *a1,
        _OWORD *a2)
{
  char *v3; // r12
  __int64 v4; // r13
  __int64 v5; // rbx
  Swift::String v6; // rdi
  int v7; // eax
  Swift::String v8; // rdi
  __int64 v9; // rax
  __int64 v10; // rax
  __int64 v11; // rdx
  __int64 v12; // rbx
  char v13; // r14
  __int64 v14; // rax
  __int64 v15; // rax
  __int64 v16; // rdx
  __int64 v17; // rbx
  char v18; // r14
  __int64 v19; // rax
  __int64 v20; // rax
  __int64 v21; // rdx
  __int64 v22; // rbx
  char v23; // r14
  __int64 v24; // rax
  __int64 v25; // rax
  __int64 v26; // rdx
  __int64 v27; // rbx
  char v28; // r14
  __int64 v29; // rdi
  unsigned __int64 v30; // r13
  __int64 v31; // rdx
  __int64 v32; // rbx
  __int64 v33; // rcx
  __int64 v34; // r14
  __int64 v35; // r8
  __int64 v36; // r12
  unsigned __int64 v37; // rax
  char v38; // dl
  __int64 v39; // rbx
  __int64 v40; // rdx
  __int64 v41; // r14
  __int64 v42; // rcx
  __int64 v43; // r13
  __int64 v44; // r8
  __int64 v45; // r15
  __int64 v46; // r12
  void *v47; // rdx
  void *v48; // r13
  __int64 v49; // r14
  __int64 v50; // rdx
  __int64 v51; // rbx
  char v52; // r14
  __int64 v53; // rax
  __int64 v54; // r15
  __int64 v55; // rdx
  __int64 v56; // rax
  __int64 v57; // r14
  __int64 v58; // rdx
  __int64 v59; // r12
  __int64 v60; // rax
  __int64 v61; // rdx
  __int64 v62; // rbx
  __int64 v63; // r14
  __int64 v64; // rax
  Swift::UInt64 v65; // r14
  __int64 v66; // rax
  void *v67; // rdx
  __int64 v68; // rcx
  __int64 v69; // r8
  __int64 v70; // r14
  __int64 v71; // rax
  __int64 v72; // rax
  __int64 v73; // rdx
  __int64 v74; // r14
  __int64 v75; // r14
  __int64 v76; // rax
  __int64 v77; // r12
  __int64 v78; // rdx
  __int64 v79; // rbx
  __int64 v80; // rax
  __int64 v81; // rdx
  char v82; // r14
  __int64 v83; // rax
  __int64 v84; // rax
  __int64 v85; // rdx
  __int16 v86; // bx
  __int64 v87; // rbx
  __int64 v88; // rax
  __int64 v89; // rax
  __int64 v90; // rdx
  __int16 v91; // bx
  bool v92; // cf
  char v93; // bl
  bool v94; // zf
  __int64 v95; // rbx
  __int64 v96; // rax
  __int64 v97; // rax
  __int64 v98; // rdx
  __int16 v99; // bx
  __int64 v100; // r13
  __int64 v101; // rax
  __int64 v102; // rax
  __int64 v103; // rdx
  int v104; // r14d
  __int64 v105; // rbx
  __int64 v106; // rdx
  __int64 v107; // r14
  __int16 v108; // bx
  __int64 v109; // r12
  unsigned __int8 v110; // bl
  __int64 v111; // rax
  __int64 v112; // rdx
  char v113; // r14
  __int64 v114; // r14
  __int64 v115; // rdx
  __int64 v116; // rbx
  char v117; // r14
  __int64 v118; // rsi
  __int64 v119; // r12
  __int64 v120; // rbx
  __int64 v121; // rax
  __int64 v122; // rdx
  char v123; // r14
  __int64 v124; // r14
  __int64 v125; // rbx
  __int64 v126; // rax
  __int64 v127; // rax
  __int64 v128; // rdx
  char v129; // r14
  __int64 v130; // r14
  __int64 v131; // rbx
  __int64 v132; // rax
  __int64 inited; // rax
  __int64 v134; // r15
  __int64 v135; // rbx
  __int64 v136; // rax
  __int64 v137; // r13
  __int64 v138; // rdx
  __int64 v139; // r12
  __int64 v140; // rax
  __int64 v141; // rdx
  __int64 v142; // r14
  __int64 v143; // rax
  __int64 v144; // rdx
  __int64 v145; // rbx
  __int16 v146; // r15
  __int16 v147; // r14
  __int16 v148; // bx
  __int64 v149; // r15
  unsigned __int64 v150; // rbx
  unsigned __int64 v151; // rdx
  unsigned __int64 v152; // r14
  __int64 v153; // rcx
  __int64 v154; // r13
  __int64 v155; // r8
  __int64 v156; // r12
  unsigned __int64 v157; // rax
  char v158; // dl
  void *v159; // rdx
  __int64 v160; // rcx
  __int64 v161; // r8
  __int64 v162; // rbx
  unsigned __int64 v163; // r12
  unsigned __int64 v164; // rdx
  unsigned __int64 v165; // r15
  __int64 v166; // rcx
  __int64 v167; // r13
  __int64 v168; // r8
  __int64 v169; // r14
  unsigned __int64 v170; // rax
  char v171; // dl
  __int64 v172; // rbx
  __int64 v173; // rdx
  __int64 v174; // r14
  __int64 v175; // rcx
  __int64 v176; // r15
  __int64 v177; // r8
  __int64 v178; // r12
  __int64 v179; // r14
  __int64 v180; // r14
  __int64 v181; // rax
  __int64 v182; // rax
  __int64 v183; // rdx
  char v184; // r14
  __int64 v185; // r14
  __int64 v186; // rbx
  __int64 v187; // rax
  __int64 v188; // rax
  __int64 v189; // rdx
  char v190; // r14
  __int64 v191; // r15
  __int64 v192; // r14
  unsigned __int64 v193; // rbx
  unsigned __int64 v194; // rax
  __int64 v195; // rbx
  __int64 v196; // rdx
  __int64 v197; // r14
  __int64 v198; // rcx
  __int64 v199; // r15
  __int64 v200; // r8
  __int64 v201; // r12
  __int64 v202; // r14
  __int64 v203; // rdx
  __int64 v204; // rbx
  __int64 v205; // rax
  __int64 v206; // r15
  unsigned int v207; // ecx
  unsigned int v208; // ecx
  __int64 v209; // rbx
  void *v210; // rdx
  void *v211; // r14
  Swift::String v212; // rdi
  __int64 v213; // rbx
  bool v214; // of
  __int
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
v9 = _sSS5index_8offsetBySS5IndexVAD_SitF(15LL, 2LL, v5, v4);
  v282 = v5;
  v10 = _sSSySJSS5IndexVcig(v9, v5, v4);
  if ( v10 ^ 'C' | v11 ^ 0xE100000000000000LL )
  {
    v13 = _ss27_stringCompareWithSmolCheck__9expectingSbs11_StringGutsV_ADs01_G16ComparisonResultOtF(
            v10,
            v11,
            67LL,
            0xE100000000000000LL,
            0LL);
    LOBYTE(v7) = swift_bridgeObjectRelease();
    v12 = v282;
    if ( (v13 & 1) == 0 )
      return v7;
  }
  else
  {
    swift_bridgeObjectRelease();
    v12 = v282;
  }
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
1*flag14 + 2*flag15 + 3*flag24 == 383
4*flag14 + 5*flag15 + 6*flag24 == 959
9*flag14 + 8*flag15 + 9*flag24 == 1641

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
v136 = _sSS5index_8offsetBySS5IndexVAD_SitF(15LL, 14LL, v285, v288);
  v137 = _sSSySJSS5IndexVcig(v136, v134, v135);
  v139 = v138;
  v140 = _sSS5index_8offsetBySS5IndexVAD_SitF(15LL, 15LL, v134, v135);
  v280 = (void *)_sSSySJSS5IndexVcig(v140, v134, v135);
  v142 = v141;
  v143 = _sSS5index_8offsetBySS5IndexVAD_SitF(15LL, 24LL, v134, v135);
  v281 = _sSSySJSS5IndexVcig(v143, v134, v135);
  v145 = v144;
  v146 = _sSJ10asciiValues5UInt8VSgvg(v137, v139);
  swift_bridgeObjectRelease();
  if ( (v146 & 0x100) != 0 )
    BUG();
  v147 = _sSJ10asciiValues5UInt8VSgvg(v280, v142);
  swift_bridgeObjectRelease();
  if ( (v147 & 0x100) != 0 )
    BUG();
  v148 = _sSJ10asciiValues5UInt8VSgvg(v281, v145);
  swift_bridgeObjectRelease();
  if ( (v148 & 0x100) != 0 )
    BUG();
  if ( (unsigned __int8)v146 + 2 * (unsigned __int8)v147 + 3 * (unsigned __int8)v148 != 383
    || 5 * (unsigned __int8)v147 + 4 * (unsigned __int8)v146 + 6 * (unsigned __int8)v148 != 959
    || 9 * ((unsigned __int8)v146 + (unsigned __int8)v148) + 8 * (unsigned __int8)v147 != 1641 )
  {
    goto LABEL_59;
  }
```

## Source

- Repository: `downunderctf/Challenges_2025_Public`
- Path: `rev/swiftpasswordmanager-crackme/solve/WRITEUP.md`
- Commit: `f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b`
- URL: https://github.com/downunderctf/Challenges_2025_Public/blob/f423ae945ddb8370bbb4ca86c425dd8b9ed6a33b/rev/swiftpasswordmanager-crackme/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
