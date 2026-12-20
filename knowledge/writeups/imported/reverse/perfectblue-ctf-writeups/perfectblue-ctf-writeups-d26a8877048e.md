# validator

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EEFD7549512158F4`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/defcamp-ctf-2018/validator-400/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/defcamp-ctf-2018/validator-400/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for validator.

## Concept

Reproduce the documented solution for validator and recover the flag.

## Objective

Reproduce the documented solution for validator and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
.text:000000000048B462 0E8 mov     rcx, [rax+18h]
.text:000000000048B466 0E8 mov     rax, [rax+10h]
.text:000000000048B46A 0E8 mov     [rsp+8], rax    ; string_t
.text:000000000048B46F 0E8 mov     [rsp+10h], rcx  ; __int64
.text:000000000048B474 0E8 mov     qword ptr [rsp], 0 ; __int64
.text:000000000048B47C 0E8 call    runtime_stringtoslic

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```c
struct string_t
{
  void *pStringShit;
  char **ppData;
};
struct slice_t
{
  char *pData;
  __int64 length;
  __int64 capacity;
};
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```c
void __usercall main_main()
{
  unsigned __int64 chansSliceLen; // rax
  __int64 *channels; // rcx
  __int64 i; // rdx MAPDST
  signed __int64 iPlusOne_; // rsi
  __int64 iPlusOne; // rcx
  unsigned __int64 chansSliceLen_; // rdx
  __int64 *channels_; // rbx
  char *inputSliceData_; // rbx
  unsigned __int64 sliceLen_; // rsi
  unsigned __int64 j; // rdi
  unsigned __int64 idx; // rdx
  void *procId_; // ST00_8
  void *procId_1; // ST00_8
  string_t *procId_2; // [rsp+0h] [rbp-E8h]
  void *shaCheckResultChan; // [rsp+10h] [rbp-D8h]
  __int64 *chansSlice; // [rsp+18h] [rbp-D0h]
  unsigned __int64 chansSlice_8; // [rsp+20h] [rbp-C8h]
  __int64 chansSlice_16; // [rsp+28h] [rbp-C0h]
  __int64 inputSliceLen; // [rsp+30h] [rbp-B8h]
  unsigned __int64 chansSliceLen_1; // [rsp+48h] [rbp-A0h]
  __int64 resultOfTheThang; // [rsp+58h] [rbp-90h]
  void *resultChan; // [rsp+60h] [rbp-88h]
  char *inputSliceData; // [rsp+68h] [rbp-80h]
  __int64 shaInChan; // [rsp+70h] [rbp-78h]
  __int64 firstChan; // [rsp+78h] [rbp-70h]
  __int64 *channelsSliceData; // [rsp+80h] [rbp-68h]
  string_t sDoesNotLead; // [rsp+88h] [rbp-60h]
  string_t sDoesNotQuiteLead; // [rsp+98h] [rbp-50h]
  string_t sLeadsToFlag; // [rsp+A8h] [rbp-40h]
  string_t string; // [rsp+B8h] [rbp-30h]
  slice_t shitSentToChannel; // [rsp+C8h] [rbp-20h]

  if ( &channelsSliceData = chansSlice_8 )
      runtime_panicindex();
    channels_ = channelsSliceData;
    if ( dword_572D30 )
      runtime_gcWriteBarrier(&channelsSliceData[i]);
    else
      channelsSliceData[i] = shaCheckResultChan;// new channel from return value. do not be fooled
    iPlusOne_ = iPlusOne + 1;
    chansSliceLen = chansSliceLen_;
    channels = channels_;
  }
  if ( !chansSliceLen )
    runtime_panicindex();
  firstChan = *channels;
  inputSliceData_ = inputSliceData;
  sliceLen_ = chansSlice_8;
  for ( j = 0LL; j = sliceLen_ || j >= orderPadSlice.length )
      runtime_panicindex();
    if ( xorChainKeyslices.length == -1 )
      idx = 0LL;
    else
      idx = (orderPadSlice.pData[j] ^ inputSliceData_[j]) % xorChainKeyslices.length;
    if ( idx >= xorChainKeyslices.length )
      runtime_panicindex();
    if ( j >= chansSliceLen || j + 1 >= chansSliceLen )
      runtime_panicindex();
    LODWORD(procId_2) = 24;
    runtime_newproc(procId_2, &p_mainXorBullshit, channels[j], channels[j + 1], &xorChainKeyslices.pData[0x58 * idx]);// chans forward to next channel.
                                                // channels form a chain of channels
    chansSliceLen = chansSliceLen_1;
    channels = channelsSliceData;
    inputSliceData_ = inputSliceData;
    sliceLen_ = inputSliceLen;
  }
  shaInChan = channels[chansSliceLen - 1];
  runtime_makechan(asc_49B440, 1LL);
  resultChan = shaCheckResultChan;              // return val
  LODWORD(procId_) = 16;
  runtime_newproc(procId_, &pMainSha512Shit, shaInChan, shaCheckResultChan);
  LODWORD(procId_1) = 8;
  runtime_newproc(procId_1, &pmain_sendThreeAfterOneSecond, resultChan);
  shitSentToChannel.pData = inputSliceData;
  shitSentToChannel.length = inputSliceLen;
  shitSentToChannel.capacity = chansSlice_16;
  runtime_chansend1(firstChan, &shitSentToChannel);
  resultOfTheThang = 0LL;
  runtime_chanrecv1(resultChan, &resultOfTheThang);
  if ( resultOfTheThang == 1 )
  {
    sLeadsToFlag.pStringShit = &stringShit;
    sLeadsToFlag.ppData = &pLeadsToFlag;
    fmt_Println(&sLeadsToFlag, 1LL, 1LL);
  }
  else if ( resultOfTheThang == 2 )
  {
    sDoesNotQuiteLead.pStringShit = &stringShit;
    sDoesNotQuiteLead.ppData = &pDoesNotQuiteLeadToTheFlag;
    fmt_Println(&sDoesNotQuiteLead, 1LL, 1LL);
  }
  else                                          // == 3, from the goroutine that sleeps 1 second
  {
    sDoesNotLead.pStringShit = &stringShit;
    sDoesNotLead.ppData = &pDoesNotLeadToFlag;
    fmt_Println(&sDoesNotLead, 1LL, 1LL);
  }
}
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```go
import "os"
func main() {
  if len(os.Args) < 2 {
    fmt.Println("Expecting single argument: flag precursor value")
    os.Exit()
  }
  input := []byte(os.Args[1])
  chans := make([]chan []byte, len(xorChainKeyslices) + 1)
  for i := range chans {
    chans[i] = make(chan []byte)
  }
  for i := range xorChainKeyslices {
    idx := (orderPadSlice[i] ^ input[i]) % len(xorChainKeyslices)
    go xorBullshit(chans[i], chans[i+1], xorChainKeyslices[idx])
  }
  results := make(chan int)
  go sha512Shit(chans[len(chans) - 1], results)
  go timeoutFail(results)
  chans[0] <- input
  result :=<- results
  if result == 1 {
    fmt.Println("this leads to the flag")
  } else if result == 2{
    fmt.Println("his does not quite lead to the flag\ntry harder")
  } else {
    fmt.Println("this does not lead to the flag")
  }
}
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
struct __attribute__((aligned(8))) XorShit_t
{
  _QWORD offset1;
  slice_t data1;
  slice_t correctData;
  _QWORD offset2;
  slice_t data2;
};

// orderPadSlice = { 83 23 42 69 23 B2 0E 28 97 DF 14 }

// xorChainKeyslices = 
// XorShit_t , , 1Ah, >
// XorShit_t , ,   6, >
// XorShit_t , , 35h, >
// XorShit_t , ,   5, >
// XorShit_t , , 1Fh, >
// XorShit_t , , 0Eh, >
// XorShit_t , , 1Ah, >
// XorShit_t , , 20h, >
// XorShit_t , ,   0, >
// XorShit_t , , 26h, >
// XorShit_t , , 2Fh, >
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```c
void __fastcall main_timeoutFail(__int64 a1, __int64 a2, __int64 a3, __int64 a4, __int64 a5, __int64 a6, __int64 chan)
{
  void *retaddr; // [rsp+18h] [rbp+0h]

  if ( &retaddr <= *(__readfsqword(0xFFFFFFF8) + 16) )
    runtime_morestack_noctxt();
  time_Sleep(1000000000LL);                     // 1 second
  runtime_chansend1(chan, &three);
}
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/defcamp-ctf-2018/validator-400/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/defcamp-ctf-2018/validator-400/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
