#!/usr/bin/env python3
"""Estimate whether a local LLM fits in RAM or VRAM. Standard library only.

Examples:
  python3 model_fit.py --params 8 --quant q4_k_m --ctx 8192 --mem 16
  python3 model_fit.py --params 70 --quant q4_k_m --mem 24 --gpu --json

This is an estimate: real memory use depends on the model architecture,
engine and settings. Leave headroom for the OS and other apps.
"""
import argparse, json, sys

# Approximate effective bits per weight, including quantization scales.
QUANTS = {
    "f16": 16.0, "bf16": 16.0, "q8_0": 8.5, "q6_k": 6.6, "q5_k_m": 5.7,
    "q5_0": 5.5, "q4_k_m": 4.85, "q4_0": 4.55, "q3_k_m": 3.9, "q2_k": 3.35,
}
ORDER = ["f16", "q8_0", "q6_k", "q5_k_m", "q4_k_m", "q3_k_m", "q2_k"]


def kv_cache_gb(params_b, ctx, kv_bits=16):
    """Rough KV-cache size for modern models with grouped-query attention.
    Calibrated on common 8B and 70B models (about 0.125 MB and 0.31 MB per
    token at fp16). Older models without GQA can need several times more."""
    mb_per_token = 0.052 * params_b ** 0.42 * (kv_bits / 16)
    return mb_per_token * ctx / 1024


def estimate(params_b, quant, ctx, kv_bits=16):
    bits = QUANTS[quant]
    weights = params_b * 1e9 * bits / 8 / 1024**3
    kv = kv_cache_gb(params_b, ctx, kv_bits)
    overhead = 0.5 + weights * 0.05
    return weights, kv, overhead, weights + kv + overhead


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--params", type=float, required=True, help="model size in billions of parameters, e.g. 8")
    ap.add_argument("--quant", default="q4_k_m", choices=sorted(QUANTS), help="quantization (default q4_k_m)")
    ap.add_argument("--ctx", type=int, default=4096, help="context length in tokens (default 4096)")
    ap.add_argument("--kv-bits", type=int, default=16, choices=[4, 8, 16], help="KV cache precision (default 16)")
    ap.add_argument("--mem", type=float, required=True, help="available memory in GB (VRAM with --gpu, else RAM)")
    ap.add_argument("--gpu", action="store_true", help="memory given is GPU VRAM")
    ap.add_argument("--reserve", type=float, default=None, help="GB to keep free (default 2 for RAM, 0.5 for VRAM)")
    ap.add_argument("--json", action="store_true", help="print JSON")
    a = ap.parse_args()
    if a.params <= 0 or a.mem <= 0 or a.ctx <= 0:
        sys.exit("params, mem and ctx must be positive")

    reserve = a.reserve if a.reserve is not None else (0.5 if a.gpu else 2.0)
    usable = max(a.mem - reserve, 0)
    w, kv, ov, total = estimate(a.params, a.quant, a.ctx, a.kv_bits)
    fits = total <= usable
    best = None
    for q in ORDER:
        if estimate(a.params, q, a.ctx, a.kv_bits)[3] <= usable:
            best = q
            break
    out = {
        "params_b": a.params, "quant": a.quant, "ctx": a.ctx, "memory_gb": a.mem,
        "memory_type": "VRAM" if a.gpu else "RAM", "usable_gb": round(usable, 2),
        "weights_gb": round(w, 2), "kv_cache_gb": round(kv, 2), "overhead_gb": round(ov, 2),
        "total_gb": round(total, 2), "fits": fits, "best_quant_that_fits": best,
    }
    if a.json:
        print(json.dumps(out, indent=2))
        return
    print(f"Model: {a.params:g}B at {a.quant.upper()}, context {a.ctx} tokens")
    print(f"  weights   ~{w:.1f} GB")
    print(f"  context   ~{kv:.1f} GB (KV cache at {a.kv_bits}-bit)")
    print(f"  overhead  ~{ov:.1f} GB")
    print(f"  total     ~{total:.1f} GB vs {usable:.1f} GB usable {out['memory_type']}")
    print("Result:", "FITS" if fits else "DOES NOT FIT")
    if best and best != a.quant:
        print(f"Largest quantization that fits: {best.upper()}")
    if not best:
        print("No quantization fits. Use a smaller model or shorter context.")
    if a.gpu and not fits:
        print("Tip: engines can split layers between GPU and RAM; it runs, but slower.")


if __name__ == "__main__":
    main()
