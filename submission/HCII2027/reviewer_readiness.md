# HCII 2027 poster submission reviewer-readiness checklist

Audit date: 14 December 2026 (Asia/Bangkok)

Official source audited: <https://2027.hci.international/posters.html>

This is a read-only audit of the repository as it existed at the audit date. The
only artifact created by this audit is this checklist. A missing item is not
treated as complete merely because a related artifact exists elsewhere in the
repository.

## Official HCII 2027 gates

The official poster page states:

- Proposal: approximately 300 words, excluding references, with objective and
  relevance, approach, and results or current status.
- Proposal deadline: 15 January 2027 AoE.
- Poster extended abstract: typically 6 pages, with a hard range of 4--11
  pages.
- Camera-ready submission: editable LaTeX or DOCX **and** PDF.
- Originality: no plagiarism and no prior publication in any form or language,
  subject to Springer policies.
- Review: single-blind, with at least two independent reviewers; reviewers can
  see author names and contact details.

## Current repository audit

| Gate | Status | Evidence and required action |
|---|---|---|
| Proposal length and content | **NOT READY** | `submission/HCII2027/proposal.md` is absent, so no word count or content check is possible. Create an approximately 300-word proposal (references excluded) covering objective/relevance, approach, current status or results, and contribution. Do not silently reuse the older manuscript abstract as the proposal. |
| 4--11 page paper | **PARTIAL** | `paper/manuscript.pdf` exists and has 6 pages by `pypdf`, which satisfies the page-range check for that file only. It is not located at the required submission path, and it uses the older title "The Behavioral Economics of Algorithmic Aesthetic Judgment," not the requested HCII title/subtitle. Build and inspect the actual `submission/HCII2027/manuscript.pdf`. |
| Editable LaTeX + PDF | **PARTIAL** | Editable source exists as `paper/manuscript.tex` plus `paper/manuscript_body.tex`, and a PDF exists in `paper/`. The required package files `submission/HCII2027/manuscript.tex` and `submission/HCII2027/manuscript.pdf` are absent. Copy or regenerate only after the HCII manuscript is actually finalized; verify that the PDF is generated from the submitted source. |
| References | **NOT READY** | `paper/references.bib` contains 11 entries, but the required package bibliography is absent. The current bibliography/manuscript does not visibly provide verified entries for all requested precedents: ABxLab (ICLR 2026), Frontier Design Benchmark / Contra Labs (2026), Design2Code (NAACL 2025), Rahwan et al. (2019), and WCAG 2.2. Verify each source, cite it in the manuscript where relevant, and ensure every cited item is present in `submission/HCII2027/references.bib`. |
| Originality and publication ethics | **HUMAN GATE** | The official page requires original, unpublished work and compliance with Springer policy. The local Git history shows the existing paper and empirical record have already been committed and pushed to the repository, but repository history alone does not establish whether the work was previously published. The author must confirm publication status, plagiarism/originality, author approval, and that no overlapping paper has been published or submitted in conflict with HCII rules. |
| Current status / empirical claims | **NOT READY FOR THE REQUESTED REVISION** | The checkout contains the original SGB-24 generator, 24-site ledger, and raw P0/P1/P2 plus E2/E3 pilot JSONL files. `benchmark/generate_sgb24.py` still exposes treatment/ground-truth metadata (`data-site-id`, C0/C1/D0/D1-related design, and a ground-truth ledger), and the requested SGB-48 opaque-identifier follow-up package is absent. The independent review describes the existing record as same-family GPT-5/Codex repeated runs and recommends revision. The HCII package must label SGB-24 as preliminary, disclose leakage and provenance limitations, and must not claim that the requested SGB-48/432-evaluation study was completed unless new auditable artifacts exist. |
| Figures and tables | **NOT READY** | Figures exist under `paper/figures/` for the older paper, but `submission/HCII2027/figures/` is absent. Confirm that all figures used in the HCII PDF are meaningful, legible, captioned, and included in the package; replace oversized or zero-value graphics where appropriate. |
| Human verification | **REQUIRED** | A human must verify author name and any affiliation/credential, the final title and track, originality and prior-publication status, source accuracy, actual experiment status, exact PDF page count, LaTeX-to-PDF reproducibility, visual rendering, references, AI-use disclosure, and any claimed browser/accessibility checks. The package must be reviewed by the researcher before submission; this checklist is not formal peer review. |

## Required package inventory

At audit time, `submission/HCII2027/` did not exist. The following required
artifacts therefore remain outstanding:

- `proposal.md`
- `keywords.txt`
- `manuscript.tex`
- `manuscript.pdf`
- `references.bib`
- `figures/`
- `reviewer_readiness.md` (this checklist)
- `AI_DISCLOSURE.md`
- `REPRODUCE.md`

## Submission hold points

Do not represent the repository as HCII-ready until all of the following are
true and checked by the author:

1. The proposal is approximately 300 words and contains the three required
   content elements.
2. The actual package PDF is 4--11 pages and visually reviewed page by page.
3. The submitted LaTeX source rebuilds the submitted PDF, with references,
   tables, figures, captions, and formulas rendering correctly.
4. The manuscript separates preliminary SGB-24 findings from any follow-up
   study and reports only experiments supported by retained raw observations
   and provenance.
5. The originality, affiliation, AI-use, and publication-status declarations
   are confirmed by the researcher.
6. The package is committed to the intended GitHub repository only after the
   researcher approves the final diff. No external conference submission has
   been made by this audit.

**Readiness verdict: NOT READY.** The current checkout passes neither the
required package-inventory gate nor the requested follow-up-revision gate. It
has a six-page older paper and supporting research history, but that is
insufficient evidence of a complete HCII 2027 submission package.

## v3 execution update — 14 December 2026

The v3 package now contains the completed SGB-48 follow-up, 144 same-family GPT-5/Codex evaluations, measured Playwright verification artifacts, corrected scoring outputs, a 291-word proposal, editable LaTeX, PDF, figures, bibliography, AI disclosure, and reproduction instructions. The package is ready for author verification, not automatic submission: confirm author identity and affiliation, inspect the PDF against the Springer template when HCII releases it, verify originality and publication-status requirements, and review the raw-worker isolation limitation. The official page specifies a 300-word proposal and a 4--11-page extended abstract, typically six pages, with editable source and PDF.
