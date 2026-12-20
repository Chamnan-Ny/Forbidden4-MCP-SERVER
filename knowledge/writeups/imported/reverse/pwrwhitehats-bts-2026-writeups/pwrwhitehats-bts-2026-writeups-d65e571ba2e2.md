# My First Game

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9659FC5D6F176990`
> Repository: PWrWhiteHats/BtS-2026-Writeups
> Original path: re/myfirstgame/solution/README.md
> Source: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/re/myfirstgame/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Wielkość binarki od razu rzuca się w oczy - 99 MB jak na tak małą grę to zbrodniczy rozmiar. To zwykle wskazuje na Godot Engine, ponieważ silnik sam siebie uwzględnia w binarce. Kolejna rzecz jaką można zrobić to sprawdzenie stringsów:

## Concept

Binary size is the first thing that looks weird - 99 MB is too much for such a simple game. This suggests that it was made in Godot Engine, as it needs to include itself in binaries. Next thing to do is checking strings:

## Objective

Reproduce the documented solution for My First Game and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Analiza wstępna
- a) Długa droga
- 1. Frist analysis
- a) The long way

## Tools

strings

## Phases

### analysis: 1. Analiza wstępna

Wielkość binarki od razu rzuca się w oczy - 99 MB jak na tak małą grę to zbrodniczy rozmiar. To zwykle wskazuje na Godot Engine, ponieważ silnik sam siebie uwzględnia w binarce. Kolejna rzecz jaką można zrobić to sprawdzenie stringsów:

```bash
strings MyFirstGame.exe -n 7
```

### analysis: a) Długa droga

W funkcji Następnie należy przejść grę w najoptymalniejszy sposób co powinno zwrócić teskt CONGRATULATIONS!!!!, a tablica button_order powinna się zapełnić. Dodając w skrypcie print(order) do każdego przycisku, można łatwo znaleźć kolejność guzików. Ostatnim krokiem technicznym jest zmuszenie funkcji set_col do ustawiania za każdym razem poprawnego seeda. Odpalenie gry i przejście jej ponownie, a w międzyczasie (lub na końcu, a może początku) przeklikanie różowych/fioletowych przycisków w odpowi

```gdscript
func set_col(arg):
	$Label["theme_override_colors/font_color"] = arg[5]
	var hashh = str(arg).md5_text()
	if hashh == "7a30a264369be8faf4c7860a8a5c511b":
		seedi = str(arg).hash()
		egg.seed = seedi
		$Button7.show()
```

### analysis: 1. Frist analysis

Binary size is the first thing that looks weird - 99 MB is too much for such a simple game. This suggests that it was made in Godot Engine, as it needs to include itself in binaries. Next thing to do is checking strings:

```bash
strings MyFirstGame.exe -n 7
```

### analysis: a) The long way

Inside function Next step is playing the game and solving all levels. At the end you should clearly see text CONGRATULATIONS!!!! and array button_order will be full. By adding print(order) in every button function, order can be found easily. Last technical step is forcing set_col function to set correct seed everytime. Running game and solving all levels again, and in the meantime (or at the end, or whenever) clicking pink/purple buttons in correct order and ending the sequence by clicking black

```gdscript
func set_col(arg):
	$Label["theme_override_colors/font_color"] = arg[5]
	var hashh = str(arg).md5_text()
	if hashh == "7a30a264369be8faf4c7860a8a5c511b":
		seedi = str(arg).hash()
		egg.seed = seedi
		$Button7.show()
```

## Source

- Repository: `PWrWhiteHats/BtS-2026-Writeups`
- Path: `re/myfirstgame/solution/README.md`
- Commit: `64019cc2850bad31610780ce87689b74d3dc3977`
- URL: https://github.com/PWrWhiteHats/BtS-2026-Writeups/blob/64019cc2850bad31610780ce87689b74d3dc3977/re/myfirstgame/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
