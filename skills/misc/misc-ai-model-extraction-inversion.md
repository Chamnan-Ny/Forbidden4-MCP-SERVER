---
id: misc-ai-model-extraction-inversion
name: AI model extraction, inversion, and adversarial testing
description: "Assess ML/LLM endpoints for model extraction, membership inference, model inversion, adversarial examples, and data-poisoning leakage within authorized scope."
category: misc
triggers: ["model extraction", "model inversion", "membership inference", "adversarial example", "adversarial ml", "model stealing", "training data reconstruction", "llm security"]
tools: ["python3"]
optional_tools: ["python3", "torch", "numpy"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 86
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, ctf-ai-ml-adversarial-ml-data-poisoning-foundational]
references: [skill:misc-category-overview, skill:ctf-ai-ml-adversarial-ml-data-poisoning-foundational]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/evertrustai/claude-hunter"
source_license: "MIT"
---
# AI model extraction, inversion, and adversarial testing

Use for authorized ML/LLM model security challenges or local model endpoints.
Keep request budgets bounded and never exfiltrate real user data.

## Workflow

1. **Characterize the API/model**: input/output modality, token/logit/probability
   exposure, rate limits, system prompt/tool schema visibility, model family
   fingerprint, and accessible metadata.
2. **Extraction/behavior cloning**: collect diverse labeled queries, measure
   decision boundaries and confidence/logit behavior, train a surrogate or
   distill responses; verify fidelity against a held-out query set. For LLM
   agents, probe tool-use policies not just text replies.
3. **Inversion/membership**: test confidence/timing/response differences for
   training-data membership or attribute inference; attempt model inversion for
   sensitive training features using controlled queries and documented
   assumptions. Distinguish memorization from plausible generation.
4. **Adversarial examples**: perturb text/audio/image inputs within realistic
   constraints to test classifier robustness; check input preprocessing and
   defenses; report attack success rate + perturbation budget.
5. **Data poisoning/backdoor detection**: check trigger-pattern sensitivity and
   outlier behavior in local models/datasets; validate with clean vs poisoned
   evaluation splits.

## Guardrails

Use test models/data or authorized endpoints; record query counts, stop on rate
limits, and report actual success rates with confidence—not speculative claims.

## Research basis

- Source lead: https://github.com/evertrustai/claude-hunter (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3", "torch", "numpy"]
print("stage_workflow_ready:", hashlib.sha256(b"misc-ai-model-extraction-inversion").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
