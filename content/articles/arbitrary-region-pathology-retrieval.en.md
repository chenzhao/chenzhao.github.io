+++
title = 'Arbitrary Region Retrieval from Pathology Images'
description = 'Finding regions with matching tissue semantics and structure across whole-slide images.'
project_period = '2024 - 2025'
affiliation = 'MDI Lab, HKUST(GZ)'
draft = false
weight = 30
links = [
  { name = "Project", url = "https://mcaloma.github.io/URICA_page/" },
  { name = "Code", url = "https://github.com/HKUSTMDI/URICA-CVPR26" },
  { name = "CVPR paper page", url = "https://cvpr.thecvf.com/virtual/2026/poster/38244" },
]
layout = 'project'
aliases = ['/projects/arbitrary-region-pathology-retrieval/']
+++

A region of interest in a pathology slide need not fit a predefined square, or share the orientation of a similar region elsewhere. URICA lets a query retain that flexibility: the goal is to find tissue with similar meaning and spatial structure, allowing for rotation and changes of scale.

We represent the query through a set of spatially arranged patch anchors. After retrieving local matches, the method checks whether they agree on a common rotation and scale, then reconstructs candidate regions. Matching therefore retains relationships within the tissue, rather than relying on the appearance of an isolated patch. The [project page](https://mcaloma.github.io/URICA_page/#section-method) explains the representation and matching procedure.

The [implementation](https://github.com/HKUSTMDI/URICA-CVPR26#method-overview) uses UNI patch features and a Milvus index, followed by geometric verification, region reconstruction, and reranking. Data-processing and experiment scripts are included in the repository.

I led this research. The evaluation covered 24,811 TCGA whole-slide images across 29 cancer subtypes and 10 anatomical sites. The work appeared as a CVPR 2026 Highlight paper.
