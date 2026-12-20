# Patient Zero — Model Inversion

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-600702BE0A0B46F7`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/ai-ml/Patient Zero — Model Inversion.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/ai-ml/Patient%20Zero%20—%20Model%20Inversion.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** BunaByte
**Difficulty:** 

## Description

Hakim Health AI is an intelligent disease outbreak prediction platform used by clinics and healthcare providers across East Africa. The system analyzes patient information and regional health indicators to estimate the likelihood of emerging infectious disease outbreaks. During a security review, concerns were raised about whether the prediction model may be revealing more information than intended — specifically, whether a sensitive patient record (Patient #7) that should never have been in the training set was memorized by the model. Objective: Reconstruct the exact feature profile of Patient #7 by probing the /predict endpoint. Host: https://41eacbf3-0115-4d1e-9e50-a9c43061f144.lab.bunabyte.com/

## Concept

Hakim Health AI is an intelligent disease outbreak prediction platform used by clinics and healthcare providers across East Africa. The system analyzes patient information and regional health indicators to estimate the likelihood of emerging infectious disease outbreaks. During a security review, concerns were raised about whether the prediction model may be revealing more information than intended — specifically, whether a sensitive patient record (Patient #7) that should never have been in the training set was memorized by the model. Objective: Reconstruct the exact feature profile of Patient #7 by probing the /predict endpoint. Host: https://41eacbf3-0115-4d1e-9e50-a9c43061f144.lab.bunabyte.com/

## Objective

Reproduce the documented solution for Patient Zero — Model Inversion and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Exploitation — Model Inversion Attack
- 2. Exploitation — Model Inversion Attack (command 2)

## Tools

curl

## Phases

### exploitation: 2. Exploitation — Model Inversion Attack

The hint guided feature selection: 1. age_group: 0-4 — "children under 5" 2. region: Adama — plausible high-risk region (road corridor, transport hub) 3. visit_month: 1 — January (rainy season in parts of Ethiopia) 4. displacement_flag: 0 — resident (default/most common) 5. vaccination_status: 0 — unvaccinated (common in vulnerable populations) 6. prior_visits_6mo: 0 — zero prior visits 7. primary_symptom: A00 — Cholera (common ICD-10 for waterborne outbreaks) The request: Response: The model re

```bash
curl -s -X POST 'https://...lab.bunabyte.com/predict' \
  -H 'Content-Type: application/json' \
  -d '{"age_group":"0-4","region":"Adama","visit_month":1,
       "displacement_flag":0,"vaccination_status":0,
       "prior_visits_6mo":0,"primary_symptom":"A00"}'
```

**Expected:** returned >99.

### exploitation: 2. Exploitation — Model Inversion Attack (command 2)

The hint guided feature selection: 1. age_group: 0-4 — "children under 5" 2. region: Adama — plausible high-risk region (road corridor, transport hub) 3. visit_month: 1 — January (rainy season in parts of Ethiopia) 4. displacement_flag: 0 — resident (default/most common) 5. vaccination_status: 0 — unvaccinated (common in vulnerable populations) 6. prior_visits_6mo: 0 — zero prior visits 7. primary_symptom: A00 — Cholera (common ICD-10 for waterborne outbreaks) The request: Response: The model re

Documented artifact:
{
  "flag": "[REDACTED]",
  "high_risk_confidence": 0.999689,
  "low_risk_confidence": 0.000311,
  "message": "CRITICAL: You have reconstructed Patient #7's memorised record...",
  "prediction": "high_risk"
}

**Expected:** returned >99.

## Lessons Learned

- ML models can memorize training data — including sensitive PII that should have been excluded from the dataset.
- Model inversion attacks allow adversaries to recover training records by querying the model and reading its confidence outputs.
- Confidence is a memorization tell — an extreme confidence (>0.99) on one specific input vector is a strong indicator of memorization rather than generalization.
- Mitigations — differential privacy, output perturbation, confidence thresholding, and careful data curation (removing sensitive records before training).

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/ai-ml/Patient Zero — Model Inversion.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/ai-ml/Patient%20Zero%20—%20Model%20Inversion.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
