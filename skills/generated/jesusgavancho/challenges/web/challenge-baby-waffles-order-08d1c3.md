---
id: challenge-baby-waffles-order-08d1c3
name: baby WAFfles order
description: Public ctf 11 write-up for baby WAFfles order.
category: web
triggers: [baby waffles order, xxe, ctf 11, baby, waffles, order]
tools: [file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-713fe01413b3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# baby WAFfles order

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-713fe01413b3.json` (`TECH-611FFF24588C840A`)
**Source validation:** `imported`

## When to use

- baby WAFfles order
- xxe
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

```bash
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

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: ]> &xxe;

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: <REDACTED_FLAG>

## Placeholders to review

`HTTP_CONTENT_TYPE`, `LIBXML_NOENT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
