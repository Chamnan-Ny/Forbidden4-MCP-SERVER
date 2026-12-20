---
id: web-python-pickle-pyyaml-deserialization
name: Python pickle, PyYAML, and joblib deserialization exploitation
description: "Identify unsafe Python deserialization sinks (pickle, PyYAML, marshal, joblib, shelve, dill), analyze opcodes/tags, craft benign proof gadgets, and verify code execution in an authorized lab."
category: web
triggers: ["pickle", "pyyaml", "yaml load", "python deserialization", "joblib", "dill", "shelve", "reduce exploit", "stack_global", "python object apply"]
tools: ["python3"]
optional_tools: ["python3", "fickling", "pickletools", "pyyaml", "flask-unsign"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, challenge-python-yaml-deserialization-abc465]
references: [skill:web-category-overview, skill:challenge-python-yaml-deserialization-abc465]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://docs.python.org/3/library/pickle.html"
source_license: "Reference-documentation"
---
# Python pickle, PyYAML, and joblib deserialization exploitation

Use for Python web apps, CLI tools, cached blobs, or challenge attachments that deserialize untrusted data.

## Workflow

1. **Locate the sink and wrapper.** Search source/binaries for `pickle.load/loads`, `cPickle`, `_pickle`, `dill.loads`, `joblib.load`, `shelve.open`, `yaml.load`/`unsafe_load`/`full_load`, `marshal.loads`, `jsonpickle.decode`, and custom `__reduce__`/`__setstate__`. Check whether data is base64/hex/zlib/gzip/session-cookie encoded and whether a secret signing key/guard exists.
2. **Analyze the payload format.** Use `pickletools.dis` to inspect opcodes (`\x80` protocol header, `GLOBAL`, `STACK_GLOBAL`, `REDUCE`, `BUILD`, `NEWOBJ`, `INST`) and identify classes/functions. For YAML inspect tags such as `!!python/object/apply`, `!!python/object/new`, `!!python/name`; ensure the loader is unsafe (`yaml.load` without SafeLoader). For joblib/shelve recognize nested pickle/marshal and numpy array wrappers.
3. **Craft a safe proof gadget.** Replace/append a `__reduce__` returning a controlled callable and arguments (e.g., `builtins.print` or a file read/write marker) to prove execution without harming the environment. In CTF challenges, use the gadget to read the flag path, execute a controlled command, or return a marker; work in the sandbox and respect all authorization limits. If a restricted unpickler allowlist exists, look for allowed classes with side-effectful methods or bypasses.
4. **Deliver through the real sink.** Encode the payload exactly as the application expects (cookie/body/upload/config), send it to the authorized target or run the provided loader locally, and capture the output/callback. Check for WAF/filter constraints on characters and opcodes; use protocol variants/`STACK_GLOBAL` or class path shuffling if naively blocked.
5. **Verify and document.** Show the executed proof, output path, or flag marker; save payload hex/base64, opcode disassembly, sink file/line, and request/response. Recommend `SafeLoader`, JSON, or allowlisted unpickling with signature/HMAC.

## Guardrails

Never deserialize untrusted payloads on your host; use the solver sandbox. Only exploit authorized lab targets.

## Research basis

- Primary reference: https://docs.python.org/3/library/pickle.html and https://pyyaml.org/wiki/PyYAMLDocumentation
- Secondary reference: https://docs.python.org/3/library/pickletools.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
text = data.decode("utf-8", errors="ignore")
pickle_sig = data[:1] in {b"\x80"} and len(data) > 1 and data[1] in {2, 3, 4, 5}
yaml_tags = [tag for tag in ["!!python/object/apply", "!!python/object/new", "!!python/name", "!!python/module"] if tag in text]
marks = [term for term in ["pickle", "yaml.load", "joblib", "shelve", "dill", "__reduce__", "cPickle"] if term in text]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "pickle_header:", pickle_sig, "yaml_tags:", yaml_tags, "marks:", marks)
print("next: pickletools.dis / inspect source sink / wrap in expected encoding / use sandbox proof gadget")
```
