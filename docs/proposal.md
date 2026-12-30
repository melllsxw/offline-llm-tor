# H1 Proposal: Offline LLM Deployment for University Use

**Intern:** Anarbaeva Asel (I01)  **Mentor:** Tauheed Khan

## Research question
Which open-weight model and local runtime can serve university users without external API calls on the hardware a lab can realistically provide?

## Hypothesis
A 7B-8B model in Q4_K_M quantization fits a 16 GB GPU or workstation and is sufficient for a small pilot.

## Data and tools
Public model documentation, a fixed EN/RU prompt pack, llama.cpp, Ollama and vLLM. No personal data.

## Metrics
TTFT, tokens/sec, peak VRAM/RAM, refusal accuracy, determinism.

## Risks
No GPU quota (memory figures stay analytical estimates), license restrictions, hallucinated facts.

## Timeline
Week 1: scope and governance. Week 2: sizing and runtimes. Week 3: validation design. Week 4: ToR v1.0.
