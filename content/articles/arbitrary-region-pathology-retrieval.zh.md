+++
title = '病理图像任意区域检索'
description = '从整张病理切片中寻找形态与结构相近的任意区域。'
project_period = '2024 - 2025'
affiliation = 'MDI Lab, HKUST(GZ)'
draft = false
translate = false
weight = 30
links = [
  { name = "项目主页", url = "https://mcaloma.github.io/URICA_page/" },
  { name = "代码", url = "https://github.com/HKUSTMDI/URICA-CVPR26" },
  { name = "CVPR 论文页面", url = "https://cvpr.thecvf.com/virtual/2026/poster/38244" },
]
layout = 'project'
aliases = ['/projects/arbitrary-region-pathology-retrieval/']
+++

在病理切片上寻找相似区域，查询范围未必恰好是一个固定大小的方块，也未必与另一张切片有相同的朝向。URICA 希望保留这种自由：给定一个区域，在整张切片中寻找组织语义和空间结构都相近的区域，并允许旋转与缩放。

方法把查询区域表示成一组带有空间关系的图块锚点。找到局部相似图块后，还要检查这些匹配是否对应着一致的旋转角度和缩放比例，再据此重建候选区域。这样，系统比较的不只是某一小块组织的外观，也包括区域内部的结构。[项目主页](https://mcaloma.github.io/URICA_page/#section-method)介绍了这套表示与匹配方法。

[公开实现](https://github.com/HKUSTMDI/URICA-CVPR26#method-overview)使用 UNI 编码图块，通过 Milvus 检索候选匹配，再进行几何校验、区域重建和重排序。仓库也提供数据处理和实验脚本。

我主持了这项研究。实验覆盖 TCGA 的 24,811 张全切片图像，包含 29 种癌症亚型和 10 个解剖部位。工作以 Highlight 论文发表于 CVPR 2026。
