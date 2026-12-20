# Paradox Rail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B2DC6679EE08595`
> Repository: bysmaks/OzonCTF-2026
> Original path: ppc/paradox_rail/public/statement.md
> Source: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/ppc/paradox_rail/public/statement.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** OzonCTF 2026
**Difficulty:** 

## Description

Гоша-космонавт уже почти вернулся домой, но по пути устроился на подработку в межзвёздную доставку. На грузовой магистрали Paradox Rail ему выдали старую схему маршрутизации и сказали, что всё давно "чуть-чуть улучшили". В итоге первые четыре участка сети превратились в xor-лабиринт с ветвящейся историей, а финальная сортировочная станция живёт своей жизнью: вагоны режут на куски, разворачивают и перекрашивают xor-ом прямо на ходу. Нужно выдержать все пять стадий подряд по одному TCP-соединению. Если хотя бы один ответ неверный, соединение закрывается.

## Concept

Гоша-космонавт уже почти вернулся домой, но по пути устроился на подработку в межзвёздную доставку. На грузовой магистрали Paradox Rail ему выдали старую схему маршрутизации и сказали, что всё давно "чуть-чуть улучшили". В итоге первые четыре участка сети превратились в xor-лабиринт с ветвящейся историей, а финальная сортировочная станция живёт своей жизнью: вагоны режут на куски, разворачивают и перекрашивают xor-ом прямо на ходу. Нужно выдержать все пять стадий подряд по одному TCP-соединению. Если хотя бы один ответ неверный, соединение закрывается.

## Objective

Reproduce the documented solution for Paradox Rail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Протокол
- Stage 1: STATIC
- Stage 2: INCREMENTAL
- Stage 3: TIMELINE

## Phases

### analysis: Протокол

Баннер сервера: Перед каждой стадией сервер печатает: Клиент должен отправить k строк с ответами.

**Expected:** Paradox Rail :: protocol v1
Five stages. Reply with one integer per query after each ANSWER line.
All weights are 60-bit non-negative integers.
...
STAGE  
... данные стадии ...
ANSWER

### analysis: Stage 1: STATIC

Формат: Все m рёбер существуют с самого начала.

**Expected:** n m q
u1 v1 w1
...
um vm wm
? a1 b1
...
? aq bq

### analysis: Stage 2: INCREMENTAL

Формат: Операции: id u v w — добавить ребро с уникальным идентификатором id ? u v — спросить минимум xor-пути в текущем графе На этой стадии удаления нет.

**Expected:** n q
op1
...
opq

### analysis: Stage 3: TIMELINE

Формат: Операции: id u v w id ? u v Гарантируется: каждый id добавляется ровно один раз id всегда удаляет активное ребро каждое ребро удаляется не более одного раза

**Expected:** n q
op1
...
opq

### analysis: Stage 4: BRANCHING

Формат: Операции: id u v w id ? u v save k — сохранить текущее состояние как чекпоинт k load k — перейти в состояние чекпоинта k После load k дальнейшие операции продолжаются из загруженного состояния, то есть история становится деревом, а не просто линией. Дополнительные гарантии: чекпоинт 0 существует неявно и соответствует пустому начальному состоянию идентификаторы в save k уникальны load k всегда ссылается на существующий чекпоинт идентификаторы рёбер по-прежнему уникальны каждое ребро удал

**Expected:** n q
op1
...
opq

### analysis: Stage 5: SWITCHYARD

Формат: Здесь текущее состояние — массив номеров вагонов. Операции: cut l r p — вырезать подмассив [l, r] и вставить его обратно так, чтобы после удаления перед ним осталось ровно p элементов rev l r — развернуть подмассив [l, r] xor l r x — применить xor с x ко всем элементам [l, r] ? l r — вывести минимальный xor соседних элементов внутри [l, r], либо 1, если длина отрезка меньше 2 Замечания: индексация везде с единицы в cut l r p значение p считается уже после удаления [l, r] 0 <= p <= n - (r

**Expected:** n q
a1 a2 ... an
op1
...
opq

## Source

- Repository: `bysmaks/OzonCTF-2026`
- Path: `ppc/paradox_rail/public/statement.md`
- Commit: `22aac9853fdfd7b15458e4305df45b106a5b70d4`
- URL: https://github.com/bysmaks/OzonCTF-2026/blob/22aac9853fdfd7b15458e4305df45b106a5b70d4/ppc/paradox_rail/public/statement.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
