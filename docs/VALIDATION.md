# Validation roadmap

1. Validate notebook structure and provenance.
2. Install each environment; record exact versions and system requirements.
3. Execute clean kernels with known inputs and timeouts; no automatic UI or hosted calls.
4. Evaluate with held-out data, appropriate metrics (e.g. WER for ASR) and baselines; review Keras test/validation leakage.
5. Record commit, model/data revisions, hardware, command, outcomes and failures. Only mark runtime-verified after successful clean execution.

Blockers: missing Keras CSVs, external model/data downloads, legacy APIs, unverified hosted service. No successful inference or accuracy is asserted.
