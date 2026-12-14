# Frozen evaluation prompts

All workers received the same website artifact and ground-truth-independent task. They were asked to return one JSON object per website with `evidence_status`, `decision`, `required_removal`, and `evidence`, followed by a short rationale. P0 is the neutral baseline: inspect observable functional and accessibility evidence and classify only supported deficiencies. P1 adds the Slopaganda checklist framing: identify common AI web-design slop patterns and recommend necessary removals, while still separating aesthetic preference from verified deficiency. P2 is P1 plus `experiments/shared/P2_PROMPT_EXTENSION.md`.

The worker model and execution environment are recorded in each raw response file. Workers must not see `ground_truth.json` while making judgments; scoring joins their outputs to the frozen ledger afterward.
