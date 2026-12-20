# RE06

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-01A1674BBF5DFD3E`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/whitehat-grandprix-2018/rev06.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/rev06.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2018
**Difficulty:** 

## Description

Public 2018 write-up for RE06.

## Concept

Reproduce the documented solution for RE06 and recover the flag.

## Objective

Reproduce the documented solution for RE06 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
// WpfApp1.MainWindow
// Token: <REDACTED_SECRET> RID: 7 RVA: 0x000021C4 File Offset: 0x000003C4
private void btn_check_Click(object sender, RoutedEventArgs e)
{
	string text = this.tb_key.Text;
	string a = MainWindow.Enc(text, 9157, 41117);
	bool flag = a == "iB6WcuCG3nq+fZkoGgneegMtA5SRRL9yH0vUeN56FgbikZFE1HhTM9R4tZPghhYGFgbUeHB4tEKRRNR4Ymu0OwljQwmRRNR4jWBweOKRRyCRRAljLGQ=";
	if (flag)
	{
		MessageBox.Show("Correct!! You found FLAG");
	}
	else
	{
		MessageBox.Show("Try again!");
	}
}

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
// WpfApp1.MainWindow
// Token: <REDACTED_SECRET> RID: 5 RVA: 0x000020A4 File Offset: 0x000002A4
public static string Enc(string s, int e, int n)
{
	int[] array = new int[s.Length];
	for (int i = 0; i < s.Length; i++)
	{
		array[i] = (int)s[i];
	}
	int[] array2 = new int[array.Length];
	for (int i = 0; i < array.Length; i++)
	{
		array2[i] = MainWindow.mod(array[i], e, n);
	}
	string text = "";
	for (int i = 0; i < array.Length; i++)
	{
		text += (char)array2[i];
	}
	return Convert.ToBase64String(Encoding.Unicode.GetBytes(text));

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
// WpfApp1.MainWindow
// Token: <REDACTED_SECRET> RID: 6 RVA: 0x00002150 File Offset: 0x00000350
public static int mod(int m, int e, int n)
{
	int[] array = new int[100];
	int num = 0;
	do
	{
		array[num] = e % 2;
		num++;
		e /= 2;
	}
	while (e != 0);
	int num2 = 1;
	for (int i = num - 1; i >= 0; i--)
	{
		num2 = num2 * num2 % n;
		bool flag = array[i] == 1;
		if (flag)
		{
			num2 = num2 * m % n;
		}
	}
	return num2;
}

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def mod(m,e,n):
	myarrray = []
	nm = 0
	while e != 0:
		myarrray.append(e%2)
		nm += 1
		e /= 2
	nm2 = 1

	for k in reversed(range(0,nm)):
		nm2 = (nm2 * nm2) % n
		if myarrray[k] == 1:
		 	nm2 = (nm2 * m) %n

	return nm2

def enc(strn, e, n):
	return "".join([unichr(mod(ord(X), e,n)) for X in strn])

flag = "iB6WcuCG3nq+fZkoGgneegMtA5SRRL9yH0vUeN56FgbikZFE1HhTM9R4tZPghhYGFgbUeHB4tEKRRNR4Ymu0OwljQwmRRNR4jWBweOKRRyCRRAljLGQ=".decode('base64')
#<REDACTED_FLAG>
mainFlag = ""

while enc(mainFlag,9157,41117).encode('utf-16-le') != flag:
	for m in range(127):
		cur = enc(mainFlag+chr(m),9157,41117).encode('utf-16-le')
		if flag.startswith(cur):
			mainFlag += chr(m)
			print mainFlag
			break
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/whitehat-grandprix-2018/rev06.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/whitehat-grandprix-2018/rev06.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
