# Security, Privacy & Artifact Governance Policy (Task H1)

## 1. Data Privacy & Prompt Hygiene
- **Zero External Telemetry:** Production student/faculty queries must execute strictly on local university hardware without external API calls.
- **PII & Credential Redaction:** Personal identifiable information (student IDs, grades, emails), API keys, and internal network credentials are strictly prohibited in benchmark prompts, logs, and Git repositories.
- **Session Isolation:** Inference runtimes must clear prompt/KV buffers between user sessions in shared computer labs.

## 2. Model Supply-Chain & Artifact Integrity
- **Approved Weight Sources:** Only open-weight models with explicit permissive or research-compatible licenses (Apache 2.0, MIT, Llama Community License) are permitted.
- **Checksum Verification:** Every downloaded GGUF/Safetensors artifact must be verified against upstream `SHA-256` hashes prior to placement in the local university model registry.
- **Pinned Revisions:** Deployment configs must reference immutable model digests/tags rather than floating `:latest` aliases.

## 3. Rollout & Rollback Protocol
- **Staged Rollout:** New model weights or quantization builds require passing the `eval_matrix.yaml` smoke test (latency, peak VRAM, refusal accuracy) before lab-wide deployment.
- **Instant Rollback:** Keep the previous validated model build and runtime config cached locally to allow `< 5 min` rollback if OOM or regression occurs.
