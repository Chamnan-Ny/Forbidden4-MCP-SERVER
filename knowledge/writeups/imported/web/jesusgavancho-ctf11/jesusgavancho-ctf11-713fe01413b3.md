# baby WAFfles order

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-611FFF24588C840A`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Challenges/Web/baby WAFfles order/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Web/baby%20WAFfles%20order/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xxe`
**Platform:** CTF 11
**Difficulty:** easy

## Description

Public ctf 11 write-up for baby WAFfles order.

## Concept

Public ctf 11 write-up for baby WAFfles order.

## Objective

Reproduce the documented solution for baby WAFfles order and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```php
food) 
                return json_encode([
                    'status' => 'danger',
                    'message' => 'You need to select a food option first'
                ]);
            return json_encode([
                'status' => 'success',
                'message' => "Your {$order->food} order has been submitted successfully."
            ]);
        }
        else if ($_SERVER['HTTP_CONTENT_TYPE'] === 'application/xml')
        {
            $order = simplexml_load_string($body, 'SimpleXMLElement', LIBXML_NOENT);
            if (!$order->food) return 'You need to select a food option first';
            return "Your {$order->food} order has been submitted successfully.";
        }
        else
        {
            return $router->abort(400);
        }
    }
}
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:

]>

    &xxe;

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Challenges/Web/baby WAFfles order/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Web/baby%20WAFfles%20order/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
