# Grok Quant Catalyst Engine — Architecture Showcase & Grounding SDK

[![CI](https://github.com/A-Raja/grok-quant-catalyst-engine/actions/workflows/ci.yml/badge.svg)](https://github.com/A-Raja/grok-quant-catalyst-engine/actions/workflows/ci.yml)

> **Notice:** Proprietary quantitative models, factor definitions, scoring formulas, and live trading strategies are maintained in a **private core repository**. This public showcase presents a sanitized architecture preview and open-sources the **xAI Grok 4.7 Structured Extraction & Deterministic Numeric Grounding SDK**.

---

## System Interface Preview (Sanitized Demo Data)

![Quant Terminal Sanitized Demo Preview](docs/images/quant_terminal_demo.png)

---

## System Topology

```mermaid
flowchart LR
    A["Corporate Filings & Public Market Feeds"] --> B["Document Parser & Pre-Filter"]
    B --> C["xAI Grok Structured Extractor (grok-4.7)"]
    C --> D["Deterministic Numeric Grounding Layer"]
    D --> E["Multi-GPU Batch Inference Worker Pool"]
    E --> F["Private Production Quant Terminal"]
```

---

## What This Public SDK Provides (`grok_structured_client.py`)

1. **Zero-Dependency `grok-4.7` Structured Client**:
   - Standard-library `urllib.request` client targeting `https://api.x.ai/v1/chat/completions` with strict `json_object` response format and optional live search context.
2. **Deterministic Numeric Anti-Hallucination Guardrail (`verify_numbers_grounded_in_text`)**:
   - Verifies programmatically that every numeric literal returned by the LLM literally exists inside the source document before downstream pipelines consume it.

---

## Quick Start & Tests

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
