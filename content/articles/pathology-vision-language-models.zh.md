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

这一方向关注两个相连的问题：怎样让病理图像中的形态与医学概念更好地对应，以及怎样利用大量缺少图文配对标注的图像进行训练。我与 LBP 和多家医院合作，带领博士生及研究助理开展了 Pivot 和 LACONIC 两项研究。

Pivot 把医学本体引入视觉语言对齐，让训练能够借助概念之间已有的联系。LACONIC 则采用基于图的去噪方法，将预训练扩展到 2.21 亿张未标注病理图像；在实验中，仅使用 20% 的带标注图像描述，就接近了完全监督训练的表现。

合作方的[数字病理业务](https://en.gzlbp.com/digital-pathology)包括切片扫描设备与辅助分析产品。我们的合作围绕病理基础模型展开，所研发的模型已交付合作方。相关成果还包括一项跨模态训练与检索的[专利申请 CN120910295A](https://patents.google.com/patent/CN120910295A/en)，以及两篇已被 AAAI 2027 接收的研究论文。
