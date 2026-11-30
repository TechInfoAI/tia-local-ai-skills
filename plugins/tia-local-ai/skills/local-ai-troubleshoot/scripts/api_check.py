#!/usr/bin/env python3
"""Check a local AI server (Ollama, llama.cpp llama serve, LocalAI). Standard library only.

Examples:
  python3 api_check.py --url http://localhost:11434
  python3 api_check.py --url http://localhost:8080 --openai
  python3 api_check.py --url http://localhost:11434 --model <name> --no-prompt

Lists the models the server reports and sends a tiny test prompt.
"""
import argparse, json, sys, time, urllib.error, urllib.request


def call(url, data=None, timeout=60, key=None):
    headers = {"Content-Type": "application/json"}
    if key:
        headers["Authorization"] = "Bearer " + key
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(url, data=body, headers=headers, method="POST" if body else "GET")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode() or "{}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", default="http://localhost:11434", help="server base URL")
    ap.add_argument("--openai", action="store_true", help="use OpenAI-compatible /v1 routes only")
    ap.add_argument("--model", help="model to test (default: first listed)")
    ap.add_argument("--key", help="API key if the server needs one")
    ap.add_argument("--no-prompt", action="store_true", help="only list models")
    ap.add_argument("--timeout", type=int, default=120)
    a = ap.parse_args()
    base = a.url.rstrip("/")
    if base.endswith("/v1"):
        base, a.openai = base[:-3], True

    models, mode = [], None
    try:
        if not a.openai:
            try:
                tags = call(base + "/api/tags", timeout=10)
                models = [m.get("name") for m in tags.get("models", [])]
                mode = "ollama"
            except urllib.error.HTTPError:
                pass
        if mode is None:
            res = call(base + "/v1/models", timeout=10, key=a.key)
            models = [m.get("id") for m in res.get("data", [])]
            mode = "openai"
    except urllib.error.URLError as e:
        print(f"FAIL: cannot reach {base} ({e.reason}).")
        print("Check the server is running, the port is right, and from Docker use host.docker.internal instead of localhost.")
        sys.exit(1)
    except Exception as e:  # noqa: BLE001
        print(f"FAIL: unexpected reply from {base}: {e}")
        sys.exit(1)

    print(f"OK: server reachable ({'Ollama API' if mode == 'ollama' else 'OpenAI-compatible API'})")
    print(f"Models ({len(models)}): " + (", ".join(models) if models else "none, pull or load a model first"))
    if a.no_prompt or not models and not a.model:
        return
    model = a.model or models[0]
    msg = [{"role": "user", "content": "Reply with the single word: ready"}]
    t = time.time()
    try:
        if mode == "ollama":
            r = call(base + "/api/chat", {"model": model, "messages": msg, "stream": False}, a.timeout)
            text = r.get("message", {}).get("content", "")
        else:
            r = call(base + "/v1/chat/completions", {"model": model, "messages": msg, "max_tokens": 10}, a.timeout, a.key)
            text = r["choices"][0]["message"]["content"]
    except Exception as e:  # noqa: BLE001
        print(f"FAIL: test prompt to {model} failed: {e}")
        print("Common causes: model too big for memory, model still loading, wrong model name.")
        sys.exit(1)
    print(f"OK: {model} answered in {time.time() - t:.1f}s: {text.strip()[:80]!r}")
    print("The first answer includes load time; ask again for the real speed.")


if __name__ == "__main__":
    main()
