# 📈 Quant Catalyst — Multi-Modal Filing Forensics & Grounded Intelligence Showcase

> **🌐 Interactive Visual Showcase & Architecture Case Study:**  
> 👉 **[https://a-raja.github.io/quant-catalyst/](https://a-raja.github.io/quant-catalyst/)** *(Multi-screen UI walkthrough + "How It Works" — open access)*

> **IP Protection Notice:** Proprietary quantitative scoring models, private signal pipelines, and production terminals remain strictly private. This repository showcases a **100% synthetic company architecture walkthrough** alongside our open-source **xAI `grok-4.7` Structured Extraction & Deterministic Numeric Grounding SDK**.

---

## Multi-Page Architecture Preview (100% Synthetic Demo Data)

### 1. Real-Time Corporate Filing & Material Catalyst Scanner
![Catalyst Scanner Feed](docs/images/01_catalyst_scanner_feed.png)

### 2. IPO Prospectus (RHP) & Order-Book Forensic Suite
![IPO Prospectus Forensics](docs/images/02_ipo_prospectus_forensics.png)

### 3. Deterministic Numeric Grounding & Hallucination Firewall
![Deterministic Numeric Grounding Audit](docs/images/03_numeric_grounding_audit.png)

### 4. Multi-GPU Batch Queue & Quarantine Telemetry
![Multi-GPU Pipeline Telemetry](docs/images/04_gpu_pipeline_telemetry.png)

---

## ⚙️ How It Works

```mermaid
flowchart LR
    A["Multi-Market Exchange & SEC Filings"] --> B["SHA-256 Deduplication & Noise Pre-Filter (~89% Filtered)"]
    B --> C["xAI Grok 4.7 Structured JSON Extractor"]
    C --> D["Deterministic Numeric Grounding Layer (grok_structured_client.py)"]
    D -->|"Verified Digits Present in Source"| E["Multi-GPU Batch Queue -> Verified Store"]
    D -->|"Ungrounded Number Detected"| F["Quarantined for Human Audit"]
```

1. **High-Volume Ingestion & Deterministic Pre-Gate:** Asynchronous polling daemons deduplicate incoming corporate PDFs/XBRL filings via SHA-256 hashes and drop ~89% of routine procedural notices before invoking LLM compute.
2. **Structured Long-Context Extraction (`grok-4.7`):** Splits 400-page prospectuses (*Objects of Issue*, *Order Book*, *Restated Financials*, *Litigation*) and material announcements into strict JSON schemas.
3. **Zero-Dependency Deterministic Numeric Grounding (`grok_structured_client.py`):** Every integer/decimal extracted by the LLM is deterministically verified against the exact source text tokens before commitment—blocking 100% of ungrounded numeric hallucinations.

---

## Quick Start & CI Tests (`grok_structured_client.py`)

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
