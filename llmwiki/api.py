from __future__ import annotations

import hashlib
import json
import re
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

import requests
from json_repair import repair_json


class CachedHTTP:
    def __init__(self, cache_dir: Path, timeout: int = 180):
        self.cache_dir = cache_dir
        self.timeout = timeout
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def post_json(
        self,
        url: str,
        headers: Dict[str, str],
        payload: Dict[str, Any],
        cache_namespace: str,
        attempts: int = 7,
    ) -> Dict[str, Any]:
        safe_headers = {k: v for k, v in headers.items() if k.lower() != "authorization"}
        key_material = json.dumps(
            {"url": url, "headers": safe_headers, "payload": payload},
            ensure_ascii=False,
            sort_keys=True,
        )
        key = hashlib.sha256(key_material.encode()).hexdigest()
        cache_path = self.cache_dir / cache_namespace / f"{key}.json"
        if cache_path.exists():
            return json.loads(cache_path.read_text())
        last_error: Optional[Exception] = None
        for attempt in range(attempts):
            try:
                response = requests.post(
                    url, headers=headers, json=payload, timeout=self.timeout
                )
                response.raise_for_status()
                data = response.json()
                cache_path.parent.mkdir(parents=True, exist_ok=True)
                cache_path.write_text(json.dumps(data, ensure_ascii=False) + "\n")
                return data
            except (requests.RequestException, ValueError) as exc:
                last_error = exc
                response = getattr(exc, "response", None)
                status = getattr(response, "status_code", 0) or 0
                if 400 <= status < 500 and status != 429:
                    detail = ""
                    try:
                        detail = str(response.json().get("error", response.text))[:500]
                    except Exception:
                        detail = str(getattr(response, "text", ""))[:500]
                    raise RuntimeError(f"POST rejected with HTTP {status}: {detail}") from exc
                if attempt + 1 < attempts:
                    retry_after = 0.0
                    if status == 429 and response is not None:
                        try:
                            retry_after = float(response.headers.get("Retry-After", 0) or 0)
                        except (TypeError, ValueError):
                            retry_after = 0.0
                    delay = retry_after if retry_after > 0 else 2**attempt
                    time.sleep(max(1.0, min(delay, 60.0)))
        response = getattr(last_error, "response", None)
        status = getattr(response, "status_code", 0) or 0
        detail = ""
        if response is not None:
            try:
                detail = str(response.json().get("error", response.text))[:500]
            except Exception:
                detail = str(getattr(response, "text", ""))[:500]
        raise RuntimeError(
            f"POST failed after {attempts} attempts: {url}: HTTP {status}: {detail or last_error}"
        ) from last_error


class DeepSeekClient:
    def __init__(self, api_key: str, base_url: str, cache_dir: Path):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.http = CachedHTTP(cache_dir, timeout=300)

    def chat_json(
        self,
        model: str,
        system: str,
        user: str,
        cache_namespace: str,
        temperature: float = 0.1,
        max_tokens: int = 8192,
    ) -> Dict[str, Any]:
        payload: Dict[str, Any] = {
            "model": model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
            "response_format": {"type": "json_object"},
        }
        data = self.http.post_json(
            f"{self.base_url}/chat/completions",
            {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
            payload,
            cache_namespace,
        )
        content = data["choices"][0]["message"]["content"]
        if not (content or "").strip():
            # Reasoning models can consume the whole output allowance in
            # reasoning_content and leave the final JSON empty.  Retry with an
            # explicit compact-final constraint; the changed payload has its own
            # cache key, so a bad cached response cannot poison future runs.
            retry_payload = dict(payload)
            retry_payload["messages"] = list(payload["messages"]) + [
                {
                    "role": "user",
                    "content": "请将内部推理控制在较短范围内，并务必在输出预算内给出紧凑的最终 JSON。",
                }
            ]
            data = self.http.post_json(
                f"{self.base_url}/chat/completions",
                {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
                retry_payload,
                f"{cache_namespace}-final-retry",
            )
            content = data["choices"][0]["message"]["content"]
        if not (content or "").strip():
            raise RuntimeError("Model returned no final JSON content")
        try:
            return json.loads(content)
        except json.JSONDecodeError:
            start, end = content.find("{"), content.rfind("}")
            if start >= 0 and end > start:
                candidate = content[start : end + 1]
                try:
                    return json.loads(candidate)
                except json.JSONDecodeError:
                    # Models occasionally emit LaTeX commands such as \mu in a JSON
                    # string without escaping the backslash. Preserve the text while
                    # repairing only sequences that are illegal JSON escapes.
                    candidate = re.sub(r'\\u(?![0-9a-fA-F]{4})', r'\\\\u', candidate)
                    candidate = re.sub(r'\\(?!["\\/bfnrtu])', r'\\\\', candidate)
                    try:
                        return json.loads(candidate)
                    except json.JSONDecodeError:
                        repaired = repair_json(candidate, return_objects=True)
                        if isinstance(repaired, dict):
                            return repaired
                        raise
            raise


class JinaClient:
    def __init__(self, api_key: str, base_url: str, cache_dir: Path):
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.http = CachedHTTP(cache_dir, timeout=180)

    @property
    def headers(self) -> Dict[str, str]:
        return {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}

    def embed(
        self,
        texts: Sequence[str],
        model: str,
        dimensions: int,
        task: str,
    ) -> List[List[float]]:
        if not texts:
            return []
        payload = {
            "model": model,
            "input": list(texts),
            "dimensions": dimensions,
            "task": task,
            "normalized": True,
            "embedding_type": "float",
        }
        data = self.http.post_json(
            f"{self.base_url}/embeddings", self.headers, payload, "jina-embeddings"
        )
        rows = sorted(data["data"], key=lambda x: x.get("index", 0))
        return [row["embedding"] for row in rows]

    def rerank(
        self, query: str, documents: Sequence[str], model: str, top_n: int
    ) -> List[Dict[str, Any]]:
        if not documents:
            return []
        payload = {
            "model": model,
            "query": query,
            "documents": list(documents),
            "top_n": min(top_n, len(documents)),
            "return_documents": False,
        }
        data = self.http.post_json(
            f"{self.base_url}/rerank", self.headers, payload, "jina-rerank"
        )
        return list(data.get("results", []))
