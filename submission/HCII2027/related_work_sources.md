# HCII 2027 related-work source verification

Verification date: 2026-12-14. URLs below are the authoritative or first-party records checked for this revision. “Verified” means that the title, authorship/organization, venue or release type, date, and persistent URL were directly recoverable. It does not mean that every claim made by a source has been independently replicated.

## Requested contemporary sources

### Verified: ABxLab / ICLR 2026

**Cherep, Manuel; Ma, Chengtian; Xu, Abigail; Shaked, Maya; Maes, Pattie; and Singh, Nikhil. (2026).** “A Framework for Studying AI Agent Behavior: Evidence from Consumer Choice Experiments.” *International Conference on Learning Representations (ICLR) 2026*. OpenReview paper ID `xAPoscV2Bw`. The paper introduces ABxLab (Agent Behavior eXperiments) as a framework for controlled interventions on web content and persuasive cues in agent choice. Author affiliations listed in the published paper are MIT, Tsinghua University, and Dartmouth College.  
Authoritative record: https://openreview.net/forum?id=xAPoscV2Bw  
Project/code: https://abxlab.media.mit.edu/ and https://github.com/PapayaResearch/abxlab

**Use in SLOPAGANDA:** a methodological precedent for controlled, web-mediated behavioral experiments with AI agents. It should not be cited as evidence that SLOPAGANDA’s evaluators are human participants or as evidence for an aesthetic-specific result.

### Verified as a first-party benchmark release; publication status uncertain/unavailable

**Contra Labs and BenchFlow. (2026).** *Frontier Design Benchmark*. Contra Labs × BenchFlow benchmark/report and released dataset. The first-party report describes 33 design tasks, including tasks based on real Contra design jobs rewritten for fictional clients, model rollouts, human “golden” designs, and professional-designer evaluation. The companion dataset record supplies the release citation as `@misc{contralabs2026fdb}` and identifies Contra Labs as the authoring organization.  
First-party report: https://contralabs.com/frontierdesign/blog  
Benchmark/leaderboard: https://contralabs.com/frontierdesign/leaderboard  
Dataset record and release citation: https://huggingface.co/datasets/contralabs/Frontier-Design-Benchmark

**Status limitation:** the benchmark and dataset are verified, but I found no peer-reviewed proceedings paper, DOI, or arXiv record for “Frontier Design Benchmark” itself. Cite it as a 2026 benchmark/report or dataset, not as a conference publication. The first-party page does not provide a conventional named individual-author list; “Contra Labs and BenchFlow” is therefore retained as the corporate/partnership author string.

### Verified: Design2Code / NAACL 2025

**Si, Chenglei; Zhang, Yanzhe; Li, Ryan; Yang, Zhengyuan; Liu, Ruibo; and Yang, Diyi. (2025).** “Design2Code: Benchmarking Multimodal Code Generation for Automated Front-End Engineering.” In *Proceedings of the 2025 Conference of the Nations of the Americas Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)*, 3956–3974. Albuquerque, New Mexico: Association for Computational Linguistics. April 2025. DOI: `10.18653/v1/2025.naacl-long.199`.  
ACL Anthology: https://aclanthology.org/2025.naacl-long.199/  
DOI: https://doi.org/10.18653/v1/2025.naacl-long.199

**Use in SLOPAGANDA:** a benchmark precedent for evaluating multimodal front-end generation against real webpages and for combining automatic and human evaluation. Its task is design-to-code generation, not delegated aesthetic/defect judgment; the distinction should be explicit.

### Verified: Machine Behaviour / Nature 2019

**Rahwan, Iyad; Cebrian, Manuel; Obradovich, Nick; Bongard, Josh; Bonnefon, Jean-François; Breazeal, Cynthia; Crandall, Jacob W.; Christakis, Nicholas A.; Couzin, Iain D.; Jackson, Matthew O.; Jennings, Nicholas R.; Kamar, Ece; Kloumann, Isabel M.; Larochelle, Hugo; Lazer, David; McElreath, Richard; Mislove, Alan; Parkes, David C.; Pentland, Alex ‘Sandy’; Roberts, Margaret E.; Shariff, Azim; Tenenbaum, Joshua B.; and Wellman, Michael. (2019).** “Machine behaviour.” *Nature*, 568(7753), 477–486. DOI: `10.1038/s41586-019-1138-y`. Published online 24 April 2019; issue date 25 April 2019.  
Nature record: https://www.nature.com/articles/s41586-019-1138-y  
DOI: https://doi.org/10.1038/s41586-019-1138-y

**Use in SLOPAGANDA:** conceptual support for studying observable machine behavior in interaction with social environments. It does not license claims about consciousness, human-like psychology, or independent participants.

### Verified normative standard: WCAG 2.2

**World Wide Web Consortium (W3C). (2024).** *Web Content Accessibility Guidelines (WCAG) 2.2*. W3C Recommendation, 12 December 2024. Latest published version: https://www.w3.org/TR/WCAG22/  
Recommendation snapshot: https://www.w3.org/TR/2024/REC-WCAG22-20241212/  
Publication history: https://www.w3.org/standards/history/WCAG22/

**Scope note:** WCAG 2.2 provides testable, technology-independent success criteria and conformance levels; it is not evidence that a tested page is comprehensively accessible. Any SLOPAGANDA defect verification should identify the specific criterion and observed evidence, and should avoid claiming full WCAG compliance from a limited audit.

## Existing behavioral-economics and decision references in the repository

The following records were present in `theory/BEHAVIORAL_ECONOMICS.md` and were checked against DOI or publisher/index records. They are suitable as the manuscript’s behavioral foundation, with the stated scope limitations.

1. **Simon, Herbert A. (1955).** “A Behavioral Model of Rational Choice.” *The Quarterly Journal of Economics*, 69(1), 99–118. Oxford University Press. DOI: https://doi.org/10.2307/1884852
2. **Kahneman, Daniel. (2003).** “Maps of Bounded Rationality: Psychology for Behavioral Economics.” *American Economic Review*, 93(5), 1449–1475. American Economic Association. DOI: https://doi.org/10.1257/000282803322655392
3. **Sims, Christopher A. (2003).** “Implications of Rational Inattention.” *Journal of Monetary Economics*, 50(3), 665–690. Elsevier. DOI: https://doi.org/10.1016/S0304-3932(03)00029-1
4. **Bikhchandani, Sushil; Hirshleifer, David; and Welch, Ivo. (1992).** “A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades.” *Journal of Political Economy*, 100(5), 992–1026. University of Chicago Press. DOI: https://doi.org/10.1086/261849
5. **Dietvorst, Berkeley J.; Simmons, Joseph P.; and Massey, Cade. (2015).** “Algorithm Aversion: People Erroneously Avoid Algorithms after Seeing Them Err.” *Journal of Experimental Psychology: General*, 144(1), 114–126. DOI: https://doi.org/10.1037/xge0000033
6. **Logg, Jennifer M.; Minson, Julia A.; and Moore, Don A. (2019).** “Algorithm Appreciation: People Prefer Algorithmic to Human Judgment.” *Organizational Behavior and Human Decision Processes*, 151, 90–103. DOI: https://doi.org/10.1016/j.obhdp.2018.12.005
7. **Salganik, Matthew J.; Dodds, Peter Sheridan; and Watts, Duncan J. (2006).** “Experimental Study of Inequality and Unpredictability in an Artificial Cultural Market.” *Science*, 311(5762), 854–856. DOI: https://doi.org/10.1126/science.1121066
8. **Akata, Elif; Schulz, Lion; Coda-Forno, Julian; Oh, Seong Joon; Bethge, Matthias; and Schulz, Eric. (2025).** “Playing Repeated Games with Large Language Models.” *Nature Human Behaviour*, 9(7), 1380–1390. DOI: https://doi.org/10.1038/s41562-025-02172-y
9. **Bini, Pietro; Cong, Long; Huang, Xiaomeng; and Jin, Lawrence J. (2026).** “Behavioral Economics of AI: LLM Biases and Corrections.” NBER Working Paper 34745. National Bureau of Economic Research. DOI: https://doi.org/10.3386/w34745

### Existing conference records

**Cherep, Manuel; Ma, Chengtian; Xu, Abigail; Shaked, Maya; Maes, Pattie; and Singh, Nikhil. (2026).** “A Framework for Studying AI Agent Behavior: Evidence from Consumer Choice Experiments.” *ICLR 2026*. This is the ABxLab record above; the repository’s older arXiv link is retained here only as an accessible preprint: https://arxiv.org/abs/2509.25609.

**Cherep et al. (2026).** “Visual Persuasion: What Influences Decisions of Vision-Language Models?” *Proceedings of Machine Learning Research*, volume 306. The repository points to the PMLR record: https://proceedings.mlr.press/v306/cherep26a.html. I did not find enough authoritative metadata in the checked record to independently confirm the complete author list and final publication details here; treat this entry as **uncertain pending direct inspection of the PMLR page** and do not expand its citation beyond the repository’s supplied metadata until confirmed.

## Citation cautions for the HCII manuscript

- Do not describe ABxLab as an aesthetic benchmark; it is a controlled agent-choice framework and consumer-choice study.
- Do not describe Frontier Design Benchmark as peer-reviewed or as a conference paper unless a formal publication record is later located.
- Do not treat Design2Code’s generation metrics as interchangeable with SLOPAGANDA’s evidence-status or action-selection metrics.
- Use Rahwan et al. to motivate an empirical study of observable machine behavior, while keeping AGENTHROPOLOGY explicitly framed as a proposed interdisciplinary framework.
- Use WCAG 2.2 for criterion-level defect verification, not as a blanket accessibility certification.
