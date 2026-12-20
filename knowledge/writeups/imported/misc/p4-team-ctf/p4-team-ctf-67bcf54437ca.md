# Welcome to droid (Re, 635p, 24 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9679349470C38F24`
> Repository: p4-team/ctf
> Original path: 2018-02-03-codegate-quals/re_droid/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-02-03-codegate-quals/re_droid/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** 2018 02 03 Codegate Quals
**Difficulty:** 

## Description

W zadaniu dostajemy aplikację androidową. Po zdekompilowaniu i analizie źródeł widać, że musimy przejść kilka testów żeby dostać flagę. Niestety jeden z nich to: A skoro używa losowych wartości to jest mała szansa że uda się go przejść. Moglibyśmy spróbować patchować ten kod, ale to dużo roboty. Gdybyśmy przeszli testy to za wyświetlenie flagi odpowiada: Więc wołana jest jedna funkcja z natywnej biblioteki dostarczonej z aplikacją. Sama funkcja jest praktycznie nie do zreversowania, zbyt skomplikowana, ale nie musimy tego robić. Możemy po prostu załadować sobie tą bibliotekę i wywołać funkcje, bez żadnych testów! Żeby to zrobić stworzyliśmy nowy projekt androidowy (użyliśmy jako szablonu prz

## Concept

W zadaniu dostajemy aplikację androidową. Po zdekompilowaniu i analizie źródeł widać, że musimy przejść kilka testów żeby dostać flagę. Niestety jeden z nich to: A skoro używa losowych wartości to jest mała szansa że uda się go przejść. Moglibyśmy spróbować patchować ten kod, ale to dużo roboty. Gdybyśmy przeszli testy to za wyświetlenie flagi odpowiada: Więc wołana jest jedna funkcja z natywnej biblioteki dostarczonej z aplikacją. Sama funkcja jest praktycznie nie do zreversowania, zbyt skomplikowana, ale nie musimy tego robić. Możemy po prostu załadować sobie tą bibliotekę i wywołać funkcje, bez żadnych testów! Żeby to zrobić stworzyliśmy nowy projekt androidowy (użyliśmy jako szablonu prz

## Objective

Reproduce the documented solution for Welcome to droid (Re, 635p, 24 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- PL version
- PL version (command 2)
- PL version (command 3)

## Phases

### analysis: PL version

W zadaniu dostajemy aplikację androidową. Po zdekompilowaniu i analizie źródeł widać, że musimy przejść kilka testów żeby dostać flagę. Niestety jeden z nich to: A skoro używa losowych wartości to jest mała szansa że uda się go przejść. Moglibyśmy spróbować patchować ten kod, ale to dużo roboty. Gdybyśmy przeszli testy to za wyświetlenie flagi odpowiada: Więc wołana jest jedna funkcja z natywnej biblioteki dostarczonej z aplikacją. Sama funkcja jest praktycznie nie do zreversowania, zbyt skompli

```java
public String m4832k() {
	char[] cArr = new char[]{'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9'};
	StringBuffer stringBuffer = new StringBuffer();
	Random random = new Random();
	for (int i = 0; i < 20; i++) {
		stringBuffer.append(cArr[random.nextInt(cArr.length)]);
	}
	return stringBuffer.toString();
}
```

### analysis: PL version (command 2)

W zadaniu dostajemy aplikację androidową. Po zdekompilowaniu i analizie źródeł widać, że musimy przejść kilka testów żeby dostać flagę. Niestety jeden z nich to: A skoro używa losowych wartości to jest mała szansa że uda się go przejść. Moglibyśmy spróbować patchować ten kod, ale to dużo roboty. Gdybyśmy przeszli testy to za wyświetlenie flagi odpowiada: Więc wołana jest jedna funkcja z natywnej biblioteki dostarczonej z aplikacją. Sama funkcja jest praktycznie nie do zreversowania, zbyt skompli

```java
this.f3092l = (EditText) findViewById(R.id.editText);
this.f3092l.setText(stringFromJNI());
```

### analysis: PL version (command 3)

W zadaniu dostajemy aplikację androidową. Po zdekompilowaniu i analizie źródeł widać, że musimy przejść kilka testów żeby dostać flagę. Niestety jeden z nich to: A skoro używa losowych wartości to jest mała szansa że uda się go przejść. Moglibyśmy spróbować patchować ten kod, ale to dużo roboty. Gdybyśmy przeszli testy to za wyświetlenie flagi odpowiada: Więc wołana jest jedna funkcja z natywnej biblioteki dostarczonej z aplikacją. Sama funkcja jest praktycznie nie do zreversowania, zbyt skompli

```java
package com.example.puing.a2018codegate;

import android.support.v7.app.AppCompatActivity;
import android.os.Bundle;
import android.widget.TextView;

import java.util.logging.Logger;

public class Main4Activity extends AppCompatActivity {
    static {
        System.loadLibrary("hello-libs");
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        TextView tv = new TextView(this);
        String flagString = stringFromJNI();
        tv.setText(flagString);
        setContentView(tv);
        Logger.getLogger("flagLogger").info(flagString);
    }

    public native String stringFromJNI();
}
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-02-03-codegate-quals/re_droid/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-02-03-codegate-quals/re_droid/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
