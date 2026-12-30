# Technical Specification (ToR): Local / Offline LLM Deployment for University Use

**Status:** Working draft v1.0 (for lab validation in Jan 2027)  
**Scope:** Task H1 — comparative evaluation and deployment specification for local/offline LLMs.

## 1. Problem & Boundary
Universities often need LLM assistants for drafting, code hints, and internal Q&A without sending course materials, drafts, or student identifiers to third-party APIs. Purely offline execution is not required during research/benchmarking, but **runtime serving in the target lab must operate without external API calls**.

## 2. Memory Sizing & Hardware Tiers (Estimate)
Approximate memory budget for single-stream or low-concurrency inference:
`Total_Memory ≈ Weights_GB × (1.15 to 1.35)` (accounts for KV cache, runtime overhead, and context growth; longer contexts and concurrent batches push this higher).

| Tier | Target Use | Memory Budget | Typical Models (Quantized) |
| :--- | :--- | :--- | :--- |
| **Tier 0 (Pilot / Laptop)** | Solo checks, prompt drafting | 16–32 GB RAM / Colab T4 | 3B–7B/8B (`Q4_K_M`, short context) |
| **Tier 1 (Dept. Node)** | Small seminar / TA assistant | 24 GB VRAM | 7B–8B (`Q8_0`) or 14B (`Q4_K_M`, capped context) |
| **Tier 2 (Shared Lab Server)** | Multi-user course Q&A | 48 GB+ VRAM (or multi-GPU) | Up to 32B (`Q4_K_M`) with controlled batching |

## 3. Runtime Selection Rules
- **`llama.cpp` / Ollama:** Default for local workstations, mixed CPU/GPU offload, and fast onboarding.
- **`vLLM` (or equivalent continuous-batching server):** Only justify when concurrency and throughput (TTFT/tokens/sec under load) outweigh ops complexity.
- **Rule of thumb:** Do not pick a larger parameter count if it forces heavy disk swapping or drops context length below task needs.

## 4. Minimum Validation Suite (What Must Be Measured)
Before any model is approved for a course pilot, record a CSV (`results/benchmark_v1.csv`) covering:
1. **Throughput & latency:** TTFT (time to first token), tokens/sec, peak VRAM/RAM.
2. **Quality & grounding:** 15–20 fixed prompts (EN/RU/technical Q&A, code explanation, refusal/abstention cases).
3. **Failure modes:** Hallucinated citations, context truncation, instruction following under noise.

## 5. Security, Governance & Fallback
- **Data hygiene:** Strip PII/credentials before logging; keep raw student records out of Git and unencrypted shares.
- **Artifact integrity:** Pin model tags/digests and store checksums alongside configs.
- **Fallback behavior:** On low confidence, retrieval miss, or OOM/timeout, return an explicit abstention or static documentation link instead of guessing.

## 6. Acceptance Criteria for v1.0
- Reproducible `configs/eval_matrix.yaml` and `results/benchmark_v1.csv` (even if limited to 2 models/quantizations initially).
- Documented `ADR` (Architecture Decision Record) stating why the primary model/runtime won and what metric would trigger a switch.
- Limitations section listing unmeasured factors (e.g., 50+ concurrent students, multi-node failover).
