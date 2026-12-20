# DigitalArt Gallery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-028659234ACA7A3E`
> Repository: layer7-kr/SSD-CTF-2025-Challenges
> Original path: WEB/DigitalArt_Gallery/exploit/README.md
> Source: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/WEB/DigitalArt_Gallery/exploit/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `deserialization`
**Platform:** SSD CTF 2025 Challenges
**Difficulty:** 

## Description

PHP Phar Deserialization 취약점을 활용한 웹 해킹 문제입니다. phar 파일의 메타데이터는 직렬화된 형태로 저장되며, 파일이 파싱될 때 자동으로 역직렬화가 발생합니다. 이 과정에서 call_user_func() 함수를 악용하여 임의 명령어를 실행할 수 있습니다.

## Concept

PHP Phar Deserialization 취약점을 활용한 웹 해킹 문제입니다. phar 파일의 메타데이터는 직렬화된 형태로 저장되며, 파일이 파싱될 때 자동으로 역직렬화가 발생합니다. 이 과정에서 call_user_func() 함수를 악용하여 임의 명령어를 실행할 수 있습니다.

## Objective

Reproduce the documented solution for DigitalArt Gallery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. 취약점 분석

## Tools

python, file

## Phases

### analysis: 1. 취약점 분석

gallery.php에서 발견되는 취약한 클래스: index.php의 큐레이터 모드에서 phar:// 프로토콜을 사용하여 파일 분석을 수행합니다.

```php
class ExhibitionCurator {
    public $command = 'log_exhibition';
    public $message = 'New artwork added to gallery';
    public $special_access = false;
    
    function __destruct() {
        if ($this->special_access) {
            if (function_exists($this->command)) {
                call_user_func($this->command, $this->message);
            }
        }
    }
}
```

## Source

- Repository: `layer7-kr/SSD-CTF-2025-Challenges`
- Path: `WEB/DigitalArt_Gallery/exploit/README.md`
- Commit: `3efa3324bccffbbee1931429cf17e8f29063f47c`
- URL: https://github.com/layer7-kr/SSD-CTF-2025-Challenges/blob/3efa3324bccffbbee1931429cf17e8f29063f47c/WEB/DigitalArt_Gallery/exploit/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
