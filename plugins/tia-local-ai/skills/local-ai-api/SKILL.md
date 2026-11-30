---
name: local-ai-api
description: Connect local models to apps, scripts, n8n workflows, editors and coding agents through Ollama's API or an OpenAI-compatible endpoint (Ollama /v1, llama.cpp llama serve, LocalAI). Use when the user wants to replace a paid OpenAI API with a local model, call a local LLM from Python, JavaScript or n8n, or point a tool at a local base URL.
---

# Local AI API

## The three endpoints

| Engine | Base URL | Start it |
|---|---|---|
| Ollama (native API) | `http://localhost:11434/api/` | Ollama app or `ollama serve` |
| Ollama (OpenAI-compatible) | `http://localhost:11434/v1` | same |
| llama.cpp | `http://localhost:8080/v1` (check the port it prints) | `llama serve -hf <repo>` |
| LocalAI | `http://localhost:8080/v1` (default in its docs) | its Docker image |

Most OpenAI SDKs and apps only need two changes: the base URL and an API key (any placeholder text if the local server doesn't check keys). Use the local model name in the `model` field.

## Examples

curl (Ollama native):
```
curl http://localhost:11434/api/chat -d '{"model":"<model>","messages":[{"role":"user","content":"Hello"}],"stream":false}'
```

Python (OpenAI SDK pointed at Ollama):
```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:11434/v1", api_key="local")
r = client.chat.completions.create(model="<model>", messages=[{"role": "user", "content": "Write 3 title ideas"}])
print(r.choices[0].message.content)
```

n8n: use the Ollama credential or an OpenAI-compatible credential with the base URL above. When n8n runs in Docker and Ollama on the host, use `http://host.docker.internal:11434`.

## Check the server

```
python3 ../local-ai-troubleshoot/scripts/api_check.py --url http://localhost:11434
```
It lists the models the server reports and sends a tiny test prompt.

## Good practice

- Set `stream: false` in simple scripts; use streaming in chat UIs.
- Ask for JSON and validate it in code; small local models break JSON more often than cloud models.
- Keep the endpoint on localhost or a private network; add a proxy with an API key if other machines must call it.
- Cost check: local means no per-token bill, but electricity and the machine's time are real. For rare, heavy jobs a cloud API can still be cheaper.

## Deliver

The base URL and model name for their engine, a working snippet in the language or tool they use, and how to verify with `api_check.py`.
