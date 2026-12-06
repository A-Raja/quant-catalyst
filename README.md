# Grok Grounding SDK — Deterministic Numeric Verification for Structured LLM Outputs

[![CI](https://github.com/A-Raja/grok-grounding-sdk/actions/workflows/ci.yml/badge.svg)](https://github.com/A-Raja/grok-grounding-sdk/actions/workflows/ci.yml)

> **Notice:** Proprietary quantitative models, factor definitions, scoring formulas, and live execution engines are maintained in a **private repository**. This public repository presents a sanitized document-verification preview and open-sources the **xAI Grok 4.7 Structured Extraction & Deterministic Numeric Grounding SDK**.

---

## System Interface Preview (Sanitized Synthetic Demo Data)

![Sanitized Grounding Console Preview](docs/images/quant_terminal_demo.png)

---

## Architecture

```mermaid
flowchart LR
    A["Long-Form Documents & Filings"] --> B["Parser & Pre-Filter"]
    B --> C["xAI Grok 4.7 Structured JSON Extractor"]
    C --> D["Deterministic Numeric Grounding Layer (grok_structured_client.py)"]
    D --> E["Multi-GPU Batch Queue"]
    E --> F["Verified Downstream Store"]
```

---

## Quick Start & Tests (`grok_structured_client.py`)

Zero external `pip` dependencies (Python Standard Library only):

```bash
python -m unittest discover -s tests -v
```

```python
from grok_structured_client import extract_grounded_json

result = extract_grounded_json(
    document_text="Annual report excerpt: Backlog stands at 1,420 units.",
    schema_instructions='Return JSON: {"backlog_units": number_or_null}',
    numeric_fields=["backlog_units"],
)
print(result["grounding_verified"])
```
