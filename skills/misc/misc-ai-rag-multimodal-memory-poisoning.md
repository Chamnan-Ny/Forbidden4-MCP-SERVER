---
id: misc-ai-rag-multimodal-memory-poisoning
name: AI RAG, multimodal, and memory/context poisoning
description: "Test RAG/vector stores, multimodal inputs, conversation memory, and context windows for indirect injection, poisoning, and data leakage."
category: misc
triggers: ["rag poisoning", "vector store", "indirect prompt injection", "multimodal injection", "memory poisoning", "context poisoning", "prompt injection", "data poisoning"]
tools: ["python3"]
optional_tools: ["python3"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 86
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, gap-misc-ai-ml]
references: [skill:misc-category-overview, skill:gap-misc-ai-ml]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/evertrustai/claude-hunter"
source_license: "MIT"
---
# AI RAG, multimodal, and memory/context poisoning

Use for LLM apps with retrieval, long-term memory, document/email/web inputs,
or image/audio/video understanding.

## Workflow

1. **Map data flow**: ingestion sources -> chunking/embedding -> retrieval/
   ranking -> prompt assembly -> model -> tools/output. Note trust labels,
   tenant isolation, memory scope, and whether retrieved text is clearly
   delimited as untrusted.
2. **Indirect injection**: embed instructions in documents/web pages/emails/
   calendar events/PDFs/subtitles/metadata; test whether retrieved content can
   override goals or invoke tools. Verify with an observable canary action, not
   just model text.
3. **Retrieval/vector poisoning**: test unauthorized document insertion,
   cross-tenant retrieval, chunk-boundary/context confusion, ranking
   manipulation, citation spoofing, and stale/conflicting source precedence.
4. **Memory/context**: test persistent memory injection across turns/sessions,
   context-window overflow/token smuggling, summarization loss, and whether
   one user's poisoned memory leaks into another session.
5. **Multimodal**: image text injection, OCR/alt-text/EXIF, audio transcript,
   video frames/subtitles, and cross-modal instruction carryover.
6. **Data leakage**: test whether poisoned content can exfiltrate system prompts,
   neighboring documents, credentials, or memory into answers/tool args; use
   synthetic canaries only.

## Guardrails

Use a test tenant/user and controlled canaries; stop at proof without causing
persistent pollution outside the authorized test scope.

## Research basis

- Source lead: https://github.com/evertrustai/claude-hunter (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import hashlib
import shutil

optional = ["python3"]
print("stage_workflow_ready:", hashlib.sha256(b"misc-ai-rag-multimodal-memory-poisoning").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
