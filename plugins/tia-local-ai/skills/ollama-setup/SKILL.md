---
name: ollama-setup
description: Install Ollama, download and run open models, customize them with a Modelfile, and serve them on the local network. Use when the user wants to install or update Ollama, pull or remove models, change where models are stored, make Ollama reachable from another device or Docker container, or build a custom model with a system prompt.
---

# Ollama Setup

Always check the commands against the current README at github.com/ollama/ollama and docs.ollama.com before giving them; Ollama ships updates often.

## Step 1: Install

- **macOS and Linux:** `curl -fsSL https://ollama.com/install.sh | sh` (or the macOS app download).
- **Windows (PowerShell):** `irm https://ollama.com/install.ps1 | iex` (or the OllamaSetup.exe download).
- **Docker:** the official image is `ollama/ollama` on Docker Hub. Add the GPU flags from Ollama's Docker docs if the user has an NVIDIA or AMD GPU.

Check it works: `ollama --version`, then `ollama` on its own to see the interactive menu.

## Step 2: Run a model

```
ollama run <model>        # downloads on first run, then opens a chat
ollama pull <model>       # download only
ollama list               # installed models
ollama ps                 # models loaded in memory right now
ollama rm <model>         # delete a model and free disk space
```

Pick the model with the `model-picker` skill. Browse names and tags at ollama.com/library.

## Step 3: Customize with a Modelfile

```
FROM <base-model>
PARAMETER temperature 0.3
PARAMETER num_ctx 8192
SYSTEM """You are a concise assistant for an SEO agency. Answer in plain English."""
```

Then: `ollama create my-assistant -f Modelfile` and `ollama run my-assistant`. A bigger `num_ctx` uses more memory; check it with `model_fit.py`.

## Step 4: Use it from other apps

- The local API listens on `http://localhost:11434` (for example `POST /api/chat`).
- Ollama also offers an OpenAI-compatible endpoint, so many apps work by setting the base URL to `http://localhost:11434/v1` and any placeholder API key. See `local-ai-api`.
- `ollama launch <integration>` connects supported coding agents and assistants; run `ollama` to see the current list.

## Step 5: Network access (only when needed)

- To reach Ollama from another machine or a Docker container, it must listen on more than localhost. Set the `OLLAMA_HOST` environment variable (for example `0.0.0.0:11434`) the way Ollama's FAQ describes for the user's OS, then restart Ollama.
- Docker containers on the same machine reach it at `http://host.docker.internal:11434` (on Linux add `--add-host=host.docker.internal:host-gateway`).
- Never expose port 11434 to the internet: it has no login. Put it behind a VPN, a firewall rule for one IP, or a reverse proxy with authentication.

## Deliver

Install command for their OS, the run command for the chosen model, an optional Modelfile, and how to verify (`ollama ps` shows the model and whether it is on the GPU or CPU).
