+++
title = '病理视觉语言基础模型'
description = '围绕医学概念对齐与弱监督预训练，构建病理图像和文本的共同表示。'
project_period = '2024 - 2026'
affiliation = 'MDI Lab, HKUST(GZ)'
draft = false
translate = false
weight = 20
links = [
  { name = "相关专利申请", url = "https://patents.google.com/patent/CN120910295A/en" },
  { name = "合作方 LBP", url = "https://en.gzlbp.com/About-LBP" },
  { name = "合作方数字病理产品", url = "https://en.gzlbp.com/digital-pathology" },
]
layout = 'project'
aliases = ['/projects/pathology-vision-language-models/']
+++

一张病理图块可能同时有腺体、坏死和细胞异型等特征，图注却只写了其中一项。更多图块则根本没有图注。我与 LBP 和多家医院合作，带领博士生及研究助理从这两个问题入手：Pivot 补足已有图注遗漏的概念，LACONIC 则让缺少图注的图块也能参与训练。

## Pivot：补足图注里的病理概念 {#pivot}

我们从 OncoTree 的 4,208 个条目和 17,404 段整理过的概念描述构建本体库。几套预训练病理编码器分别计算图块与概念的相似度。不同编码器给出的分数不能直接相加，所以先把每个分数换算成对应概念下的分位数，再综合排序，为每张图块保留最相关的三个概念。

{{< figure src="/images/project-covers/pathology-pivot-fig2.png" link="/images/project-covers/pathology-pivot-fig2.png" alt="Pivot：从本体库检索图块相关概念，再以图注和概念描述共同训练" caption="Pivot 论文图 2。左：病理本体库；中：离线概念检索；右：保留原图注的本体引导训练。" >}}

训练时不改写原图注。原有的图文对齐照常进行，检索出的概念描述作为独立的文本目标；共享概念的不同图块，也被当作正样本彼此拉近。这样改的是训练信号，不必换掉模型架构。

在训练设置分别保持一致的两组对照里，加入 Pivot 后，Quilt-Net 和 KEP 在三项零样本分类任务上的平均加权 F1 分别提高了 9 和 11 个百分点（表 1）。用 290 万对公开图文训练的 Pivot-H，在九项病理图块零样本分类任务上取得平均 0.73 的加权 F1 和 0.76 的平衡准确率，是论文比较表中的最高平均点估计（表 2）。

## LACONIC：让没有图注的图块参与训练 {#laconic}

给未标注图块配一条近邻图块的图注并不难，难的是判断这条图注能不能信：两张图长得像，不一定表达同一个病理概念。LACONIC 用冻结视觉编码器做近邻检索，从约 87 万对公开图文中借来伪图注。训练规模扩展到约 2.21 亿个来自 TCGA 的未标注组织图块；这里数的是图块，不是整张切片或病例。

{{< figure src="/images/project-covers/pathology-laconic-fig2.png" link="/images/project-covers/pathology-laconic-fig2.png" alt="LACONIC：近邻检索生成伪图注，再通过批内相似图提取低频关系" caption="LACONIC 论文图 2。左：伪图注和训练流程；右：从高相似度关系图中提取低频结构，构造关系监督目标。" >}}

除了用伪图注做常规图文对齐，LACONIC 还在每个训练批次里根据冻结的视觉特征建图，只保留较强的相似关系，再提取图中的低频结构。这个目标描述的是哪些样本彼此接近，而不是直接相信每一条借来的图注。训练用它同时约束图像端和文本端各自的关系表示。

在同数据设置下，两项零样本任务的平均平衡准确率为 69.8%，比表现最好的伪图注基线高 3.2 个百分点（表 1）。图注用量的实验回答的是另一个问题：固定图像池、只保留 20% 的图注时，PatchCamelyon 的平衡准确率为 63.3%，比使用全部图注的对照低 1.7 个百分点（图 4）。这不是将训练图像缩减到 20%，也不是在所有任务上都得到了同样的结果。

## 论文与合作

所研发的模型已交付合作方 LBP。相关成果还包括跨模态训练与检索的[专利申请 CN120910295A](https://patents.google.com/patent/CN120910295A/en)，以及以下两篇已被 AAAI 2027 接收的论文：

- *Pivot: Pathology Vision Ontology Text Alignment*
- *LACONIC: Scaling up Pathology Visual-Language Pretraining Data with Numerous Images and Limited Captions*
