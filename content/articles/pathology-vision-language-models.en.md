+++
title = 'Pathology Vision-Language Foundation Models'
description = 'We learn joint representations of pathology images and text by aligning images with medical concepts and using weak supervision during pretraining.'
project_period = '2024 - 2026'
affiliation = 'MDI Lab, HKUST(GZ)'
draft = false
weight = 20
links = [
  { name = "Related patent application", url = "https://patents.google.com/patent/CN120910295A/en" },
  { name = "Our partner LBP", url = "https://en.gzlbp.com/About-LBP" },
  { name = "LBP digital pathology", url = "https://en.gzlbp.com/digital-pathology" },
]
layout = 'project'
aliases = ['/projects/pathology-vision-language-models/']
ai_translation = true
translation_source_language = 'zh'
translation_source_hash = 'c4dcc9f9309fc331569567d0de8320a0342e8260a676abfefa5d2f942c8f5091'
+++

A single tissue patch might show glands, necrosis and cellular atypia, yet its caption may mention just one of those features. Many more patches have no caption at all. Working with LBP and several hospitals, I led a team of PhD students and research assistants tackling both problems. Pivot fills in the concepts that captions leave out. LACONIC lets us train on patches that have no captions.

## Pivot fills in the pathology concepts missing from captions {#pivot}

We built an ontology bank from 4,208 OncoTree entries and 17,404 curated concept descriptions. Several pretrained pathology encoders independently score the similarity between a patch and each concept. The encoders use different scales, so we can’t simply add their scores. For each concept, we first convert each encoder’s scores to percentiles. We then combine the rankings and keep the three most relevant concepts for each patch.

{{< figure src="/images/project-covers/pathology-pivot-fig2.png" link="/images/project-covers/pathology-pivot-fig2.png" alt="Pivot retrieves concepts for each patch from a pathology ontology and trains on both the original caption and the concept descriptions" caption="Figure 2 from the Pivot paper. From left to right, the panels show the pathology ontology bank, offline concept retrieval and ontology-guided training with the original captions intact." >}}

We leave the original captions untouched and continue to align each image with its caption as usual. The retrieved concept descriptions serve as separate text targets. We also treat patches that share a concept as positive pairs, drawing their representations closer together. This changes the training signal while keeping the model architecture intact.

In two comparisons with training conditions matched within each pair, adding Pivot raised the average weighted F1 across three zero-shot classification tasks by 9 percentage points for Quilt-Net and 11 for KEP (Table 1). Trained on 2.9 million public image–text pairs, Pivot-H averaged 0.73 weighted F1 and 0.76 balanced accuracy across nine zero-shot classification tasks on pathology patches. Both were the highest average point estimates in the paper’s comparison (Table 2).

## LACONIC brings uncaptioned patches into training {#laconic}

It’s easy to borrow a caption from a nearby patch in feature space. Can you trust it? Two patches can look alike yet represent different pathology concepts. LACONIC uses a frozen visual encoder to find nearest neighbors among roughly 870,000 public image–text pairs and borrows their captions as pseudo-captions. We scaled training up to about 221 million unlabeled tissue patches from TCGA. The figure counts individual patches, many of which can come from a single slide or case.

{{< figure src="/images/project-covers/pathology-laconic-fig2.png" link="/images/project-covers/pathology-laconic-fig2.png" alt="LACONIC retrieves pseudo-captions from nearest neighbors and extracts low-frequency structure from a similarity graph within each batch" caption="Figure 2 from the LACONIC paper. The left panel shows how we obtain pseudo-captions and train the model. The right shows how we extract low-frequency structure from the strongest similarities to build a training target for relationships between samples." >}}

Alongside the usual image–text alignment with pseudo-captions, LACONIC builds a graph for each training batch using features from the frozen visual encoder. It keeps only strong similarities and extracts the graph’s low-frequency structure. This gives us a target that describes which samples should be close to one another without requiring us to trust every borrowed caption. We use the same target to constrain relationships among the image representations and among the text representations.

With training data held constant, LACONIC averaged 69.8% balanced accuracy across two zero-shot tasks, 3.2 percentage points above the strongest pseudo-captioning baseline (Table 1). A separate experiment asked how many captions we needed. With the full image pool and only 20% of the captions, balanced accuracy on PatchCamelyon was 63.3%, down 1.7 percentage points from the run with all the captions (Figure 4). We kept all the images in this experiment. The 20% refers to the captions alone, and the result on PatchCamelyon didn’t hold across all tasks.

## Papers and collaboration

We delivered the models to our industry partner, LBP. The work also led to [patent application CN120910295A](https://patents.google.com/patent/CN120910295A/en) on cross-modal training and retrieval. Two papers were accepted at AAAI 2027.

- *Pivot: Pathology Vision Ontology Text Alignment*
- *LACONIC: Scaling up Pathology Visual-Language Pretraining Data with Numerous Images and Limited Captions*
