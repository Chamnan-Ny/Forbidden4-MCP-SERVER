# Базовый навык

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-29A5F0596B20BC73`
> Repository: AirP0WeR/alfactf2026-writeups
> Original path: basecamp/README.md
> Source: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/basecamp/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** Unknown
**Difficulty:** 

## Description

BaseCamp — образовательная платформа нового поколения для тех, кто покоряет вершины взрослой жизни. Курсы «Как сварить пельмени и не сжечь кухню», «Глажка: на случай важных переговоров», «Стирка: разделяй и властвуй» уже собрали тысячи зумеров, которые только начинают свой путь к бытовой самостоятельности. Среди курсов есть и один особенный, который заинтригует любого охотника на флаги. Попробуйте пройти курс полностью! Вложения: basecamp_e5a3db7.tar.gz

## Concept

Финальный эксплойт (exploit_v3.py) реализует эту атаку: Ключевые параметры: GROW_ROUNDS=30, GROW_PARALLEL=40 → ~1200 записей отзыва Размер файла заставляет сканирования IsRevoked() стабильно занимать >50ms Атака успешна в пределах 1-2 попыток после запуска дедлока Временная линия: Фаза 1 (рост файла): ~15-20 секунд Фаза 2 (запуск дедлока): Немедленно при следующей проверке отзыва Фаза 3 (извлечение флага): <5 секунд TTL OneTime токена: 10 секунд (достаточное окно)

## Objective

Reproduce the documented solution for Базовый навык and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Анализ уязвимости
- Анализ уязвимости (command 2)
- Proof of Concept

## Tools

python

## Phases

### analysis: Анализ уязвимости

Коренная причина: revocation/internal/service.go содержит критическое состояние гонки в методах CheckRevoked() и Revoke(): Проблема: 1. Когда файловый I/O занимает >50ms (большой файл отзывов), срабатывает таймаут select 2. Основная goroutine возвращается с ошибкой, но рабочая goroutine продолжает выполнение 3. Рабочий процесс завершает сканирование файла, удерживая блокировку store.mu 4. Рабочий процесс пытается ch <- revoked, но канал не имеет получателя (небуферизованный) → блокируется навсег

```go
func (s *Service) CheckRevoked(jti string) (bool, error) {
    ch := make(chan bool)  // НЕбуферизованный канал
    
    go func() {
        s.store.mu.Lock()
        defer s.store.mu.Unlock()
        revoked := s.store.IsRevoked(jti)
        ch <- revoked  // Блокируется навсегда, если нет получателя
    }()
    
    select {
    case result := <-ch:
        return result, nil
    case <-time.After(50 * time.Millisecond):  // Срабатывает таймаут
        return false, fmt.Errorf("check timeout")
    }
}
```

### analysis: Анализ уязвимости (command 2)

Коренная причина: revocation/internal/service.go содержит критическое состояние гонки в методах CheckRevoked() и Revoke(): Проблема: 1. Когда файловый I/O занимает >50ms (большой файл отзывов), срабатывает таймаут select 2. Основная goroutine возвращается с ошибкой, но рабочая goroutine продолжает выполнение 3. Рабочий процесс завершает сканирование файла, удерживая блокировку store.mu 4. Рабочий процесс пытается ch <- revoked, но канал не имеет получателя (небуферизованный) → блокируется навсег

```go
revoked, err := revClient.Check(c.Request.Context(), claims.JTI)
if err != nil {
    logger.Error("не удалось проверить отзыв токена", ...)  // Только логирует!
} else if revoked {
    c.AbortWithStatusJSON(http.StatusUnauthorized, ...)
    return
}
```

### analysis: Proof of Concept

Финальный эксплойт (exploit_v3.py) реализует эту атаку: Ключевые параметры: GROW_ROUNDS=30, GROW_PARALLEL=40 → ~1200 записей отзыва Размер файла заставляет сканирования IsRevoked() стабильно занимать >50ms Атака успешна в пределах 1-2 попыток после запуска дедлока Временная линия: Фаза 1 (рост файла): ~15-20 секунд Фаза 2 (запуск дедлока): Немедленно при следующей проверке отзыва Фаза 3 (извлечение флага): <5 секунд TTL OneTime токена: 10 секунд (достаточное окно)

```python
# Фаза 1: Увеличиваем файл отзывов
def grow_file(user_token: str) -> int:
    # Параллельные рабочие: request-access → vip token → использовать один раз → запускает отзыв
    # Повторить GROW_ROUNDS * GROW_PARALLEL раз
    
# Фазы 2 и 3: Цепная атака
def chain_attempt(user_token: str, attempt: int) -> str | None:
    # 1. Получить свежий OneTime VIP токен B
    # 2. Использовать B на /courses/4 → извлечь slug урока 16
    # 3. Доступ к /lessons/access/ с отозванным B → должен не сработать, но работает из-за дедлока
    # 4. Извлечь флаг из тела ответа
```

## Source

- Repository: `AirP0WeR/alfactf2026-writeups`
- Path: `basecamp/README.md`
- Commit: `102afb85e54e110ec842c864da9b7dbde45dfe9f`
- URL: https://github.com/AirP0WeR/alfactf2026-writeups/blob/102afb85e54e110ec842c864da9b7dbde45dfe9f/basecamp/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
