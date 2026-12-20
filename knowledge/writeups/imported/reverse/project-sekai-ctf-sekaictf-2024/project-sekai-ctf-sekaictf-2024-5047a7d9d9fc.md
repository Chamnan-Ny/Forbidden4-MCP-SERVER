# Sekai Licensing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43355AD5B73E1291`
> Repository: project-sekai-ctf/sekaictf-2024
> Original path: reverse/sekai-licensing/solution/README.md
> Source: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/reverse/sekai-licensing/solution/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Sekaictf 2024
**Difficulty:** 

## Description

Sekai Licensing is a challenge inspired by hardware-based licensing techniques used by modern DRM schemes. Particular inspiration was taken from the leaked unprotected crack for Need for Speed: Heat by scene group CODEX. They were able to crack the DRM implementation on this game by replacing its accesses to hardware information with traps and emulating each access within VEH handlers. This challenge is designed to encourage a similar solution. Sekai Licensing requires you to extract the correct hardware information (and license key) from a packet capture, then patch each hardware access in order to get the flag.

## Concept

Sekai Licensing is a challenge inspired by hardware-based licensing techniques used by modern DRM schemes. Particular inspiration was taken from the leaked unprotected crack for Need for Speed: Heat by scene group CODEX. They were able to crack the DRM implementation on this game by replacing its accesses to hardware information with traps and emulating each access within VEH handlers. This challenge is designed to encourage a similar solution. Sekai Licensing requires you to extract the correct hardware information (and license key) from a packet capture, then patch each hardware access in order to get the flag.

## Objective

Reproduce the documented solution for Sekai Licensing and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Breaking the Key Exchange
- Breaking the Key Exchange (command 2)
- Breaking the Key Exchange (command 3)
- Finding the License Key and Correct Hardware

## Tools

strings, wireshark, dig

## Phases

### analysis: Breaking the Key Exchange

The first hurtle in cracking Sekai Licensing is breaking its key exchange mechanism. When you open the packet capture included, we can clearly see the WebSocket communications are encrypted. We must figure out the algorithm and key exchange mechanism used. Using strings in the binary, we know Sekai Licensing uses IXWebSocket. IXWebSocket uses a single callback for WebSocket messages, so we must first find that. In the main function, we can see a reference to RVA 29870. This also happens to be th

```cpp
// 1400283E1
  Mtx_unlock((_Mtx_t)&dword_1400969B8);
  if ( v111 >= 0x10 )
  {
    v113 = *(void **)&WSAData.wVersion;
    if ( v111 + 1 >= 0x1000 )
    {
      if ( (unsigned __int64)(*(_QWORD *)&WSAData.wVersion - 8LL - *(_QWORD *)(*(_QWORD *)&WSAData.wVersion - 8LL)) >= 0x20 )
        invalid_parameter_noinfo_noreturn();
      v113 = *(void **)(*(_QWORD *)&WSAData.wVersion - 8LL);
    }
    j_j_j__free_base(v113);
  }
  v118[0] = (__int64)off_140082110; 
  v118[1] = (__int64)sub_140029870; // <-- Message callback
  v119 = v118;
  p_Src = 0LL;
  sub_14004DD90(v118, &Src);
```

**Expected:** 0x2fca90 b'Noise_Npsk0_hydro1\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'

### analysis: Breaking the Key Exchange (command 2)

The first hurtle in cracking Sekai Licensing is breaking its key exchange mechanism. When you open the packet capture included, we can clearly see the WebSocket communications are encrypted. We must figure out the algorithm and key exchange mechanism used. Using strings in the binary, we know Sekai Licensing uses IXWebSocket. IXWebSocket uses a single callback for WebSocket messages, so we must first find that. In the main function, we can see a reference to RVA 29870. This also happens to be th

```cpp
struct WebSocketMessage
{
	WebSocketMessageType type;
	const std::string& str;
	size_t wireSize;
	WebSocketErrorInfo errorInfo;
	WebSocketOpenInfo openInfo;
	WebSocketCloseInfo closeInfo;
	bool binary;
	
	// ...
};

enum class WebSocketMessageType
{
	Message = 0,
	Open = 1,
	Close = 2,
	Error = 3,
	Ping = 4,
	Pong = 5,
	Fragment = 6
};
```

**Expected:** 0x2fca90 b'Noise_Npsk0_hydro1\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'

### analysis: Breaking the Key Exchange (command 3)

The first hurtle in cracking Sekai Licensing is breaking its key exchange mechanism. When you open the packet capture included, we can clearly see the WebSocket communications are encrypted. We must figure out the algorithm and key exchange mechanism used. Using strings in the binary, we know Sekai Licensing uses IXWebSocket. IXWebSocket uses a single callback for WebSocket messages, so we must first find that. In the main function, we can see a reference to RVA 29870. This also happens to be th

```cpp
// 14002A721
    case 1:
      v4676.m128_u64[0] = 0x62DE4099FCD5F393LL;
      v4676.m128_u64[1] = 0x3568E3970E876337LL;
      v4677.m128_u64[0] = 0x5C4BC810A6B563BELL;
      v4677.m128_u64[1] = 0xAD6CA38C4705F0A9uLL;
      v4678[0].m128i_i64[0] = 0xD9180D10D0C3E7BFuLL;
      v4678[0].m128i_i64[1] = 0xCBA6780D3959B688uLL;
      v4678[1].m128i_i64[0] = 0x88FE1E6A052A8151uLL;
      v4678[1].m128i_i64[1] = 0xAE585AA7D5B1190AuLL;
      v4676 = _mm_xor_ps(v4676, (__m128)v4678[0]);
      v4677 = _mm_xor_ps(v4677, (__m128)v4678[1]);
      v4687[0].m128i_i64[0] = 0x7A3DF7D8F530419BLL;
      v4687[0].m128i_i64[1] = 0x7843B8188CC84E65LL;
      v4687[1].m128i_i64[0] = 0xD6BC13CB746189F8uLL;
      v4687[1].m128i_i64[1] = 0x2F99A8E17FFBCB8LL;
      v4662[0].m128i_i64[0] = 0xA73A8BD86592ED5LL;
      v4662[0].m128i_i64[1] = 0xA27C170D3F82516LL;
      v4662[1].m128i_i64[0] = 0xD6BC13CB7461B897uLL;
      v4662[1].m128i_i64[1] = 0x2F99A8E17FFBCB8LL;
      v140 = v4662;
      v4687[0] = (__m128i)_mm_xor_ps((__m128)v4687[0], (__m128)v4662[0]);
      v4687[1] = _mm_xor_si128(_mm_load_si128(&v4687[1]), v4662[1]);
      memset(v4678, 0, 116);
      v4662[0].m128i_i32[0] = 1634560772;
      v4662[0].m128i_i16[2] = 2147;
      *(__m128i *)((char *)v4662 + 14) = 0LL;
      *(__m128i *)((char *)&v4662[1] + 14) = 0LL;
      *(__m128i *)((char *)&v4662[2] + 14) = 0LL;
      v4662[3].m128i_i16[7] = 0;
      *(__int64 *)((char *)v4662[0].m128i_i64 + 6) = 0x786B5F6F72647968LL;
      v141 = 32LL;
      v142 = 0;
```

**Expected:** 0x2fca90 b'Noise_Npsk0_hydro1\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'

### analysis: Finding the License Key and Correct Hardware

We first can extract the encrypted packets from Wireshark: Client -> Server: 37338E2C7107F12C9974233E1B7C592DB2F5744BF20482654764EE682CD0DD16BC2EDB54C95D7860A0D76EEB910F553C Server -> Client: 680B70DE6138966B734004D89528FDAE23337F3D15A4D530B154CA2EC1B555D62057DBF974 Client -> Server: 6D5391E9C34809C5D9F13BCA7A7C606179D40F6B7315964206C3392820E25DCD96746AF2FE44F66FFB6E94E5BB58760D140C66DE31A2C35E8F4E7ABCAD7EA4589142F323F15E7210520BC1107FEBC26FDAE919297216E9D407F6593916A474F0E754FF805158EE7E12EFF8C

```cpp
// 1400298AE
  switch ( *(_DWORD *)*a1 )
  {
    case 0:
      if ( !*((_BYTE *)v3 + 216) )
        goto LABEL_2441;
      v4 = (unsigned __int8 *)*((_QWORD *)v3 + 1);
      v5 = *((_QWORD *)v4 + 2);
      if ( v5 <= 0x24 )
        goto LABEL_2441;
      v6 = v5 - 36;
      v4701 = operator new(v5 - 36);
```

### analysis: Finding the License Key and Correct Hardware (command 2)

We first can extract the encrypted packets from Wireshark: Client -> Server: 37338E2C7107F12C9974233E1B7C592DB2F5744BF20482654764EE682CD0DD16BC2EDB54C95D7860A0D76EEB910F553C Server -> Client: 680B70DE6138966B734004D89528FDAE23337F3D15A4D530B154CA2EC1B555D62057DBF974 Client -> Server: 6D5391E9C34809C5D9F13BCA7A7C606179D40F6B7315964206C3392820E25DCD96746AF2FE44F66FFB6E94E5BB58760D140C66DE31A2C35E8F4E7ABCAD7EA4589142F323F15E7210520BC1107FEBC26FDAE919297216E9D407F6593916A474F0E754FF805158EE7E12EFF8C

```cpp
// 14002C354
packet_opcode = *(unsigned __int8 *)decrypted_packet;
*(_BYTE *)decrypted_packet = 0;
if ( packet_opcode == 4 )
```

### analysis: Finding the License Key and Correct Hardware (command 3)

We first can extract the encrypted packets from Wireshark: Client -> Server: 37338E2C7107F12C9974233E1B7C592DB2F5744BF20482654764EE682CD0DD16BC2EDB54C95D7860A0D76EEB910F553C Server -> Client: 680B70DE6138966B734004D89528FDAE23337F3D15A4D530B154CA2EC1B555D62057DBF974 Client -> Server: 6D5391E9C34809C5D9F13BCA7A7C606179D40F6B7315964206C3392820E25DCD96746AF2FE44F66FFB6E94E5BB58760D140C66DE31A2C35E8F4E7ABCAD7EA4589142F323F15E7210520BC1107FEBC26FDAE919297216E9D407F6593916A474F0E754FF805158EE7E12EFF8C

```cpp
// 14002C364
      if ( packet_opcode )
        goto LABEL_2441;
      *(_OWORD *)v4693 = 0LL;
      v4694.m128i_i64[0] = 0LL;
      sub_14000DE50(v4693, 1LL, v372.m128i_u32[0], v4678);
      v400 = v4693[0];
      *(_BYTE *)v4693[0] = 1;
      v401 = __rdtsc();
      v402 = (unsigned int)v401;
      v403 = HIDWORD(v401);
      v404 = (char *)v4693[1];
      v405 = (char *)((char *)v4693[1] - (char *)v400);
      v406 = (char *)((char *)v4693[1] - (char *)v400 + 8);
      if ( (void *)((char *)v4693[1] - (char *)v400) >= (void *)0xFFFFFFFFFFFFFFF8LL )
      {
        v407 = (char *)v4693[1] + 8;
LABEL_1887:
        v4693[1] = v407;
        goto LABEL_1888;
      }
      if ( v4694.m128i_i64[0] - (__int64)v400 >= (unsigned __int64)v406 )
      {
        *(_QWORD *)v4693[1] = 0LL;
        v407 = v404 + 8;
        goto LABEL_1887;
      }
      sub_14000DE50(v4693, v406, v398, v399);
      v400 = v4693[0];
LABEL_1888:
      v3122 = (v403 << 32) | v402 | 1;
      *(_QWORD *)&v405[(_QWORD)v400] = ~v3122;
      v3123 = v3122
            * (2 - v3122 * v3122)
            * (2 - v3122 * v3122 * (2 - v3122 * v3122))
            * (2 - v3122 * v3122 * (2 - v3122 * v3122) * (2 - v3122 * v3122 * (2 - v3122 * v3122)))
            * (2
             - v3122
             * v3122
             * (2 - v3122 * v3122)
             * (2 - v3122 * v3122 * (2 - v3122 * v3122))
             * (2 - v3122 * v3122 * (2 - v3122 * v3122) * (2 - v3122 * v3122 * (2 - v3122 * v3122))));
      Block = (void *)(v3123 * (2 - v3123 * v3122));
```

### analysis: Breaking the Challenge VM

Once we successfully spoof the license key information packet, a new packet is sent to our client - packet opcode 2. Unlike the rest of the packets sent, we see an (annoyingly) familiar face with this opcode: Looks we have to deal with a virtual machine. We always want to first trace the opcodes executed, but we quickly see an annoying problem: It looks like the VM is using the hardware information we specified to decrypt operands for the virtual machine instruction stream. How on earth do we ev

```cpp
// 14002C360
  if ( packet_id == 2 )
  {
	v4677 = 0LL;
	v4676 = 0LL;
	v4675 = *((_QWORD *)NtCurrentTeb()->ThreadLocalStoragePointer + (unsigned int)TlsIndex) + 80LL;
	memset(v4687, 0, sizeof(v4687));
	v4674 = &STACK[0x4011923902830C19];
	v411 = 1LL;
	while ( 1 )
	{
	  while ( 1 )
	  {
		v414 = 0xDE4FF7DD7EFF39E9uLL;
		while ( 1 )
		{
LABEL_133:
		  v415 = v411 + 2;
		  v416 = (unsigned __int64)Block;
		  if ( v411 + 2 > (unsigned __int64)Block )
			goto LABEL_2441;
		  opcode = *(unsigned __int16 *)((char *)decrypted_packet + v411);
		  *(_WORD *)((char *)decrypted_packet + v411) = 0;
		  if ( opcode  40715 )
			{
			  if ( opcode > 44672 )
			  {
				if ( opcode > 45612 )
				{
				  switch ( opcode )
				  {
					case 45613:
```

**Expected:** NTSTATUS NtQuerySystemInformation(
	[in] SYSTEM_INFORMATION_CLASS SystemInformationClass, // R10
	[in, out] PVOID SystemInformation,                    // RDX
	[in] ULONG SystemInformationLength,                   // R8
	[out, optional] PULONG ReturnLength );                // R9

### analysis: Breaking the Challenge VM (command 2)

Once we successfully spoof the license key information packet, a new packet is sent to our client - packet opcode 2. Unlike the rest of the packets sent, we see an (annoyingly) familiar face with this opcode: Looks we have to deal with a virtual machine. We always want to first trace the opcodes executed, but we quickly see an annoying problem: It looks like the VM is using the hardware information we specified to decrypt operands for the virtual machine instruction stream. How on earth do we ev

```cpp
// 140042411
	case 45613:
	  v4678[0].m128i_i64[0] = (__int64)off_140082690;
	  v4678[3].m128i_i64[1] = (__int64)v4678;
	  if ( v411 + 10 > v416 )
		goto LABEL_2441;
	  v3040 = *(_QWORD *)((char *)decrypted_packet + v411 + 2);
	  *(_QWORD *)((char *)decrypted_packet + v411 + 2) = 0LL;
	  v3041 = __ROL8__(
				v3040 ^ __ROL8__(v3040, 1) ^ __ROL8__(
											   v3040,
											   ECX(__cpuid(-2147483646, 0)) & 0x3A | 1u),
				1);
	  v3042 = 0xE1DE3C02AD29E785uLL
			* (v3041 ^ __ROL8__(v3041, (dword_7FFE0260 + 5) | 1u) ^ __ROR8__(
																	  v3041,
																	  EAX(__cpuid(-2147483646, 0)) & 0x3E ^ 0xBu));
	  v3043 = v3042 ^ __ROR8__(v3042, 1) ^ __ROL8__(
											 v3042,
											 (unsigned __int8)__ROL8__(
																(v414
															   - (unsigned int)EDX(__cpuid(-2147483644, 0))) & 0xC00434C8FA629733uLL,
																ECX(__cpuid(-2147483645, 0)) | 1u) | 1u);
	  v3044 = __ROR8__(
				v3043,
				EDX(__cpuid(-2147483646, 0)) & (__ROR8__(
												  (unsigned int)EBX(__cpuid(-2147483645, 0))
												+ 0x16E5600F2D1AB451LL,
												  dword_7FFE0270 | 1u)
											  + 24) | 1);
```

**Expected:** NTSTATUS NtQuerySystemInformation(
	[in] SYSTEM_INFORMATION_CLASS SystemInformationClass, // R10
	[in, out] PVOID SystemInformation,                    // RDX
	[in] ULONG SystemInformationLength,                   // R8
	[out, optional] PULONG ReturnLength );                // R9

### analysis: Breaking the Challenge VM (command 3)

Once we successfully spoof the license key information packet, a new packet is sent to our client - packet opcode 2. Unlike the rest of the packets sent, we see an (annoyingly) familiar face with this opcode: Looks we have to deal with a virtual machine. We always want to first trace the opcodes executed, but we quickly see an annoying problem: It looks like the VM is using the hardware information we specified to decrypt operands for the virtual machine instruction stream. How on earth do we ev

Documented artifact:
.text:0000000140042444 4D 8B 44 32 02                    mov     r8, [r10+rsi+2]
.text:0000000140042449 B8 02 00 00 80                    mov     eax, 80000002h
.text:000000014004244E 31 C9                             xor     ecx, ecx
.text:0000000140042450 4C 87 CB                          xchg    r9, rbx
.text:0000000140042453 0F A2                             cpuid
.text:0000000140042455 4C 87 CB                          xchg    r9, rbx
.text:0000000140042458 4C 89 C0                          mov     rax, r8
.text:000000014004245B 48 D1 C0                          rol     rax, 1

**Expected:** NTSTATUS NtQuerySystemInformation(
	[in] SYSTEM_INFORMATION_CLASS SystemInformationClass, // R10
	[in, out] PVOID SystemInformation,                    // RDX
	[in] ULONG SystemInformationLength,                   // R8
	[out, optional] PULONG ReturnLength );                // R9

### flag_recovery: Flag Time...?

Now we spoofed all hardware information used by Sekai Licensing, we should be able to execute it and get the flag right? Hopefully nothing else is in our way! It doesn't work? What else could be hiding? We can see what is by placing a read breakpoint on Sekai Licensing's .text section - and we see one last final trick played by Sekai Licensing. We see that the VM is reading the .text section within a hasher. We need to replace the address to be hashed with a clone we make - looking through the x

Documented artifact:
C:\sekai-licensing\>sekai-licensing.exe 21D4BA14519138F6E0FE409C6EE31EC59496E4DE18F17FD4949306FA7FE5CE79
Hardware challenge/response failed.

**Expected:** .text:000000014003D482                 mov     eax, [rbp+0DA0h+text_size]
.text:000000014003D488                 mov     rcx, [rbp+0DA0h+text_start] ; Replace here
.text:000000014003D48F                 mov     dword ptr [rbp+0DA0h+var_B0], 616D6B04h

### flag_recovery: Flag Time...? (command 2)

Now we spoofed all hardware information used by Sekai Licensing, we should be able to execute it and get the flag right? Hopefully nothing else is in our way! It doesn't work? What else could be hiding? We can see what is by placing a read breakpoint on Sekai Licensing's .text section - and we see one last final trick played by Sekai Licensing. We see that the VM is reading the .text section within a hasher. We need to replace the address to be hashed with a clone we make - looking through the x

```cpp
// 14003D860
  v2221 = 0LL;
  do
  {
	*((_BYTE *)v4693 + (unsigned __int8)v4696 + v2221) ^= *(_BYTE *)(v2183 + v2221);
	*((_BYTE *)v4693 + (unsigned __int8)v4696 + v2221 + 1) ^= *(_BYTE *)(v2183 + v2221 + 1);
	v2221 += 2LL;
  }
  while ( (v2220 & 0xFFFFFFFFFFFFFFFEuLL) != v2221 );
```

**Expected:** .text:000000014003D482                 mov     eax, [rbp+0DA0h+text_size]
.text:000000014003D488                 mov     rcx, [rbp+0DA0h+text_start] ; Replace here
.text:000000014003D48F                 mov     dword ptr [rbp+0DA0h+var_B0], 616D6B04h

### flag_recovery: Flag Time...? (command 3)

Now we spoofed all hardware information used by Sekai Licensing, we should be able to execute it and get the flag right? Hopefully nothing else is in our way! It doesn't work? What else could be hiding? We can see what is by placing a read breakpoint on Sekai Licensing's .text section - and we see one last final trick played by Sekai Licensing. We see that the VM is reading the .text section within a hasher. We need to replace the address to be hashed with a clone we make - looking through the x

```c
// 14002F1BB
text_start = 0x140000000LL + *(unsigned int *)(MEMORY[0x14000003C] + 0x140000114LL);
text_size = *(_DWORD *)(MEMORY[0x14000003C] + 0x140000110LL);

// ...

// 14003D482
v2182 = text_size;
v2183 = text_start;
*(_DWORD *)v4699 = 1634560772;
*(_WORD *)&v4699[4] = 2147;
```

**Expected:** .text:000000014003D482                 mov     eax, [rbp+0DA0h+text_size]
.text:000000014003D488                 mov     rcx, [rbp+0DA0h+text_start] ; Replace here
.text:000000014003D48F                 mov     dword ptr [rbp+0DA0h+var_B0], 616D6B04h

## Source

- Repository: `project-sekai-ctf/sekaictf-2024`
- Path: `reverse/sekai-licensing/solution/README.md`
- Commit: `e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244`
- URL: https://github.com/project-sekai-ctf/sekaictf-2024/blob/e7c9183860a846dd2c4e0d1fd5d5a1fe468e1244/reverse/sekai-licensing/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
