---
name: local-ai-troubleshoot
description: Diagnose and fix local AI problems: very slow answers, out-of-memory crashes, GPU not being used, "connection refused" from Docker or other apps, models that won't download, garbled or repeating output. Use when anything in an Ollama, llama.cpp, Open WebUI, AnythingLLM or LocalAI setup is slow, broken or behaving oddly.
---

# Local AI Troubleshoot

Gather evidence first: OS, RAM, GPU and VRAM, engine and version, model name and quantization, the exact error text, and what changed recently.

## Quick check script

```
python3 scripts/api_check.py --url http://localhost:11434            # Ollama
python3 scripts/api_check.py --url http://localhost:8080 --openai     # llama.cpp / LocalAI
```

## Symptom → cause → fix

| Symptom | Likely cause | Fix |
|---|---|---|
| Very slow (a few words per second) | Model doesn't fit in VRAM, so it runs partly or fully on CPU | `ollama ps` shows CPU/GPU split. Use a smaller model or lower quant (`model_fit.py`), shorten context, close other GPU apps |
| Crash or "out of memory" | Model + context too large | Lower `num_ctx`, smaller quant, smaller model |
| GPU not used at all | Driver, CUDA/ROCm or Docker GPU flags missing | Update the GPU driver; in Docker use the GPU flags from the engine's docs (`--gpus all` + NVIDIA Container Toolkit) |
| "Connection refused" from a Docker app | The app is calling `localhost` inside its own container | Use `http://host.docker.internal:11434`; on Linux add `--add-host=host.docker.internal:host-gateway`; make sure Ollama listens on more than 127.0.0.1 (`OLLAMA_HOST`) |
| Works on the PC, not from the phone or another PC | Engine bound to localhost or firewall blocking | Set `OLLAMA_HOST`, allow the port on the private network only |
| Download stuck or fails | Disk full, network, or proxy | Check free disk space (models are several GB); retry; check the models folder location |
| Repeats itself or rambles | Context overflow, wrong chat template, temperature | Start a new chat, use the official model tag, lower temperature |
| Answers ignore uploaded documents | Retrieval problem | See `private-docs-rag` Step 5 |
| UI shows no models | UI can't reach the engine | Check the engine URL in the UI's connection settings, then `api_check.py` |

## Rules

- Change one thing at a time and re-test.
- Quote the engine's own docs or GitHub issues for version-specific bugs; don't guess flags.
- If the hardware is simply too small, say so and give the cheapest upgrade or a smaller model.

## Deliver

The cause in one line, the fix commands in order, and how to confirm it's fixed.
