# Mystery Lock | Hard | reverse

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A9BFE78B25F99DDC`
> Repository: acisoru/GoCTF2026-TaskBased
> Original path: reverse/MysteryLock/README.md
> Source: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/reverse/MysteryLock/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** GoCTF 2026 TaskBased
**Difficulty:** 

## Description

Распаковываем файлы и видим два файла - README.txt и MysteryLock.exe. README говорит нам установить винду 11 и поставить калькулятор из MS Store последней версии. MysteryLock, соответственно, является главной частью таска. Откроем в Detect-It-Easy: Таск покрыт Enigma Virtual Box, благо инструменты для распаковки есть. Используем его чтобы распаковать настоящий пейлод, получаем следующее: Итого у нас два файла - .exe и .dll. Давайте запустим .exe и посмотрим, что произойдёт - откроётся калькулятор. Наверное потому автор просил нас его обновить. Окей, но пока непонятно что происходит после открытия калькулятора, начнём с мониторинга интересных вызовов винапи через API Monitor (запускать будем

## Concept

Распаковываем файлы и видим два файла - README.txt и MysteryLock.exe. README говорит нам установить винду 11 и поставить калькулятор из MS Store последней версии. MysteryLock, соответственно, является главной частью таска. Откроем в Detect-It-Easy: Таск покрыт Enigma Virtual Box, благо инструменты для распаковки есть. Используем его чтобы распаковать настоящий пейлод, получаем следующее: Итого у нас два файла - .exe и .dll. Давайте запустим .exe и посмотрим, что произойдёт - откроётся калькулятор. Наверное потому автор просил нас его обновить. Окей, но пока непонятно что происходит после открытия калькулятора, начнём с мониторинга интересных вызовов винапи через API Monitor (запускать будем

## Objective

Reproduce the documented solution for Mystery Lock | Hard | reverse and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Решение
- Решение (command 2)
- Решение (command 3)

## Tools

x64dbg

## Phases

### analysis: Решение

Распаковываем файлы и видим два файла - README.txt и MysteryLock.exe. README говорит нам установить винду 11 и поставить калькулятор из MS Store последней версии. MysteryLock, соответственно, является главной частью таска. Откроем в Detect-It-Easy: Таск покрыт Enigma Virtual Box, благо инструменты для распаковки есть. Используем его чтобы распаковать настоящий пейлод, получаем следующее: Итого у нас два файла - .exe и .dll. Давайте запустим .exe и посмотрим, что произойдёт - откроётся калькулято

```cpp
someTable = *(_QWORD *)(g_SomeTable + 8);
  listLen = *(_DWORD *)(someTable + 8);
  if ( listLen <= 0 )
  {
LABEL_14:
    sub_180003CD0();
    return 2;
  }
  else
  {
    currentEntry = (__int64 *)(someTable + 16);
    while ( 1 )
    {
      v3 = *currentEntry;
      v4 = currentEntry[1];
      v5 = *((_DWORD *)currentEntry + 5);
      v6 = sub_180003B40(*((unsigned int *)currentEntry + 4));
      v7 = v6;
      if ( v6 )
      {
        v8 = (unsigned int)sub_180004E10(v6);
        if ( v3 )
        {
          v9 = v3 + 16;
          v10 = *(_DWORD *)(v3 + 8);
        }
        else
        {
          v9 = 0;
          v10 = 0;
        }
        if ( v4 )
        {
          v11 = v4 + 16;
          v12 = *(_DWORD *)(v4 + 8);
        }
        else
        {
          v11 = 0;
          v12 = 0;
        }
        v18[2] = v9;
        LODWORD(v18[3]) = v10;
        v18[0] = v11;
        LODWORD(v18[1]) = v12;
        v13 = sub_180004C20(v7, v8, &v18[2], v18);
        if ( v13 )
          break;
      }
      currentEntry += 3;
      if ( !--listLen )
        goto LABEL_14;
    }
```

### analysis: Решение (command 2)

Распаковываем файлы и видим два файла - README.txt и MysteryLock.exe. README говорит нам установить винду 11 и поставить калькулятор из MS Store последней версии. MysteryLock, соответственно, является главной частью таска. Откроем в Detect-It-Easy: Таск покрыт Enigma Virtual Box, благо инструменты для распаковки есть. Используем его чтобы распаковать настоящий пейлод, получаем следующее: Итого у нас два файла - .exe и .dll. Давайте запустим .exe и посмотрим, что произойдёт - откроётся калькулято

```cpp
if ( (unsigned int)sub_180004830(v8, v6) )
  {
    while ( (unsigned int)sub_1800038C0(*(_QWORD *)v6) != a1 )
    {
      if ( !(unsigned int)sub_1800049C0(v8, v6) )
      {
        v4 = 0;
        goto LABEL_9;
      }
    }
    v4 = *(_QWORD *)&v6[16];
  }
```

### analysis: Решение (command 3)

Распаковываем файлы и видим два файла - README.txt и MysteryLock.exe. README говорит нам установить винду 11 и поставить калькулятор из MS Store последней версии. MysteryLock, соответственно, является главной частью таска. Откроем в Detect-It-Easy: Таск покрыт Enigma Virtual Box, благо инструменты для распаковки есть. Используем его чтобы распаковать настоящий пейлод, получаем следующее: Итого у нас два файла - .exe и .dll. Давайте запустим .exe и посмотрим, что произойдёт - откроётся калькулято

```cpp
__int64 __fastcall sub_1800038C0(__int64 a1)
{
  __int64 result; // rax
  int v2; // edx
  unsigned __int16 *v3; // rcx
  unsigned __int16 v4; // r8

  result = 2166136261LL;
  v2 = *(_DWORD *)(a1 + 8);
  if ( v2 > 0 )
  {
    v3 = (unsigned __int16 *)(a1 + 12);
    do
    {
      v4 = *v3;
      if ( (unsigned int)*v3 - 65 <= 0x19 )
        v4 += 32;
      result = 16777619 * (v4 ^ (unsigned int)result);
      ++v3;
      --v2;
    }
    while ( v2 );
  }
  return result;
}
```

## Source

- Repository: `acisoru/GoCTF2026-TaskBased`
- Path: `reverse/MysteryLock/README.md`
- Commit: `c9086f7e926761c9576436b6ec667acb38d60515`
- URL: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/reverse/MysteryLock/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
