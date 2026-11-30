---
name: local-ai-planner
description: Pick the right local AI stack for a person's computer and goal: which engine (Ollama, llama.cpp, LocalAI), which interface (Open WebUI, AnythingLLM, Jan, terminal) and which model size. Use when the user asks how to run AI on their own PC or server, wants a private or offline ChatGPT alternative, or asks which local AI tool to use.
---

# Local AI Planner

Most local AI setups fail for one of two reasons: the model is too big for the machine, or the tool doesn't fit the job. Settle both before installing anything.

## Step 1: Ask for (or find) three facts

1. **Hardware:** operating system, total RAM, and GPU with its VRAM (or "no GPU" / Apple Silicon with unified memory).
2. **Job:** chat, coding help, chat with documents, a team assistant, or an API for other apps and automations.
3. **Users:** just me, or a team (how many people)?

If the user can't say, give the one-line command to check: Windows Task Manager > Performance; macOS Apple menu > About This Mac; Linux `free -h` and `nvidia-smi`.

## Step 2: Pick the engine

| Need | Engine | Why |
|---|---|---|
| Easiest start, one command per model | **Ollama** | Installer for macOS, Windows and Linux; `ollama run <model>`; local API on port 11434 |
| Maximum control, smallest footprint, any GGUF model | **llama.cpp** | `llama cli` / `llama serve`; OpenAI-compatible server; many hardware backends |
| One server for text, images and voice behind an OpenAI-style API | **LocalAI** | Drop-in API replacement, runs without a GPU |

Default to Ollama for beginners. Pick llama.cpp only when the user wants fine control or a model Ollama doesn't offer.

## Step 3: Pick the interface

| Need | Interface |
|---|---|
| ChatGPT-style web app for one person or a team | **Open WebUI** (Docker or `pip install open-webui`) |
| Chat with PDFs and docs, agents, a desktop app with no setup | **AnythingLLM** (desktop app or Docker) |
| Offline desktop chat app only | **Jan** |
| Developers and automations | No UI: call the API directly (see `local-ai-api`) |

Licence check for teams: Open WebUI's licence forbids removing its branding once a deployment passes 50 users in 30 days unless you have permission or an enterprise licence. Ollama, llama.cpp, AnythingLLM and LocalAI are MIT; Jan is Apache-2.0.

## Step 4: Pick the model size

Use the `model-picker` skill (and its `model_fit.py` script) to choose a model and quantization that fit the memory from Step 1. Rule: the model plus its context must fit in VRAM for full GPU speed; if it only fits in system RAM it still works, just slower.

## Step 5: Deliver a plan

Give the user:
- The stack in one line, e.g. "Ollama + Open WebUI on Docker, model: an 8B model at Q4".
- The exact install commands in order (from `ollama-setup` and `chat-ui-setup`).
- What it will feel like: rough speed expectation (fast / usable / slow) and what to upgrade if it's too slow.
- What stays private: everything runs on their machine unless they add a cloud API key.

Never promise a specific tokens-per-second number; it depends on the exact hardware, model and settings.
