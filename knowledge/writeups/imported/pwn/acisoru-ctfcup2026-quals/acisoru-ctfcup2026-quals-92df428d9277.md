# Райтап: image-viewer (PWN, Boost.GIL)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DB2D109CECCDCAA9`
> Repository: acisoru/ctfcup2026-quals
> Original path: pwn/image-viewer/solve/README.md
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/pwn/image-viewer/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

HTTP-сервис превью изображений. Умеет: GET / — HTML-страница с формой загрузки; POST /process — принять TGA, декодировать его Boost.GIL, прогнать «фильтр» и вернуть результат. В задаче две независимые уязвимости: 1. OOB read в прогрессивном превью: окно документа ограничивается клиентским X-Preview-Depth, а не реальным размером пикселя. Даёт утечку PIE и heap. 2. В RLE-декодере Targa из Boost.GIL: счётчик пикселей чанка не ограничивается остатком буфера → переполнение кучи вперёд. Эксплуатация: утечка → гроуминг кучи → переполнение во vtable объекта-фильтра → stack pivot → ROP → execve("/bin/sh").

## Concept

HTTP-сервис превью изображений. Умеет: GET / — HTML-страница с формой загрузки; POST /process — принять TGA, декодировать его Boost.GIL, прогнать «фильтр» и вернуть результат. В задаче две независимые уязвимости: 1. OOB read в прогрессивном превью: окно документа ограничивается клиентским X-Preview-Depth, а не реальным размером пикселя. Даёт утечку PIE и heap. 2. В RLE-декодере Targa из Boost.GIL: счётчик пикселей чанка не ограничивается остатком буфера → переполнение кучи вперёд. Эксплуатация: утечка → гроуминг кучи → переполнение во vtable объекта-фильтра → stack pivot → ROP → execve("/bin/sh").

## Objective

Reproduce the documented solution for Райтап: image-viewer (PWN, Boost.GIL) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Разведка бинаря
- 1. Разведка бинаря (command 2)
- 2. Протокол `POST /process
- 3. Реверс обработчика

## Tools

python, checksec, strings, file

## Phases

### analysis: 1. Разведка бинаря

Защиты (checksec): Сборка дополнительно чистится: -DNDEBUG -DBOOST_DISABLE_ASSERTS (чтобы assert()-сообщения с FILE не тащили пути Boost в .rodata), затем strip --strip-all и objcopy, убирающий .comment, .note.gnu.build-id, .note.stapsdt, .stapsdt.base. Строки, которые стоит найти сразу: Они дают протокол и намекают, где реверсить.

```bash
file public/service
ELF 64-bit LSB pie executable, x86-64, static-pie linked, stripped

ldd public/service
        statically linked
```

### analysis: 1. Разведка бинаря (command 2)

Защиты (checksec): Сборка дополнительно чистится: -DNDEBUG -DBOOST_DISABLE_ASSERTS (чтобы assert()-сообщения с FILE не тащили пути Boost в .rodata), затем strip --strip-all и objcopy, убирающий .comment, .note.gnu.build-id, .note.stapsdt, .stapsdt.base. Строки, которые стоит найти сразу: Они дают протокол и намекают, где реверсить.

```bash
strings -a public/service | grep -E 'X-|/process|image-viewer'
# X-Filter, X-Preview-Size, X-Preview-Offset, X-Preview-Length,
# X-Preview-Depth, X-Scale, X-Gamma, X-Image, POST /process ...
```

### analysis: 2. Протокол `POST /process`

Ответ без окна превью: С окном превью — сырые байты окна в теле, Content-Type: image/x-tga. Именно этот канал и используется для утечки (снаружи выглядит как «сервис вернул картинку»).

Documented artifact:
POST /process HTTP/1.1
Host: x
Content-Length: 
X-Filter: gray | warm
X-Preview-Size:        # размер двух scratch-буферов
X-Scale:             # аргумент фильтра
X-Gamma:             # аргумент фильтра
X-Preview-Offset:      # окно превью: начало (байты)
X-Preview-Length:      # окно превью: длина (байты)
X-Preview-Depth:       # заявленная битность вывода

**Expected:** HTTP/1.1 200 OK
X-Image: x

### analysis: 3. Реверс обработчика

handle_connection (после strip ищем по строкам X-Preview-* и восстанавливаем): 1. читает заголовки (побайтово); 2. парсит Content-Length, X-Filter, X-Preview-Size, X-Scale, X-Gamma, X-Preview-Offset, X-Preview-Length, X-Preview-Depth; 3. читает тело (TGA) в буфер фиксированного размера; 4. создаёт render job: void* scratch_lo = malloc(preview); // preview = X-Preview-Size void* scratch_hi = malloc(preview); Filter* filter = make_filter(name, scratch_lo, scratch_hi); // new, 0x190 free(scratch_hi

```cpp
struct Filter {
    virtual ~Filter();
    virtual void apply(int width, int height) = 0;
    char opts[0x180];          // сюда make_filter кладёт scratch_lo/scratch_hi
};
```

### analysis: 4. Уязвимость №1 — OOB read в превью (неверный размер окна)

Код окна превью (упрощённо): Проверка off + len <= frame есть и внутренне согласована, поэтому выглядит безопасно. Но frame считается по клиентскому X-Preview-Depth, а реальный буфер декодера — всегда width*height*3 (rgb8). Для 76×1: реальный буфер 76*1*3 = 228. Если клиент заявит X-Preview-Depth: 64, то depth_bytes = 8, frame = 1 * 76*8 = 608. То есть читаем за концом буфера — в объект-фильтр. Запрос утечки: Тело ответа (120 байт) начинается с объекта-фильтра: Отсюда (см. §6): Почему утечка вал

```cpp
long depth_bytes = preview_depth > 0 ? (preview_depth + 7) / 8 : 3; // от клиента
long stride = (long)width * depth_bytes;
long frame  = (long)height * stride;      // размер кадра — НЕВЕРНЫЙ
if( off  frame ) len = (off < frame) ? frame - off : 0;
for( long i = 0; i < len; ++i )
    winbuf[i] = pix[off + i];
```

**Expected:** off = 0x1e0 = 480, len = 120  ->  off+len = 600   читаем [480 .. 600)  = OOB read

### analysis: 4. Уязвимость №1 — OOB read в превью (неверный размер окна) (command 2)

Код окна превью (упрощённо): Проверка off + len <= frame есть и внутренне согласована, поэтому выглядит безопасно. Но frame считается по клиентскому X-Preview-Depth, а реальный буфер декодера — всегда width*height*3 (rgb8). Для 76×1: реальный буфер 76*1*3 = 228. Если клиент заявит X-Preview-Depth: 64, то depth_bytes = 8, frame = 1 * 76*8 = 608. То есть читаем за концом буфера — в объект-фильтр. Запрос утечки: Тело ответа (120 байт) начинается с объекта-фильтра: Отсюда (см. §6): Почему утечка вал

Documented artifact:
X-Filter: gray
X-Preview-Size: 228
X-Preview-Offset: 480
X-Preview-Length: 120
X-Preview-Depth: 64

**Expected:** off = 0x1e0 = 480, len = 120  ->  off+len = 600   читаем [480 .. 600)  = OOB read

### analysis: 4. Уязвимость №1 — OOB read в превью (неверный размер окна) (command 3)

Код окна превью (упрощённо): Проверка off + len <= frame есть и внутренне согласована, поэтому выглядит безопасно. Но frame считается по клиентскому X-Preview-Depth, а реальный буфер декодера — всегда width*height*3 (rgb8). Для 76×1: реальный буфер 76*1*3 = 228. Если клиент заявит X-Preview-Depth: 64, то depth_bytes = 8, frame = 1 * 76*8 = 608. То есть читаем за концом буфера — в объект-фильтр. Запрос утечки: Тело ответа (120 байт) начинается с объекта-фильтра: Отсюда (см. §6): Почему утечка вал

```python
base   = u64(body, 0) - 0x206d90   # _ZTV10GrayFilter + 0x10
filter = u64(body, 8) + 0x1e0      # scratch_lo + 0x1e0
```

**Expected:** off = 0x1e0 = 480, len = 120  ->  off+len = 600   читаем [480 .. 600)  = OOB read

### analysis: 5. Уязвимость №2 — OOB write в Targa RLE

read_rle_data (Boost.GIL): Проверка pixel < image_size стоит только на границе чанков. Последний чанк, начавшийся у конца буфера, пишет за него до 128*bpp - остаток байт. Для 24 bpp максимум ≈ 383 байта, содержимое полностью из файла (raw-чанк). Это переполнение вперёд — идеально, чтобы достать следующий чанк кучи.

```cpp
size_t image_size = width * height * bytes_per_pixel;
byte_vector_t image_data(image_size);

for (size_t pixel = 0; pixel < image_size; ) {
    uint8_t c = read_uint8();
    if (c & 0x80) {                       // run-чанк
        uint8_t chunk_length = c - 127;   // 1..128
        for (i = 0; i < chunk_length; ++i, pixel += bpp)
            memcpy(&image_data[pixel], pixel_data, bpp);  // без проверки
    } else {                              // raw-чанк
        uint8_t chunk_length = c + 1;     // 1..128
        size_t n = chunk_length * bpp;
        read(&image_data[pixel], n);      // без проверки, произвольные байты
        pixel += n;
    }
}
```

### analysis: 6. Heap grooming

Берём TGA type 10, 24 bpp, 76×1: X-Preview-Size: 228, значит оба scratch-буфера — тоже 0xf0. Порядок аллокаций (зафиксирован noinline-фабрикой): После free: tcache[0xf0] = lo -> hi. Декодирование: img.recreate() аллоцирует буфер назначения D (228 → 0xf0) → берёт lo; read_rle_data аллоцирует image_data (228 → 0xf0) → берёт hi. Итоговая раскладка: image_data лежит непосредственно под объектом-фильтром, поэтому переполнение попадает в vptr.

Documented artifact:
image_size = 76*1*3 = 228 = 0xe4
chunk      = request2size(228) = 0xf0 (240)

### analysis: 6. Heap grooming (command 2)

Берём TGA type 10, 24 bpp, 76×1: X-Preview-Size: 228, значит оба scratch-буфера — тоже 0xf0. Порядок аллокаций (зафиксирован noinline-фабрикой): После free: tcache[0xf0] = lo -> hi. Декодирование: img.recreate() аллоцирует буфер назначения D (228 → 0xf0) → берёт lo; read_rle_data аллоцирует image_data (228 → 0xf0) → берёт hi. Итоговая раскладка: image_data лежит непосредственно под объектом-фильтром, поэтому переполнение попадает в vptr.

Documented artifact:
malloc lo (0xf0)      -> L
 malloc hi (0xf0)      -> L+0xf0
 new Filter (0x190)    -> L+0x1e0
 free(hi); free(lo)

### analysis: 6. Heap grooming (command 3)

Берём TGA type 10, 24 bpp, 76×1: X-Preview-Size: 228, значит оба scratch-буфера — тоже 0xf0. Порядок аллокаций (зафиксирован noinline-фабрикой): После free: tcache[0xf0] = lo -> hi. Декодирование: img.recreate() аллоцирует буфер назначения D (228 → 0xf0) → берёт lo; read_rle_data аллоцирует image_data (228 → 0xf0) → берёт hi. Итоговая раскладка: image_data лежит непосредственно под объектом-фильтром, поэтому переполнение попадает в vptr.

Documented artifact:
D = lo (0xf0)      image_data = hi (0xf0)      Filter (0x190)
  +---------------+  +----------------------+  +----------------+
  |  228 байт     |  |      228 байт        |  | vptr | opts... |
  +---------------+  +----------------------+  +----------------+
        ^ база окна превью   ^ сюда пишет RLE-переполнение
                               (фильтр сразу за hi)

### analysis: Раскладка потока RLE

Нужно довести pixel до image_size - 3 = 225 и затем дать raw-чанк: raw[0] пишется в image_data[225]. Объект-фильтр находится в image_data + 0xf0 = image_data + 240, значит: raw[7:15] = размер чанка фильтра 0x191 (0x190 | PREV_INUSE) — чтобы не сломать кучу; raw[15] = Filter[0] = новый vptr.

Documented artifact:
run-чанк  0xCA  (=202) : chunk_length = 75 px = 225 байт  -> pixel = 225
raw-чанк  0x7F  (=127) : chunk_length = 128 px = 384 байта

**Expected:** raw[15 + k]  соответствует  Filter[k]

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `pwn/image-viewer/solve/README.md`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/pwn/image-viewer/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
