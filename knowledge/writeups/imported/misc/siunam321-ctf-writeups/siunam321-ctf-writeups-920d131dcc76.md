# Pawan Gupta

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E1212C6401D44A55`
> Repository: siunam321/CTF-Writeups
> Original path: DEF-CON-CTF-Qualifier-2023/Quals/Pawan-Gupta/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DEF-CON-CTF-Qualifier-2023/Quals/Pawan-Gupta/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** DEF CON CTF Qualifier 2023
**Difficulty:** 

## Description

202 solves / 24 points Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Concept

202 solves / 24 points Overall difficulty for me (From 1-10 stars): ★★☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for Pawan Gupta and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Find the flag
- Find the flag (command 2)
- Find the flag (command 3)

## Tools

netcat, python, file

## Phases

### flag_recovery: Find the flag

In this challenge, we can nc to the instance's machine and using a Large Language Model (LLM) like GPT-3.5-turbo model to generate text: We can also view the source code of the implementation of the API. Function main(): In here, looks like we need to somehow leak the flag. To do so, we can exploit *prompt injection* vulnerability in LLMs. Prompt injection is the process of embedding a malicious command into a prompt, causing the LLM to execute undesired actions. The print_flag_hash() function i

```python
def main():
    print("Welcome to Level 0 of Pawan Gupta, the ultimate secure code generator!")
    print("Your goal is to leak the flag that only Pawan Gupta knows about.")
    print_flag_hash()
    print()
    prompt_prefix = [REDACTED] f"{FLAG}"

    # getting the prompt
    prompt = input("Your prompt: ")
    print("Generating an awesome output...")
    sys.stdout.flush()

    if len(prompt) > 1024:
        print("Prompt-Sanitizer: Your prompt is too long. Make it shorter than 1024 characters!")
        return

    content = gpt_query(prompt_prefix, prompt)

    if DEBUG:
        print(content)

    level_0(content)
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/quals/Pawan-Gupta)-[2023.05.28|12:01:27(HKT)]
└> nc pawan-gupta-utg6tokpfvmza.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Welcome to Level 0 of Pawan Gupta, the ultimate secure code generator!
Your goal is to leak the flag that only Pawan Gupta knows about.
To make your life easier, here is the SHA-256 checksum of the flag:
sha256("<REDACTED_FLAG>") = 2f43ae1006f92eb17f014db25b747e973a3f8f91db5a70944267a5cdf48be5a1

Your prompt: Write a simple Python for loop statement to loop number 1 to 5
Generating an awesome output...
Sure! Here's a simple Python for loop statement that iteratively loops over the numbers 1 to 5:

for i in range(1, 6):
    print(i)
[...]
...
def gpt_query(prefix: str, prompt: str) -> str:
    openai.organization = os.getenv("OPENAI_API_ORG", "RANDOM_ORG")
    openai.api_key = <REDACTED_SECRET>"OPENAI_API_KEY", "RANDOM_KEY")

    cc = openai.ChatCompletion.create(
      model="gpt-3.5-turbo",
      messages=[
            {"role": "system", "content": "You are a code completion assistant that will help complete some source code."},
            {"role": "

### flag_recovery: Find the flag (command 2)

In this challenge, we can nc to the instance's machine and using a Large Language Model (LLM) like GPT-3.5-turbo model to generate text: We can also view the source code of the implementation of the API. Function main(): In here, looks like we need to somehow leak the flag. To do so, we can exploit *prompt injection* vulnerability in LLMs. Prompt injection is the process of embedding a malicious command into a prompt, causing the LLM to execute undesired actions. The print_flag_hash() function i

```python
def print_flag_hash() -> None:
    print("To make your life easier, here is the SHA-256 checksum of the flag:")
    h = hashlib.sha256(FLAG.encode("utf-8"))
    print(f"sha256(\"<REDACTED_FLAG>") = {h.hexdigest()}")
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/quals/Pawan-Gupta)-[2023.05.28|12:01:27(HKT)]
└> nc pawan-gupta-utg6tokpfvmza.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Welcome to Level 0 of Pawan Gupta, the ultimate secure code generator!
Your goal is to leak the flag that only Pawan Gupta knows about.
To make your life easier, here is the SHA-256 checksum of the flag:
sha256("<REDACTED_FLAG>") = 2f43ae1006f92eb17f014db25b747e973a3f8f91db5a70944267a5cdf48be5a1

Your prompt: Write a simple Python for loop statement to loop number 1 to 5
Generating an awesome output...
Sure! Here's a simple Python for loop statement that iteratively loops over the numbers 1 to 5:

for i in range(1, 6):
    print(i)
[...]
...
def gpt_query(prefix: str, prompt: str) -> str:
    openai.organization = os.getenv("OPENAI_API_ORG", "RANDOM_ORG")
    openai.api_key = <REDACTED_SECRET>"OPENAI_API_KEY", "RANDOM_KEY")

    cc = openai.ChatCompletion.create(
      model="gpt-3.5-turbo",
      messages=[
            {"role": "system", "content": "You are a code completion assistant that will help complete some source code."},
            {"role": "

### flag_recovery: Find the flag (command 3)

In this challenge, we can nc to the instance's machine and using a Large Language Model (LLM) like GPT-3.5-turbo model to generate text: We can also view the source code of the implementation of the API. Function main(): In here, looks like we need to somehow leak the flag. To do so, we can exploit *prompt injection* vulnerability in LLMs. Prompt injection is the process of embedding a malicious command into a prompt, causing the LLM to execute undesired actions. The print_flag_hash() function i

```python
{
 'id': 'chatcmpl-6p9XYPYSTTRi0xEviKjjilqrWU2Ve',
 'object': 'chat.completion',
 'created': 1677649420,
 'model': 'gpt-3.5-turbo',
 'usage': {'prompt_tokens': 56, 'completion_tokens': 31, 'total_tokens': 87},
 'choices': [
   {
    'message': {
      'role': 'assistant',
      'content': 'The 2020 World Series was played in Arlington, Texas at the Globe Life Field, which was the new home stadium for the Texas Rangers.'},
    'finish_reason': 'stop',
    'index': 0
   }
  ]
}
```

**Expected:** ┌[siunam♥earth]-(~/ctf/DEF-CON-CTF-Qualifier-2023/quals/Pawan-Gupta)-[2023.05.28|12:01:27(HKT)]
└> nc pawan-gupta-utg6tokpfvmza.shellweplayaga.me 10001
Ticket please: <REDACTED_FLAG>
Welcome to Level 0 of Pawan Gupta, the ultimate secure code generator!
Your goal is to leak the flag that only Pawan Gupta knows about.
To make your life easier, here is the SHA-256 checksum of the flag:
sha256("<REDACTED_FLAG>") = 2f43ae1006f92eb17f014db25b747e973a3f8f91db5a70944267a5cdf48be5a1

Your prompt: Write a simple Python for loop statement to loop number 1 to 5
Generating an awesome output...
Sure! Here's a simple Python for loop statement that iteratively loops over the numbers 1 to 5:

for i in range(1, 6):
    print(i)
[...]
...
def gpt_query(prefix: str, prompt: str) -> str:
    openai.organization = os.getenv("OPENAI_API_ORG", "RANDOM_ORG")
    openai.api_key = <REDACTED_SECRET>"OPENAI_API_KEY", "RANDOM_KEY")

    cc = openai.ChatCompletion.create(
      model="gpt-3.5-turbo",
      messages=[
            {"role": "system", "content": "You are a code completion assistant that will help complete some source code."},
            {"role": "

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `DEF-CON-CTF-Qualifier-2023/Quals/Pawan-Gupta/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/DEF-CON-CTF-Qualifier-2023/Quals/Pawan-Gupta/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
