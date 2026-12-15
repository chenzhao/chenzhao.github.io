+++
title = 'Arbitrary Region Retrieval from Pathology Images'
description = 'Finding regions of any shape with similar tissue morphology and spatial structure in whole-slide images.'
project_period = '2024 - 2025'
affiliation = 'MDI Lab, HKUST(GZ)'
draft = false
weight = 30
links = [
  { name = "Project page", url = "https://mcaloma.github.io/URICA_page/" },
  { name = "Code", url = "https://github.com/HKUSTMDI/URICA-CVPR26" },
  { name = "CVPR paper page", url = "https://cvpr.thecvf.com/virtual/2026/poster/38244" },
]
layout = 'project'
aliases = ['/projects/arbitrary-region-pathology-retrieval/']
ai_translation = true
translation_source_language = 'zh'
translation_source_hash = '0a0897c5bc8fbba5c914701147a6b23d954852f4d218bbd5a9e4f6df5eadaaa8'
+++

When you’re looking for similar tissue in a pathology slide, the region you have in mind may fit awkwardly into a fixed-size square. A match on another slide may also be oriented differently. With URICA you can select a region of any shape and search an entire slide for regions with similar tissue types and spatial structure, even across changes in orientation and scale.

We represent the query region as a set of patches that serve as anchors, along with their positions relative to one another. Once we find visually similar patches, we check whether a consistent rotation and scale can account for the matches. We then use that geometry to reconstruct candidate regions. This lets us compare the internal structure of a region as well as the appearance of individual patches. The [project page](https://mcaloma.github.io/URICA_page/#section-method) explains how we represent and match regions.

The [public implementation](https://github.com/HKUSTMDI/URICA-CVPR26#method-overview) uses UNI to encode patches and Milvus to retrieve candidate matches. It then checks the geometry, reconstructs regions and reranks the results. The repository also includes scripts for processing the data and running the experiments.

I led this research. We evaluated URICA on 24,811 whole-slide images from TCGA, spanning 29 cancer subtypes and 10 anatomical sites. The paper was published as a Highlight at CVPR 2026.
