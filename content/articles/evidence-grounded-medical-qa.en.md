+++
title = 'Evidence-Grounded Medical QA'
description = 'We develop systems that retrieve medical evidence and answer clinical questions, and study how to select the most useful passages.'
project_period = '2025 - 2026'
affiliation = 'MDI Lab, HKUST(GZ)'
draft = false
weight = 10
links = [
  { name = "MEGA project page", url = "https://mega-evidenceqa.github.io/" },
  { name = "MEGA code", url = "https://github.com/mega-evidenceqa/MEGA" },
  { name = "MEGA paper", url = "https://openreview.net/forum?id=PsPjtMRFBs" },
  { name = "Live demo", url = "https://mdi.hkust-gz.edu.cn/evidence_qa" },
]
layout = 'project'
aliases = ['/projects/evidence-grounded-medical-qa/']
ai_translation = true
translation_source_language = 'zh'
translation_source_hash = '18fb1d92ae78dae26d116df2a72414b8625edcb7f3dabefcc64744041be12568'
+++

When you ask a medical question, a plausible answer is only the beginning. You need to know which passage in a guideline or which study supports it. We ran into a very specific problem while building a question answering system for a department at a hospital in Guangzhou. The papers we retrieved were often all relevant to the question. Some repeated the same finding, some answered only half the question, and others dealt with a different patient population. How many of them really deserved a place in the model’s context?

The project combines building a system for the department with research on finding useful evidence in the biomedical literature. One result is MEGA. Once we’ve retrieved a pool of candidate passages, MEGA decides which ones to keep.

## How MEGA selects evidence within a token budget

Here, “evidence” means passages from guidelines or papers that a model can cite in its answer. Choosing passages that help answer a question is a separate task from grading the quality of clinical evidence on the basis of study design and reliability.

### Retrieve first, then select

The system breaks a complex question down into complementary queries. It uses hybrid retrieval to gather candidate passages from departmental materials, guidelines and relevant papers. A frozen language model then helps score each passage. How does adding it change the model’s internal representation of the question? MEGA uses these changes in the hidden states to estimate what the passage contributes to the answer, going beyond topical relevance.

{{< figure src="/images/project-covers/medical-qa.webp" link="/images/project-covers/medical-qa.webp" alt="MEGA expands the query, retrieves candidate passages, estimates their contributions, selects evidence within a token budget and generates a supported answer" caption="MEGA starts with a broad search, estimates the contribution of each passage and chooses a set that fits the token budget. The selected evidence goes to the model that generates the answer." >}}

Passages vary in length, so taking the top few by score won’t do. We treat each passage’s score as its value and its length as its cost. A fully polynomial-time approximation scheme (FPTAS) for the knapsack problem selects a set that fits the token budget. Its approximation guarantee applies only to the sum of the scores. It guarantees neither that the evidence covers every aspect of the question nor that the answer is correct.

### How MEGA performed

On CRC-EvidenceQA and Med-EvidenceQA, the paper compared MEGA with five medical retrieval-augmented generation (RAG) baselines using three different models to generate answers. Relative to the runner-up, MEGA improved answer quality by an average of 8.8% and evidence F1 by an average of 38.8%. The [experiments in the paper](https://mega-evidenceqa.github.io/#results) measured answer quality and evidence selection. They did not measure clinical outcomes.

The MEGA paper was accepted at [NeurIPS 2026](https://neurips.cc/virtual/2026/loc/sydney/poster/152857). We’ve released some of the scoring and evaluation code. The [MEGA repository](https://github.com/mega-evidenceqa/MEGA#release-status) lists which components are available to reproduce the full experiments.

## Clinical question answering and snippet retrieval

I led a team of PhD students working on the methods and the system. A hospital in Guangzhou has deployed the question answering system, which uses MEGA to select evidence. There’s also a public [live demo](https://mdi.hkust-gz.edu.cn/evidence_qa/).

In a separate study of evidence retrieval, our USTGZ-MDI team placed first in snippet retrieval in Batch 4 of Phase A, Task 14b, at the [14th BioASQ Challenge](https://www.bioasq.org/participate/fourteenth-challenge-winners).
