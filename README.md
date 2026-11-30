# TIA Local AI Skills

**Free local AI skills for AI agents.** Add them to Claude, Claude Code, Codex, Cursor or any agent that reads `SKILL.md` files, then ask in plain words: *"which model can my 16 GB laptop run?"*, *"set up Ollama and Open WebUI for my team"*, *"let a local model answer from our PDFs"*, *"point my n8n workflow at Ollama instead of OpenAI"*.

One pack for **Ollama, Open WebUI, llama.cpp, AnythingLLM and LocalAI**, not just one tool. No API keys. No accounts. Two small helper scripts use only the Python standard library.

Made by [Tech Info AI](https://techinfoai.net) · Listed in the [Tech Info AI open-source directory](https://techinfoai.net/open-source/)

---

## The 7 skills

| Skill | What it does | Ask it like |
|---|---|---|
| `local-ai-planner` | Picks the engine, interface and model size for your hardware, job and team size, including licence checks. | "I want a private ChatGPT for 10 people. What should I run?" |
| `model-picker` | Chooses a model and quantization that fit your RAM or VRAM. Includes `model_fit.py`. | "Will a 14B model run on my 12 GB GPU?" |
| `ollama-setup` | Install, run and remove models, Modelfiles with a system prompt, network access done safely. | "Install Ollama on Windows and make a custom writing model" |
| `chat-ui-setup` | Open WebUI or AnythingLLM with Docker or the desktop app, connected to Ollama, with HTTPS and backups. | "Set up Open WebUI on my VPS" |
| `private-docs-rag` | Chat with your own PDFs and docs: workspaces, chunking, embeddings, honest-answer prompts and a test plan. | "Make an assistant that answers from our company policies" |
| `local-ai-api` | Connects local models to Python, JavaScript, n8n and other apps through Ollama or an OpenAI-compatible endpoint. | "Replace the OpenAI API in my script with a local model" |
| `local-ai-troubleshoot` | Fixes slow answers, out-of-memory errors, unused GPUs, Docker "connection refused" and empty model lists. Includes `api_check.py`. | "Ollama is super slow on my PC, why?" |

## Install

### Claude Code (plugin)

```
/plugin marketplace add TechInfoAI/tia-local-ai-skills
/plugin install tia-local-ai@tia-local-ai-skills
```

Then just ask, or call a skill directly: `/tia-local-ai:model-picker`

### Claude.ai (web and desktop)

1. Download a skill's zip from the [`dist/`](dist/) folder, for example `model-picker.zip`.
2. In Claude, open **Settings → Capabilities → Skills** and upload the zip.
3. Start a new chat and ask for the task.

### Codex, Cursor and other agents

```
git clone https://github.com/TechInfoAI/tia-local-ai-skills.git
cp -r tia-local-ai-skills/plugins/tia-local-ai/skills/* .claude/skills/   # or .agents/skills/
```

No skills support? Paste the contents of a `SKILL.md` into the chat as instructions.

## Helper scripts

Both use only the Python standard library (Python 3.8+).

```
python3 plugins/tia-local-ai/skills/model-picker/scripts/model_fit.py --params 8 --quant q4_k_m --ctx 8192 --mem 16
python3 plugins/tia-local-ai/skills/local-ai-troubleshoot/scripts/api_check.py --url http://localhost:11434
```

- `model_fit.py`: estimates memory for a model's weights, context (KV cache) and overhead, says whether it fits in your RAM or VRAM, and names the largest quantization that does. Add `--gpu` for VRAM and `--json` for JSON. It is an estimate, not a guarantee.
- `api_check.py`: checks that an Ollama, llama.cpp or LocalAI server is reachable, lists its models and sends a one-word test prompt. Exits with code 1 on failure, with a hint for the usual causes.

## Works with these tools

| Tool | What the skills cover | Licence |
|---|---|---|
| [Ollama](https://github.com/ollama/ollama) | Install, models, Modelfiles, API, network access | MIT |
| [Open WebUI](https://github.com/open-webui/open-webui) | Docker and pip install, Ollama connection, admin, updates | Open WebUI License (branding clause above 50 users) |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | `llama cli`, `llama serve`, OpenAI-compatible server | MIT |
| [AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) | Desktop and Docker, workspaces, document chat, telemetry opt-out | MIT |
| [LocalAI](https://github.com/mudler/LocalAI) | OpenAI-compatible API endpoint | MIT |

The skills give instructions to your AI agent. They don't install or run these tools for you, and they don't include any of their code. Always check commands against each project's current README, because these tools change fast.

## Why another local AI pack?

- **Tool-neutral:** helps you choose between engines and interfaces instead of assuming one.
- **Hardware-first:** every recommendation starts from your RAM, GPU and team size, with a script to check the fit.
- **Safe by default:** model servers stay off the internet, UIs go behind HTTPS, licences are checked before team or client use.
- **Light:** no MCP server, Node.js runtime or API key needed.

## Contributing

Issues and pull requests are welcome: better model advice, more troubleshooting rows, fixes for outdated commands.

## License

MIT © Tech Info AI. The tools these skills work with have their own licenses; check each one before reselling or hosting it for clients.
