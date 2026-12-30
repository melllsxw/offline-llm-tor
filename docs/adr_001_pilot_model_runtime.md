# ADR 001: Pilot model and runtime

**Status:** Proposed. Based on documentation and memory estimates, not on live benchmarks.

## Decision
Start the pilot with Qwen2.5-7B-Instruct (Q4_K_M) on Ollama / llama.cpp.

## Reasons
- Estimated memory of about 5.9-6.3 GB leaves headroom on 16 GB hardware.
- EN/RU and code coverage suit the use cases.
- Simple setup and CPU/GPU offload.

## Alternatives
- Llama 3.1 8B: similar footprint, community license terms to review.
- vLLM: better for concurrent serving, more operational work.

## When to revisit
If measured refusal accuracy or answer quality is insufficient, or concurrent use makes latency unacceptable.
