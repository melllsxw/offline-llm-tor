# Open-Weight LLM & Local Runtime Comparison (Task H1)

## 1. Candidate Model Families
| Model Family | Typical Sizes | Strengths | Caveats / Limitations |
| :--- | :--- | :--- | :--- |
| **Qwen 2.5** | 3B, 7B, 14B, 32B | Strong coding, math, and multilingual (including EN/RU) coverage | Check exact license terms per release before lab rollout |
| **Llama 3.1** | 8B, 70B | Mature ecosystem, strong instruction following, long context | Community license restrictions on commercial/external redistribution |
| **Mistral** | 7B, small/instruct variants | Compact footprint, solid general reasoning | Verify tokenizer and chat-template support in target runtime |

## 2. Local Inference Runtimes
- **`llama.cpp`**: Best fit for CPU/GPU hybrid offload and quantized GGUF weights on workstation/lab machines.
- **`Ollama`**: Convenient wrapper over `llama.cpp` for fast local pulls and CLI testing; less granular for multi-user batching.
- **`vLLM`**: Best fit for dedicated GPU servers with continuous batching and higher concurrent throughput.

## 3. Memory Sizing Rule of Thumb
- Approximate total footprint: `Total_Memory ≈ Weights_GB × (1.15–1.35)` to leave headroom for KV-cache and runtime overhead.
- Prefer `Q4_K_M` for tight VRAM budgets and `Q8_0` / higher precision when accuracy-sensitive tasks require it.
