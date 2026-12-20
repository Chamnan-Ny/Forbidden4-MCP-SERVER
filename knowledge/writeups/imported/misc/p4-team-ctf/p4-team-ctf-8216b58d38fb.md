# F#ck (re 50)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-225B36D5663A225A`
> Repository: p4-team/ctf
> Original path: 2016-10-26-ekoparty/re_50/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-10-26-ekoparty/re_50/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2016 10 26 Ekoparty
**Difficulty:** 

## Description

Public 2016 10 26 ekoparty write-up for F#ck (re 50).

## Concept

Public 2016 10 26 ekoparty write-up for F#ck (re 50).

## Objective

Reproduce the documented solution for F#ck (re 50) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```csharp
using System;
using System.Globalization;
 
class X
{
	public string str;

	public int[] ccIndices;

	internal X(string str, int[] ccIndices)
	{
		this.str = str;
		this.ccIndices = ccIndices;
	}

	public string Invoke(int i)
	{
		if (i == this.ccIndices.Length - 1)
		{
			return this.str.Substring(i);
		}
		int num = this.ccIndices[i];
		return this.str.Substring(num, this.ccIndices[i + 1] - num);
	}
}
 
public class Test
{
	public static string get_flag(string str)
	{
		int[] array = StringInfo.ParseCombiningCharacters(str);
		int num = array.Length;
		X fSharpFunc = new X(str, array);
		string[] array2 = new string[num];
		int num2 = 0;
		int num3 = num - 1;
		if (num3 >= num2)
		{
			do
			{
				array2[num2] = fSharpFunc.Invoke(num2);
				num2++;
			}
			while (num2 != num3 + 1);
		}
		string[] array3 = array2;
		Array.Reverse(array3);
		return string.Join("", array3);
	}
 
	public static void Main()
	{
		Console.WriteLine(get_flag("t#hs_siht_kc#f"));
	}
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```csharp
using System;
using System.Globalization;
 
class X
{
	public string str;

	public int[] ccIndices;

	internal X(string str, int[] ccIndices)
	{
		this.str = str;
		this.ccIndices = ccIndices;
	}

	public string Invoke(int i)
	{
		if (i == this.ccIndices.Length - 1)
		{
			return this.str.Substring(i);
		}
		int num = this.ccIndices[i];
		return this.str.Substring(num, this.ccIndices[i + 1] - num);
	}
}
 
public class Test
{
	public static string get_flag(string str)
	{
		int[] array = StringInfo.ParseCombiningCharacters(str);
		int num = array.Length;
		X fSharpFunc = new X(str, array);
		string[] array2 = new string[num];
		int num2 = 0;
		int num3 = num - 1;
		if (num3 >= num2)
		{
			do
			{
				array2[num2] = fSharpFunc.Invoke(num2);
				num2++;
			}
			while (num2 != num3 + 1);
		}
		string[] array3 = array2;
		Array.Reverse(array3);
		return string.Join("", array3);
	}
 
	public static void Main()
	{
		Console.WriteLine(get_flag("t#hs_siht_kc#f"));
	}
}
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-10-26-ekoparty/re_50/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-10-26-ekoparty/re_50/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
