+++
title = 'Distributed Full-Batch GNN Training'
description = 'Reducing communication across devices during full-graph training of large-scale graph neural networks.'
project_period = '2020 - 2021'
affiliation = 'HKUST'
draft = false
weight = 50
links = [
  { name = "Code", url = "https://github.com/chenzhao/light-dist-gnn" },
  { name = "SANCUS paper", url = "https://vldb.org/pvldb/vol15/p1937-peng.pdf" },
  { name = "Award announcement", url = "https://cse.hkust.edu.hk/News/VLDB2022/" },
]
layout = 'project'
aliases = ['/projects/distributed-full-batch-gnn-training/']
ai_translation = true
translation_source_language = 'zh'
translation_source_hash = '7de637409f6e5b350eaab58d4aba2598fa52c7dee5fb84c2c8b8a81f08314547'
+++

Splitting a large graph across GPUs lets us divide up the computation. The nodes still depend on one another, though, so the devices have to keep exchanging representations of neighboring nodes during training. Communication can easily become the biggest expense. We wanted to find out how much of it we could avoid while preserving model quality.

SANCUS caches earlier node representations and checks how stale they are before deciding whether to broadcast an update in each round. To assess the effects of reusing old information, we also analyzed the approximation errors in the representations and gradients, as well as convergence. In the [experiments reported in the paper](https://vldb.org/pvldb/vol15/p1937-peng.pdf), communication volume fell by up to 74%. Average throughput was at least 1.86 times that of the comparison methods, with no loss in predictive accuracy.

I designed and implemented the distributed full-batch GNN training framework. The [light-dist-gnn repository](https://github.com/chenzhao/light-dist-gnn) contains the training and experiment code. It supports caching node features and graph partitions, distributed GAT, graphs in compressed sparse row (CSR) format, and half-precision training. The training code uses PyTorch.

This work received the [VLDB 2022 Best Regular Research Paper Award](https://cse.hkust.edu.hk/News/VLDB2022/).
