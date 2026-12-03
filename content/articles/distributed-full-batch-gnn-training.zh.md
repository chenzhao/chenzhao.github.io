+++
title = '分布式全批量图神经网络训练'
description = '减少大规模全图 GNN 训练中的跨设备通信。'
project_period = '2020 - 2021'
affiliation = 'HKUST'
draft = false
translate = false
weight = 50
links = [
  { name = "代码仓库", url = "https://github.com/chenzhao/light-dist-gnn" },
  { name = "SANCUS 论文", url = "https://vldb.org/pvldb/vol15/p1937-peng.pdf" },
  { name = "获奖介绍", url = "https://cse.hkust.edu.hk/News/VLDB2022/" },
]
layout = 'project'
aliases = ['/projects/distributed-full-batch-gnn-training/']
+++

把一张大图分到多张 GPU 上，计算可以拆开，节点之间的依赖却仍然存在。训练时，各设备需要反复交换相邻节点的表示；通信很容易成为主要开销。这项工作研究如何减少这些交换，而不牺牲模型效果。

SANCUS 缓存历史节点表示，根据表示的陈旧程度决定是否广播更新，而不是每轮都重新发送。工作同时分析了表示与梯度的近似误差以及收敛性，约束复用历史信息所带来的影响。[论文](https://vldb.org/pvldb/vol15/p1937-peng.pdf)中的实验报告，通信量最多减少 74%，平均吞吐率至少达到对比方法的 1.86 倍，且没有损失预测准确率。

我设计并实现了相关的分布式全批量 GNN 训练框架。[light-dist-gnn](https://github.com/chenzhao/light-dist-gnn) 仓库保留了训练与实验代码，支持节点特征缓存、图分区缓存、分布式 GAT、CSR 图和半精度训练；训练部分依赖 PyTorch。

相关工作获 [VLDB 2022 最佳常规研究论文奖](https://cse.hkust.edu.hk/News/VLDB2022/)。
