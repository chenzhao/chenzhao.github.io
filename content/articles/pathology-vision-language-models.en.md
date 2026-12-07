+++
title = 'Pathology Vision-Language Foundation Models'
description = 'Pathology image–text representations through concept alignment and weakly supervised pretraining.'
project_period = '2024 - 2026'
affiliation = 'MDI Lab, HKUST(GZ)'
draft = false
weight = 20
links = [
  { name = "Related patent application", url = "https://patents.google.com/patent/CN120910295A/en" },
  { name = "Industry partner: LBP", url = "https://en.gzlbp.com/About-LBP" },
  { name = "LBP digital pathology", url = "https://en.gzlbp.com/digital-pathology" },
]
layout = 'project'
aliases = ['/projects/pathology-vision-language-models/']
+++

A tissue patch can show gland formation, necrosis, and atypical cells while its caption mentions just one of those features. Many more patches have no caption at all. Working with LBP and several hospitals, I led a team of PhD students and research assistants on two approaches to that problem: Pivot fills in concepts missing from existing captions, and LACONIC makes it possible to train on patches that never had captions.

## Pivot: teaching the model what the caption leaves out {#pivot}

We built an ontology bank around 4,208 OncoTree entries and 17,404 curated descriptions. Several pretrained pathology encoders score how well each concept matches a patch. Their scores are not directly comparable, so we convert each encoder’s scores to percentiles for each concept, aggregate them, and keep the three best matches for each patch.

{{< figure src="/images/project-covers/pathology-pivot-fig2.png" link="/images/project-covers/pathology-pivot-fig2.png" alt="Pivot retrieves concepts from a pathology ontology bank and uses them alongside the original captions during training" caption="Pivot, Figure 2. The pathology ontology bank, offline concept retrieval, and training with concept descriptions alongside the original captions." >}}

We keep the original captions intact. Retrieved descriptions become additional text targets, and distinct patches that share a retrieved concept become positive pairs. In other words, Pivot changes what the model learns from without changing its architecture.

In matched training runs on three zero-shot classification tasks, adding Pivot improved average weighted F1 by 9 percentage points for Quilt-Net and 11 for KEP (Table 1). With 2.9 million public image–text pairs, Pivot-H reached an average weighted F1 of 0.73 and balanced accuracy of 0.76 across nine patch-level zero-shot classification tasks, the highest average point estimates among the models in the paper’s comparison (Table 2).

## LACONIC: training on patches without captions {#laconic}

It is easy to borrow a caption from the nearest labeled patch. The hard part is knowing whether it fits: patches can look alike without showing the same pathology. LACONIC uses a frozen visual encoder to retrieve candidate captions from about 871,000 public image–text pairs. At full scale it also trains on about 221 million unlabeled tissue patches from TCGA. Those are patches, not whole slides or cases.

{{< figure src="/images/project-covers/pathology-laconic-fig2.png" link="/images/project-covers/pathology-laconic-fig2.png" alt="LACONIC pairs patches with retrieved captions and uses the low-frequency structure of a graph of similar patches as a training signal" caption="LACONIC, Figure 2. Left: caption retrieval and pretraining. Right: building a graph of similar patches and extracting the low-frequency structure used to guide training." >}}

Alongside standard image–text alignment on the retrieved captions, we build a graph within each training batch from the frozen visual features. We keep strong connections and retain the graph’s low-frequency structure. That structure tells the model which samples should be close to one another, without treating every borrowed caption as ground truth. We use it to guide relationships within the image and text representations separately.

With the training data held fixed, LACONIC averaged 69.8% balanced accuracy across two zero-shot tasks, 3.2 percentage points above the strongest pseudo-captioning baseline (Table 1). In a separate experiment, keeping the image pool fixed and retaining only 20% of the captions gave 63.3% balanced accuracy on PatchCamelyon, 1.7 points below the full-caption reference (Figure 4). That is a result about how many captions were needed in this setting, not a claim about training on 20% of the images.

## Papers and collaboration

The resulting models were delivered to our industry partner, LBP. The project also led to [patent application CN120910295A](https://patents.google.com/patent/CN120910295A/en) on cross-modal training and retrieval and two papers accepted at AAAI 2027:

- *Pivot: Pathology Vision Ontology Text Alignment*
- *LACONIC: Scaling up Pathology Visual-Language Pretraining Data with Numerous Images and Limited Captions*
