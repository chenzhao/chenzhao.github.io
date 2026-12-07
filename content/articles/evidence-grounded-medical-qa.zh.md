+++
title = '基于证据的医学问答'
description = '围绕临床问题开展医学证据检索、问答系统开发和证据筛选方法研究。'
project_period = '2025 - 2026'
affiliation = 'MDI Lab, HKUST(GZ)'
draft = false
translate = false
weight = 10
links = [
  { name = "MEGA 项目页", url = "https://mega-evidenceqa.github.io/" },
  { name = "MEGA 代码", url = "https://github.com/mega-evidenceqa/MEGA" },
  { name = "MEGA 论文", url = "https://openreview.net/forum?id=PsPjtMRFBs" },
  { name = "在线演示", url = "https://mdi.hkust-gz.edu.cn/evidence_qa" },
]
layout = 'project'
aliases = ['/projects/evidence-grounded-medical-qa/']
+++

做医学问答，光给出一个听起来合理的答案还不够：读者得知道它依据的是哪一段指南或哪一项研究。我们给广州一家医院的科室做问答系统时，遇到一个具体的问题：检索回来的文献往往都和提问有关，但有的在重复同一条结论，有的只回答了一半，还有的针对不同的患者人群。它们不一定都值得放进模型的上下文。

这个项目既做面向科室的医学问答系统，也研究怎样从生物医学文献中找到有用的证据。MEGA 是其中一项成果，解决的是候选证据已经找到之后、该选哪几段的问题。

## MEGA：在长度预算内筛选证据

这里的「证据」指供问答模型引用的指南或文献片段。挑选对回答有用的片段，与按研究设计和可信度评价临床证据，是两件不同的事。

### 先找，再挑

系统把一个复杂问题拆成几个互补的子查询，通过混合检索从科室资料、指南和相关论文中收集候选片段。然后用一个冻结的语言模型打分：加入一段文字后，模型处理这个问题时的内部表示发生了怎样的变化？MEGA 用这些隐层信号估计片段对回答的贡献，不只看它和问题有多相关。

{{< figure src="/images/project-covers/medical-qa.webp" link="/images/project-covers/medical-qa.webp" alt="MEGA 先扩展子查询并检索候选，再估计片段贡献，在长度预算内选证据，最后生成带证据的回答" caption="MEGA 的流程：广泛召回候选证据，估计每段的贡献，在文本预算内挑出一组证据，再交给生成模型。" >}}

片段有长有短，不能简单地按分数取前几名。我们把分数当作价值、文本长度当作成本，用背包问题的近似算法（FPTAS）在 token 预算内选出一组证据。算法的近似保证针对这个可加的打分目标；它并不保证证据能覆盖问题的每个方面，也不保证生成答案一定正确。

### MEGA 的实验结果

在 CRC-EvidenceQA 和 Med-EvidenceQA 上，论文比较了三种回答生成模型和五种医疗 RAG 基线。相较次优基线，MEGA 的回答质量和证据 F1 平均相对提高了 8.8% 和 38.8%。这两个数字来自[论文实验](https://mega-evidenceqa.github.io/#results)，衡量的是问答与证据选择的表现，不是临床效果。

MEGA 论文被 [NeurIPS 2026](https://neurips.cc/virtual/2026/loc/sydney/poster/152857) 接收。部分打分与评估代码已公开，完整复现所需组件的开放情况见 [MEGA 代码仓库](https://github.com/mega-evidenceqa/MEGA#release-status)。

## 临床问答系统与片段检索

我带领博士生开展方法研究和系统开发。使用 MEGA 筛选证据的问答系统已在广州一家医院部署，也有公开的[在线演示](https://mdi.hkust-gz.edu.cn/evidence_qa/)。

在另一项证据检索工作中，我们的 USTGZ-MDI 团队在[第 14 届 BioASQ 挑战赛](https://www.bioasq.org/participate/fourteenth-challenge-winners) Task 14b 的 A 阶段第 4 批次中获得片段检索第一。
