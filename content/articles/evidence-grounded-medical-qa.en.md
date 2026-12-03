+++
title = 'Evidence-Grounded Medical QA'
description = 'Selecting a compact set of evidence for medical question answering.'
project_period = '2025 - 2026'
affiliation = 'MDI Lab, HKUST(GZ)'
draft = false
weight = 10
links = [
  { name = "Project", url = "https://mega-evidenceqa.github.io/" },
  { name = "Code", url = "https://github.com/mega-evidenceqa/MEGA" },
  { name = "Paper", url = "https://openreview.net/forum?id=PsPjtMRFBs" },
  { name = "Live demo", url = "https://mdi.hkust-gz.edu.cn/evidence_qa" },
]
layout = 'project'
aliases = ['/projects/evidence-grounded-medical-qa/']
+++

Finding a relevant medical passage does not necessarily mean finding evidence that supports an answer. Retrieved snippets can repeat one another, address only part of a question, or concern a different clinical setting. MEGA asks which of them are worth passing to the answering model.

The system expands a question into complementary subqueries and gathers candidates through hybrid retrieval. Signals from a frozen language model's hidden states then estimate each snippet's additional contribution to the answer. A budgeted selector assembles the evidence before answer generation. We evaluate both answers and evidence selection on CRC-EvidenceQA and Med-EvidenceQA; the [project page](https://mega-evidenceqa.github.io/#method) describes the method and experiments.

I led PhD students working on the research and system development. A MEGA-based QA system has been deployed at a hospital in Guangzhou, and the paper is to appear at [NeurIPS 2026](https://neurips.cc/virtual/2026/loc/sydney/poster/152857). Our team also placed first in Snippet Retrieval in Phase A, Batch 4 of the [14th BioASQ Challenge](https://www.bioasq.org/participate/fourteenth-challenge-winners).

The public code currently contains scoring and evaluation components, rather than a complete reproduction package. See the repository's [release status](https://github.com/mega-evidenceqa/MEGA#release-status) for the available components.
