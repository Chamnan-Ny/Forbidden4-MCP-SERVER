# Captcha Revenge (Web)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF3BFF36A2F98D19`
> Repository: p4-team/ctf
> Original path: 2018-03-18-backdoor-ctf/web_captcha/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-18-backdoor-ctf/web_captcha/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2018 03 18 Backdoor CTF
**Difficulty:** 

## Description

Public 2018 03 18 backdoor ctf write-up for Captcha Revenge (Web).

## Concept

Public 2018 03 18 backdoor ctf write-up for Captcha Revenge (Web).

## Objective

Reproduce the documented solution for Captcha Revenge (Web) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, git

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
Can y0u print something out of this brain-fucking c0de?
++++++++++[ > ++++++ .[-]++++++++++[ > ++++++ +++.[-]++++++++++[ > +++++++++++ ++.[-]++++++++++[ > ++++++++++ ++++.[-]++++++++++[ > +++++++++++ ++.[-]++++++++++[ > + .[-]++++++++++[ > +++ ++.[-]++++++++++[ > +++ ++.[-]++++++++++[ > +++ ++.[-]++++++++++[ > +++ ++.[-]++++++++++[ > +++ ++++++.[-]++++++++++[ > ++++++++++ +.[-]++++++++++[ > ++++++++++++ .[-]++++++++++[ > +++++++++++ ++.[-]++++++++++[ > +++ ++.[-]++++++++++[ > ++++++ +.[-]++++++++++[ > +++ ++.[-]++++++++++[ > +++++ +.[-]++++++++++[ > +++++ +++.[-]++++++++++[ > ++++ ++++++++.[-]++++++++++[ > +++++ +++++.[-]++++++++++[ > +++++ ++.[-]++++++++++[ > ++++ ++.[-]++++++++++[ > +++++ +++++++.[-]++++++++++[ > +++++ +.[-]++++++++++[ > +++++ +++++.[-]++++++++++[ > +++++ .[-]++++++++++[ > +++++ +.[-]++++++++++[ > ++++ +++.[-]++++++++++[ > +++++ ++++++.[-]++++++++++[ > +++++ +.[-]++++++++++[ > +++++ .[-]++++++++++[ > +++++ ++.[-]++++++++++[ > ++++ +++++++++.[-]++++++++++[ > ++++ +++.[-]++++++++++[ > +++++ <

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def evaluate_brainfuck(code):
    some_code = brainfuck.evaluate(code)
    bf = re.findall(r"exp = (.*)\n", some_code)[0]
    return str(eval(bf)) # let's hope they won't send anything nasty...
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```php
function is_clean($input){
	if (preg_match("/SESSION/i", $input)){//no seesion variable alteration
		bad_hacking_penalty();
		return false;
	}
	if (preg_match('/(base64_|eval|system|shell_|exec|php_)/i', $input)){//no coomand injection 
		bad_hacking_penalty();
		return false;
	}
	if (preg_match('/(file|echo|die|print)/i', $input)){//no file access
		bad_hacking_penalty();
		return false;
	}
	if (preg_match("/(or|\|)/", $input)){//Be brave use AND
		bad_hacking_penalty();
		return false;
	}
	if (preg_match('/(flag)/i', $input)){//don't take shortcuts
		bad_hacking_penalty();
		return false;
	}
	//clean input
	return true;
}
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```php
function random_string(){
	$captcha_file = "xxxxxxxx";
	$random_index = rand(0, 999);
	$i = 1;
	foreach(file($captcha_file) as $line) {
   		if ($i == $random_index) return $line;
   		$i++;
	}
}
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
def download_captchas():
    url = "http://{target_ip}:13335/"
    we_have = {}
    for file in os.listdir("download"):
        with codecs.open("download/" + file, "rb") as input_file:
            we_have[input_file.read()] = file
    while len(we_have) < 1000:
        r = requests.get(url)
        id = re.findall("source src=gen_cap/(.*) type=", r.text)[0]
        answer = re.findall("e.g Type '(.+?)'", r.text)[0]
        b = requests.get(url + "gen_cap/" + id).content
        if b not in we_have:
            print("new one!", len(we_have))
            we_have[b] = answer
            with codecs.open("download/" + answer, "wb") as output_file:
                output_file.write(b)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-03-18-backdoor-ctf/web_captcha/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-03-18-backdoor-ctf/web_captcha/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
