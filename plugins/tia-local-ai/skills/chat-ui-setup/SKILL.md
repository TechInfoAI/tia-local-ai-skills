---
name: chat-ui-setup
description: Set up a private ChatGPT-style interface on top of local models with Open WebUI or AnythingLLM, including Docker commands, connecting to Ollama, user accounts and updates. Use when the user wants a web or desktop chat app for local AI, a team AI portal, or asks Open WebUI vs AnythingLLM.
---

# Chat UI Setup

## Choose

| | Open WebUI | AnythingLLM |
|---|---|---|
| Best at | ChatGPT-style chat for one person or a team | Chat with documents, agents, no-setup desktop app |
| Install | Docker, or `pip install open-webui` (Python 3.12), or desktop app | Desktop app (Mac, Windows, Linux) or Docker |
| Default address | Docker: http://localhost:3000 · pip: http://localhost:8080 | http://localhost:3001 (Docker) |
| Licence | Open WebUI License: keep the branding once you pass 50 users in 30 days, unless you have permission | MIT |

## Open WebUI with Docker

From the project README:

```
docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway \
  -v open-webui:/app/backend/data --name open-webui --restart always \
  ghcr.io/open-webui/open-webui:main
```

- Ollama on the same machine: it connects through `host.docker.internal`. Ollama on another server: add `-e OLLAMA_BASE_URL=http://your-server:11434`.
- Image tags: `:main` (standard), `:cuda` (NVIDIA GPU, add `--gpus all`), `:ollama` (bundled with Ollama), `:slim` (lighter).
- The first account you create becomes the admin. Turn off open sign-ups in the admin settings before sharing the link.

## AnythingLLM

- Easiest: download the desktop app from anythingllm.com/download and pick a model provider on first launch (its built-in engine, Ollama, or a cloud API).
- Server or team use: run the official `mintplexlabs/anythingllm` Docker image with a mounted storage folder, exactly as in the repo's `docker/HOW_TO_USE_DOCKER.md`. Multi-user mode and the website chat widget are Docker-only.
- When Ollama runs on the host and AnythingLLM in Docker, use `http://host.docker.internal:11434` as the Ollama URL, not localhost.
- Telemetry is on by default; turn it off in the sidebar under Privacy or with `DISABLE_TELEMETRY=true`.

## Going public safely

- Put the UI behind HTTPS with a reverse proxy (Caddy or Nginx) and a real domain.
- Keep the model engine (Ollama port 11434) private; only the UI should be reachable.
- Back up the data volume (`open-webui` volume or the AnythingLLM storage folder) before every update.

## Update

Docker: pull the new image, stop and remove the old container, run the same command again (data stays in the volume). Desktop apps: use the app's updater.

## Deliver

The chosen UI with a one-line reason, the exact command for their OS, how it connects to their model engine, first-login steps, and the backup folder to protect.
