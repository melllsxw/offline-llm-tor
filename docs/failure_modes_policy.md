# Failure Modes & Fallback Policy

| Failure Mode | Trigger Condition | System Detection | Required Fallback / Mitigation |
| :--- | :--- | :--- | :--- |
| **VRAM Out-of-Memory (OOM)** | Concurrent requests exceed KV-cache budget | Runtime exit / CUDA OOM warning | Enforce `max_num_seqs` cap; reject excess requests with HTTP 503 queue notice |
| **Context Window Overflow** | Input prompt + history exceeds `max_model_len` | Tokenizer length check before inference | Truncate oldest turns or prompt user to split document; never silently drop instructions |
| **Hallucinated Citations / Facts** | Query asks for unverified external facts or nonexistent papers | Low-confidence / abstention benchmark prompts | System prompt enforces explicit *"Insufficient context to verify"* refusal |
| **Inference Timeout / Stall** | Generation latency exceeds `30s` SLA threshold | Watchdog timer on streaming token output | Abort generation cleanly, free KV slots, and suggest smaller fallback model (`7B/8B`) |
