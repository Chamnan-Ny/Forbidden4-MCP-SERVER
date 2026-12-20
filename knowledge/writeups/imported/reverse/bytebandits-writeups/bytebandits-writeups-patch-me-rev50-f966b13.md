# Patch me (rev50)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4263D3906E459C15`
> Repository: ByteBandits/writeups
> Original path: ekoparty-ctf-2015/reversing/Patch me/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/ekoparty-ctf-2015/reversing/Patch%20me/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Args e)
**Difficulty:** 

## Description

Public args e) write-up for Patch me (rev50).

## Concept

Reproduce the documented solution for Patch me (rev50) and recover the flag.

## Objective

Reproduce the documented solution for Patch me (rev50) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/2 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file *
SecureImageViewer.exe: PE32 executable (GUI) Intel 80386 Mono/.Net assembly, for MS Windows
secureimage.xml:       XML document text
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
protected void open(object sender, EventArgs e)
    {
        int num = 201527;
        int[] numArray = new int[100001];
        int num1 = 0;
        using (FileStream fileStream = File.OpenRead("secureimage.xml"))
        {
            numArray = (int[])(new XmlSerializer(typeof(int[]))).Deserialize(fileStream);
        }
        for (int i = 0; i < 100000; i++)
        {
            num1 = num1 + numArray[i];
        }
        if (num1 != numArray[100000])
        {
            MessageDialog messageDialog = new MessageDialog(null, 1, 3, 1, "Corrupted Image", new object[0]);
            messageDialog.Run();
            messageDialog.Destroy();
            return;
        }
        GC gC = new GC(this.graph.get_GdkWindow());
        gC.set_RgbFgColor(new Color(51, 102, 153));
        this.graph.get_GdkWindow().GetImage(0, 0, 500, 200);
        for (int j = 0; j < 500; j++)
        {
            for (int k = 0; k < 200; k++)
            {
                if ((numArray[j + k * 500] ^ num) == 3368601)
                {
                    this.graph.get_GdkWindow().DrawPoint(gC, j, k);
                }
                num = num * 100673 + 15485867;
            }
        }
    }

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
for (int i = 0; i < 100000; i++)
        {
            num1 = num1 + numArray[i];
        }
        if (num1 != numArray[100000])

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
>>> from PIL import Image
>>> size=500,200
>>> num=201527
>>> num1=0
>>> for i in xrange(100000):
...     num1+=arr[i]
... 
>>> num1
245665872900
>>> num1=0
>>> arr[100000]
0
>>> im = Image.new("RGB", size, "white")
>>> pix=im.load()
>>> for j in xrange(0,500):
...     for k in xrange(0,200):
...             if (arr[j+k*500]^num) == 3368601:
...                     pix[j,k]=(0,0,0)
...             num=((num*100673)+15485867)&0xffffffff
... 
>>> im.show()
>>>
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `ekoparty-ctf-2015/reversing/Patch me/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/ekoparty-ctf-2015/reversing/Patch%20me/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
