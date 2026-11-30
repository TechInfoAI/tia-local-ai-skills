---
name: model-picker
description: Choose an open model and quantization that fits the user's RAM or GPU VRAM, and explain the trade-offs. Use when the user asks which model to run locally, whether a model will fit on their machine, what Q4/Q5/Q8 or GGUF means, or why a model is too slow or crashes with out-of-memory.
---

# Model Picker

## How memory is estimated

A model's weights need roughly: **parameters × bits per weight ÷ 8** bytes. On top of that you need room for the context (KV cache) and the runtime. Run the helper instead of guessing:

```
python3 scripts/model_fit.py --params 8 --quant q4_k_m --ctx 8192 --mem 16
python3 scripts/model_fit.py --params 70 --quant q4_k_m --ctx 4096 --mem 24 --gpu
```

It prints the estimated memory for weights, context and overhead, whether it fits, and the largest quantization that fits. It is an estimate: real use varies by model architecture and engine. Leave headroom for the operating system and other apps.

## Quantization in plain words

| Quant | Quality | Size | Use when |
|---|---|---|---|
| Q8_0 | Close to the original | Large | You have memory to spare |
| Q6_K / Q5_K_M | Very good | Medium | Good balance on 16 GB+ |
| Q4_K_M | Good, the common default | Small | Most laptops and 8 to 12 GB GPUs |
| Q3 / Q2 | Noticeably worse | Smallest | Only when nothing else fits |

Prefer a smaller model at Q4–Q5 over a bigger model squeezed to Q2.

## Choosing a model

1. Check the engine's own library for what's current: ollama.com/library for Ollama, Hugging Face GGUF repos for llama.cpp. Model names and versions change often, so don't recommend from memory without checking.
2. Match the job: general chat, coding, reasoning, vision (image input) or embeddings (for document search).
3. Check the model's licence on its page before commercial use; open weights don't always mean free for business.
4. Start small, test on the user's real task, then size up only if the answers are not good enough.

## Deliver

The model name and tag to pull, the quantization, the estimated memory from `model_fit.py`, the run command, and one fallback that is smaller.
