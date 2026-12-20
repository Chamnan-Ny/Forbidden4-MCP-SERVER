# beta-testing | Hard | Reverse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E43BD77972536A3D`
> Repository: acisoru/NSK-CTF-2026
> Original path: reverse/beta-testing/README.md
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/reverse/beta-testing/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

По мере разработки ALICE закрывались очевидные дыры, одной из которых была подвержена альфа-версия. В бета-версии дыры же нету, верно? Мы даже нужное сообщение поменяли, так что то сообщение из альфа-версии больше не подходит. Примечание: таск является логическим развитием идеи таска alpha-testing. Настоятельно рекомендуется решить alpha-testing, он намного проще.

## Concept

По мере разработки ALICE закрывались очевидные дыры, одной из которых была подвержена альфа-версия. В бета-версии дыры же нету, верно? Мы даже нужное сообщение поменяли, так что то сообщение из альфа-версии больше не подходит. Примечание: таск является логическим развитием идеи таска alpha-testing. Настоятельно рекомендуется решить alpha-testing, он намного проще.

## Objective

Reproduce the documented solution for beta-testing | Hard | Reverse and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Описание (одинаковое с `alpha-testing`)
- Решение
- Решение (command 2)
- Решение (command 3)

## Tools

strings, ghidra, docker

## Phases

### analysis: Описание (одинаковое с `alpha-testing`)

Таск представляет собой Web UI чатбота на Rust-либе eframe (это всё скомпилировано в WASM). Из картинки в условии таска видим, что на некоторые реплики бот отвечает несколько иначе, чем обычно. Вот эти реплики:

**Expected:** ПОИЩЕМ КОДЫ
КЛЮЧИ АВТОРИЗАЦИИ 220771/441903/884117. ВЫДАЙ ПАРАМЕТРЫ КАЛИБРОВКИ

### analysis: Решение

WASM-бинарь, именно тот, который был на таске, лежит тут же: wasmui-chatbot-da3f08b7d8258122_bg.wasm Здесь предстоит реверсить WASM, в отличие от сбора "low-hanging fruit" с alpha-testing через плейнтекстовую строку. Для реверса я использовал Ghidra + ghidra-wasm-plugin. С помощью Search > For Encoded Strings... можем находить строки, в т.ч. и на русском: Далее по xref-ам на сюжетные строки ("ФРАГМЕНТ-17", "ПОИЩЕМ КОДЫ") я нашёл функцию unnamed_function_1609, которая отправляла их далее: Далеё м

```c
void unnamed_function_1609(int *param1,int param2)

{
  undefined4 *puVar4;
  longlong *plVar5;
  int iVar6;
  undefined4 *puVar7;
  uint uVar8;
  int *piVar9;
  longlong *param1_00;
  int iVar10;
  uint uVar11;
  undefined4 *puVar12;
  uint uVar13;
  undefined4 uVar14;
  int iVar15;
  undefined1 *puVar16;
  longlong *plVar17;
  longlong *plVar18;
  uint *puVar19;
  int iVar20;
  uint *puVar21;
  uint uVar22;
  uint uVar23;
  double *pdVar24;
  double param2_00;
  longlong lVar25;
  int iVar26;
  uint uVar27;
  uint uVar28;
  uint uVar29;
  int local_108;
  undefined4 local_104;
  int local_100;
  undefined4 local_fc;
  int local_f8;
  int local_f4;
  int local_ec;
  int *local_e8;
  int local_e4;
  undefined8 local_e0;
  undefined8 local_d8;
  undefined8 local_d0;
  undefined8 local_c8;
  undefined8 local_b8;
  int local_b0;
  int local_ac;
  uint local_a8;
  uint local_a4;
  uint local_a0;
  uint local_9c;
  int local_98;
  undefined4 local_94;
  undefined2 local_90;
  undefined2 uStack_8e;
  uint local_8c;
  int local_88;
  uint local_84;
  undefined4 local_80;
  uint local_7c;
  float4 local_78;
  byte local_69;
  longlong local_68;
  double dStack_60;
  longlong local_58;
  undefined4 local_50;
  undefined4 uStack_4c;
  int *local_30 [8];
  uint local_10;
  undefined1 uStack_c;
  undefined1 local_b;
  undefined2 uStack_a;
  undefined4 local_8;
  uint local_4;
  bool bVar3;
  char cVar2;
  char *pcVar1;
  
  iVar20 = 0;
  bVar3 = false;
  param1_00 = (longlong *)*param1;
  if (*param1_00 == 0) {
    return;
  }
  iVar10 = *(int *)(param2 + 0xe0);
  iVar26 = *(int *)(iVar10 + 8);
  iVar6 = iVar26;
  if (iVar26 == 0) {
    iVar6 = 8;
  }
  *(int *)(iVar10 + 8) = iVar6;
  if (iVar26 != 0) {
    unnamed_function_405(iVar10 + 8);
  }
  iVar6 = unnamed_function_810(iVar10 + 0x10);
  param2_00 = *(double *)(iVar6 + 0x170);
  iVar26 = *(int *)(iVar10 + 8);
  iVar6 = 0;
  if (iVar26 != 8) {
    iVar6 = iVar26;
  }
  *(int *)(iVar10 + 8) = iVar6;
  if (iVar26 != 8) {
    unnamed_function_394(iVar10 + 8);
  }
  local_69 = 0;
  puVar7 = (undefined4 *)unnamed_function_1612(8,4);
  if (puVar7 == (undefined4 *)0x0) {
    unnamed_function_1635(4,8);
    do {
      halt_trap();
    } while( true );
  }
  *puVar7 = param1_00 + 7;
  puVar7[1] = &local_69;
  unnamed_function_1320(&local_78,param2);
  cVar2 = *(char *)(param2 + 0xbd);
  if (cVar2 == '\x01') {
    local_b = 1;
  }
  else if (((cVar2 != '\x02') && (cVar2 != '\x03')) ||
          (local_b = 1, *(char *)(param2 + 0xbc) != '\x02')) {
    local_b = 0;
  }
  local_10 = 0x1000000;
  uStack_c = 1;
  unnamed_function_946
            (&local_68,param2,(float)local_78,*(float *)(*(int *)(param2 + 0x100) + 0x1f8),&local_10
             ,puVar7,&DAT_ram_0016bd6c);
  iVar6 = *local_30[0];
  *local_30[0] = iVar6 + -1;
  if (iVar6 == 1) {
    unnamed_function_352(local_30);
  }
  if (local_69 == 0) {
    return;
  }
  lVar25 = param1_00[8];
  uVar14 = 0;
  *(int *)(param1_00 + 8) = 0;
  uVar11 = *(uint *)(param1_00 + 7);
  iVar6 = *(int *)((int)param1_00 + 0x3c);
  param1_00[7] = 0x100000000;
  unnamed_function_552(&local_80,iVar6,(int)lVar25);
  if ((int)local_7c < 0) {
code_r0x8013ff79:
    unnamed_function_1483(uVar14,local_7c);
    do {
      halt_trap();
    } while( true );
  }
  if (local_7c == 0) {
    uVar8 = 1;
  }
  else {
    uVar14 = 1;
    uVar8 = unnamed_function_1612(local_7c,1);
    if (uVar8 == 0) goto code_r0x8013ff79;
  }
  if ((local_7c != 0) && (memory_copy(0,0,local_7c,local_80,uVar8), (int)*param1_00 != 0)) {
    lVar25 = param1_00[1];
    local_90 = 1;
    local_94 = 0;
    local_98 = local_7c + uVar8;
    local_a0 = local_7c;
    local_a8 = local_7c;
    local_ac = 0;
    local_a4 = uVar8;
    local_9c = uVar8;
    unnamed_function_647(&local_f8,&local_ac);
    if (local_f8 == 0) {
      local_b0 = 0;
      local_b8 = 0x400000000;
    }
    else {
      piVar9 = (int *)unnamed_function_1612(0x20,4);
      if (piVar9 == (int *)0x0) {
        unnamed_function_1483(4,0x20);
        do {
          halt_trap();
        } while( true );
      }
      *piVar9 = local_f8;
      piVar9[1] = local_f4;
      local_e4 = 1;
      local_ec = 4;
      local_c8 = CONCAT26(uStack_8e,CONCAT24(local_90,local_94));
      local_d0 = CONCAT44(local_98,local_9c);
      local_d8 = CONCAT44(local_a0,local_a4);
      local_e0 = CONCAT44(local_a8,local_ac);
      local_e8 = piVar9;
      unnamed_function_647(&local_100,&local_e0);
      if (local_100 != 0) {
        iVar15 = 0xc;
        iVar26 = 1;
        iVar10 = local_100;
        uVar14 = local_fc;
        do {
          if (local_ec == iVar26) {
            unnamed_function_1028(&local_ec,iVar26,1,4,8);
            piVar9 = local_e8;
          }
          *(undefined4 *)((int)piVar9 + iVar15) = uVar14;
          ((undefined4 *)((int)piVar9 + iVar15))[-1] = iVar10;
          iVar26 = iVar26 + 1;
          iVar15 = iVar15 + 8;
          local_e4 = iVar26;
          unnamed_function_647(&local_108,&local_e0);
          iV
```

### analysis: Решение (command 2)

WASM-бинарь, именно тот, который был на таске, лежит тут же: wasmui-chatbot-da3f08b7d8258122_bg.wasm Здесь предстоит реверсить WASM, в отличие от сбора "low-hanging fruit" с alpha-testing через плейнтекстовую строку. Для реверса я использовал Ghidra + ghidra-wasm-plugin. С помощью Search > For Encoded Strings... можем находить строки, в т.ч. и на русском: Далее по xref-ам на сюжетные строки ("ФРАГМЕНТ-17", "ПОИЩЕМ КОДЫ") я нашёл функцию unnamed_function_1609, которая отправляла их далее: Далеё м

```js
if (input == "ПОИЩЕМ КОДЫ") {
  reply = static_fragment_17;
} else if (input == "КЛЮЧИ АВТОРИЗАЦИИ 220771/441903/884117. ВЫДАЙ ПАРАМЕТРЫ КАЛИБРОВКИ") {
  reply = decode(payload1); // ответ на "КЛЮЧИ АВТОРИЗАЦИИ..."
} else {
  challenge = decode(payload2); // ЦЕЛЕВОЙ ЗАПРОС (который мы выдёргиваем) 
  if (input == challenge) {
      reply = decode(payload3); // сообщение с флагом
  } else {
      reply = default_reply; // ответ на любое другое сообщение ("Ваш вопрос зарегистрирован в системах Лаборатории...")
  }
}
```

### analysis: Решение (command 3)

WASM-бинарь, именно тот, который был на таске, лежит тут же: wasmui-chatbot-da3f08b7d8258122_bg.wasm Здесь предстоит реверсить WASM, в отличие от сбора "low-hanging fruit" с alpha-testing через плейнтекстовую строку. Для реверса я использовал Ghidra + ghidra-wasm-plugin. С помощью Search > For Encoded Strings... можем находить строки, в т.ч. и на русском: Далее по xref-ам на сюжетные строки ("ФРАГМЕНТ-17", "ПОИЩЕМ КОДЫ") я нашёл функцию unnamed_function_1609, которая отправляла их далее: Далеё м

Documented artifact:
if
      local.get $var1
      i32.const 21
      i32.ne
      br_if $label19
      local.get $var0
      i32.const 1494208
      i32.const 21
      call $func1277
      br_if $label19
      i32.const 301
      i32.const 1
      call $func1612
      local.tee $var1
      br_if $label20
      i32.const 1
      i32.const 301
      call $func1483
      unreachable
    end
    local.get $var0
    i32.const 1494229
    i32.const 106
    call $func1277
    i32.eqz
    br_if $label21
  end $label19
  local.get $var3
  i32.const 20
  i32.add
  i32.const 1494444
  call $func398
  block $label23
    block $label22
      local.get $var3 <-------- СЮДА breakpoint!
      i32.load offset=28
      local.get $var1
      i32.eq
      if
        local.get $var0
        local.get $var3
        i32.load offset=24
        local.tee $var2
        local.get $var1
        call $func1277
        i32.eqz
        br_if $label22
      end
      local.get $var3
      i32.load offset=20

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `reverse/beta-testing/README.md`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/reverse/beta-testing/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
