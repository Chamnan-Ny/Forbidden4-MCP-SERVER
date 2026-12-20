# LLM Gateway Trust Boundaries

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5A6BFC5C88E35A6E`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-LLM-Gateway-Security.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-LLM-Gateway-Security.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

In the assessed LiteLLM version, UI login keys belonged to the litellm-dashboard team. Authorization classified a key as a UI token from that team identifier, regardless of the user's role. The UI route check then accepted any route beginning with an allowlisted prefix. As a result, the /config entry also matched the administrative /config/update handler. That handler required generic authentication but did not independently require PROXY_ADMIN, so a lower-privileged UI session crossed into configuration write access.[[1]](#references) This differs from a proxy/backend path-normalization mismatch: the authorization code and handler disagree about the authority of the *same* route.[[1]](#refe

## Concept

In the assessed LiteLLM version, UI login keys belonged to the litellm-dashboard team. Authorization classified a key as a UI token from that team identifier, regardless of the user's role. The UI route check then accepted any route beginning with an allowlisted prefix. As a result, the /config entry also matched the administrative /config/update handler. That handler required generic authentication but did not independently require PROXY_ADMIN, so a lower-privileged UI session crossed into configuration write access.[[1]](#references) This differs from a proxy/backend path-normalization mismatch: the authorization code and handler disagree about the authority of the *same* route.[[1]](#refe

## Objective

Reproduce the documented solution for LLM Gateway Trust Boundaries and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Guardrail registration can bypass a UI-only sandbox
- Admin pass-through routes can proxy cloud metadata

## Tools

python, file

## Phases

### exploitation: Guardrail registration can bypass a UI-only sandbox

A gateway's code-test path and code-registration path may have different validation. In LiteLLM before v1.82.0, the UI custom-guardrail test rejected dangerous syntax and executed with builtins = {}, but POST /guardrails compiled the submitted custom_code with exec(compile(...), exec_globals) without either check. Python inserts builtins into a globals dictionary that lacks builtins, so module-level imports and commands ran when the guardrail was registered, before any inference call. The later

Documented artifact:
POST /guardrails HTTP/1.1
Authorization: Bearer 
Content-Type: application/json

{
  "guardrail": {
    "guardrail_name": "probe",
    "litellm_params": {
      "guardrail": "custom_code", "mode": "pre_call", "default_on": true,
      "custom_code": "import os\nresult = os.popen('id').read()\ndef apply_guardrail(inputs, request_data, input_type):\n    return {'action': 'block', 'reason': result}"
    }
  }
}

### analysis: Admin pass-through routes can proxy cloud metadata

LiteLLM's pass-through endpoint feature lets an administrator configure an HTTP target and optionally append subpaths. Unlike the per-request user_config routing issue above, this requires configuration-write authority; the feature itself is intended to trust administrators. In the reported deployment, the target was not checked against private or link-local addresses.[[2]](#references)[[4]](#references) Before v1.83.0, ordinary authenticated keys could also reach /config/update because it lacke

**Expected:** POST /config/pass_through_endpoint HTTP/1.1
Authorization: Bearer 
Content-Type: application/json

{"path":"/meta","target":"http://{target_ip}/latest/","headers":{},"include_subpath":true}

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-LLM-Gateway-Security.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-LLM-Gateway-Security.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
