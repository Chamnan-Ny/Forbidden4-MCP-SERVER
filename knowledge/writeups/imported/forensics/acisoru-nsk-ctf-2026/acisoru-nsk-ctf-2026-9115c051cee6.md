# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49848FC8ED651885`
> Repository: acisoru/NSK-CTF-2026
> Original path: forensic/Hidden_stream/solve/exploit.py
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/forensic/Hidden_stream/solve/exploit.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

!/usr/bin/env python3 # Загружаем пакеты # Ищем маркеры

## Concept

!/usr/bin/env python3 # Загружаем пакеты # Ищем маркеры

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- forensics
- Python

## Tools

python, file

## Phases

### analysis: Review the documented script

!/usr/bin/env python3 # Загружаем пакеты # Ищем маркеры

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
from scapy.all import *
import argparse

def decode_flag_from_pcap(pcap_file):
    """
    Декодирует флаг из pcap файла
    Ищет маркеры flag start и flag end, извлекает биты из TCP пакетов между ними
    """
    print(f"[+] Анализ файла: {pcap_file}")

    # Загружаем пакеты
    packets = rdpcap(pcap_file)
    print(f"[+] Всего пакетов: {len(packets)}")

    # Ищем маркеры
    start_index = None
    end_index = None
    target_ip = None
    target_port = None

    for i, pkt in enumerate(packets):
        if TCP in pkt and Raw in pkt:
            try:
                payload = pkt[Raw].load.decode('utf-8', errors='ignore')

                if payload == "flag start":
                    start_index = i
                    target_ip = pkt[IP].dst
                    target_port = pkt[TCP].dport
                    print(f"[+] Найден маркер START на пакете {i}")
                    print(f"[+] Целевой IP: {target_ip}:{target_port}")

                elif payload == "flag end":
                    end_index = i
                    print(f"[+] Найден маркер END на пакете {i}")

            except:
                pass

    if start_index is None:
        print("[-] Маркер 'flag start' не найден!")
        return None

    if end_index is None:
        print("[-] Маркер 'flag end' не найден!")
        return None

    # Собираем биты из пакетов между маркерами
    binary_string = ""
    packet_count = 0

    print("\n[+] Чтение пакетов между маркерами:")

    for i in range(start_index + 1, end_index):
        pkt = packets[i]

        # Проверяем что пакет TCP и идет на целевой IP/порт
        if TCP in pkt and pkt[IP].dst == target_ip and pkt[TCP].dport == target_port:
            packet_count += 1

            if Raw in pkt:
                binary_string += "1"
                print(f"  Пакет {i}: имеет данные -> 1")
            else:
                binary_string += "0"
                print(f"  Пакет {i}: пустой -> 0")

    print(f"\n[+] Обработано пакетов: {packet_count}")
    print(f"[+] Бинарная строка: {binary_string}")

    # Конвертируем бинарную строку в текст
    flag = ""
    for i in range(0, len(binary_string), 8):
        byte = binary_string[i:i + 8]
        if len(byte) == 8:
            try:
                char = chr(int(byte, 2))
                if char.isprintable() or char == '\n':
                    flag += char
                else:
                    flag += f"\\x{int(byte, 2):02x}"
            except:
                flag += "?"

    print(f"\n[+] Декодированный флаг: {flag}")

    # Проверка формата
    if flag.startswith("<REDACTED_FLAG>"):
        print("[+] Флаг имеет правильный формат!")
    else:
        print("[!] Флаг не в формате nskctf{...}, но это может быть и задумано")

    return flag

def main():
    parser = argparse.ArgumentParser(description="Декодер скрытого флага из TCP потока")
    parser.add_argument("-f", "--file", required=True, help="PCAP файл для анализа")
    parser.add_argument("-v", "--verbose", action="store_true", help="Подробный вывод")

    args = parser.parse_args()

    decode_flag_from_pcap(args.file)

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `forensic/Hidden_stream/solve/exploit.py`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/forensic/Hidden_stream/solve/exploit.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
