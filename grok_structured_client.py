#!/usr/bin/env python3
"""
grok_structured_client.py — Open-Source xAI Grok 4.7 Structured JSON Client
with Deterministic Numeric Grounding Verification.

Zero external dependencies (Python Standard Library only).
"""

import json
import os
import re
import urllib.error
import urllib.request
from typing import Any, Dict, List

XAI_API_URL = "https://api.x.ai/v1/chat/completions"
DEFAULT_MODEL = os.getenv("XAI_MODEL", "grok-4.7")


def verify_numbers_grounded_in_text(payload: Dict[str, Any], source_text: str, fields: List[str] = None) -> bool:
    """
    Deterministic Anti-Hallucination Guardrail:
    Checks that every numeric literal present in the selected structured JSON fields
    literally appears in `source_text` (ignoring comma separators).
    Returns True if all checked numbers are grounded, False if any ungrounded number is found.
    """
    normalized_source = source_text.replace(",", "")
    target_keys = fields if fields is not None else list(payload.keys())

    for key in target_keys:
        val = payload.get(key)
        if val is None:
            continue
        val_str = str(val).strip()
        if not val_str or val_str.upper().startswith("N/A"):
            continue
        nums = re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", val_str)
        for num in nums:
            if num.replace(",", "") not in normalized_source:
                return False
    return True


def extract_grounded_json(
    document_text: str,
    schema_instructions: str,
    numeric_fields: List[str] = None,
    model: str = DEFAULT_MODEL,
    live_search: bool = False,
) -> Dict[str, Any]:
    """
    Query xAI Grok (`grok-4.7`) for structured JSON extraction and attach
    a deterministic `grounding_verified` flag comparing numeric outputs to source text.
    """
    api_key = os.getenv("XAI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("XAI_API_KEY environment variable is required.")

    req_body: Dict[str, Any] = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Extract strictly verified fields as valid JSON. "
                    "Never interpolate or invent numbers absent from the source text."
                ),
            },
            {
                "role": "user",
                "content": f"{schema_instructions}\n\nSource Document:\n{document_text[:15000]}",
            },
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0.0,
    }
    if live_search:
        req_body["search_parameters"] = {"mode": "auto"}

    req = urllib.request.Request(
        XAI_API_URL,
        data=json.dumps(req_body).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
            "User-Agent": "GrokQuantShowcaseSDK/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            raw = json.loads(resp.read().decode("utf-8"))["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"xAI API HTTP {exc.code}: {exc.read().decode('utf-8', errors='replace')}") from exc

    parsed = json.loads(raw)
    parsed["grounding_verified"] = verify_numbers_grounded_in_text(
        parsed, document_text, fields=numeric_fields
    )
    return parsed
