"""
Memory & Hardware Tier Estimator for Offline LLM Deployment (Task H1).
Estimates total VRAM/RAM footprint from model weight size and runtime overhead.
"""

from dataclasses import dataclass


@dataclass
class ModelConfig:
    name: str
    quantization: str
    weights_gb: float
    overhead_factor: float = 1.25  # covers KV-cache and runtime buffers


HARDWARE_TIERS = {
    "Tier 0 (16-32 GB RAM / T4 16GB)": 16.0,
    "Tier 1 (RTX 3090/4090 24GB)": 24.0,
    "Tier 2 (A6000/A100 48GB+)": 48.0,
}

CANDIDATES = [
    ModelConfig("Qwen2.5-7B-Instruct", "Q4_K_M", 4.7),
    ModelConfig("Qwen2.5-7B-Instruct", "Q8_0", 8.1),
    ModelConfig("Llama-3.1-8B-Instruct", "Q4_K_M", 4.9),
    ModelConfig("Qwen2.5-14B-Instruct", "Q4_K_M", 9.0),
    ModelConfig("Qwen2.5-32B-Instruct", "Q4_K_M", 19.8),
]


def estimate_total_memory_gb(model: ModelConfig, concurrency: int = 1) -> float:
    kv_extra = 0.4 * max(0, concurrency - 1)
    return round(model.weights_gb * model.overhead_factor + kv_extra, 2)


def main() -> None:
    print(f"{'Model':<24} {'Quant':<8} {'Est. Mem (GB)':<15} {'Recommended Hardware Tier'}")
    print("-" * 78)
    for m in CANDIDATES:
        req_mem = estimate_total_memory_gb(m, concurrency=1)
        fits = [tier for tier, vram in HARDWARE_TIERS.items() if req_mem <= vram * 0.9]
        best_tier = fits[0] if fits else "Requires multi-GPU / 80GB A100"
        print(f"{m.name:<24} {m.quantization:<8} {req_mem:<15.2f} {best_tier}")


if __name__ == "__main__":
    main()
