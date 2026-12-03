+++
title = 'Distributed Full-Batch GNN Training'
description = 'Reducing communication in distributed full-graph GNN training.'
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
+++

Splitting a large graph across GPUs distributes the computation, but does not remove the dependencies between its nodes. Workers still exchange neighboring node representations repeatedly. This communication can dominate training time, so we studied when an exchange could be avoided without harming the model.

SANCUS keeps historical node representations in a cache and uses their staleness to decide when to broadcast updates. The analysis bounds representation and gradient errors and establishes convergence. In the [paper's experiments](https://vldb.org/pvldb/vol15/p1937-peng.pdf), communication fell by up to 74%, with average throughput at least 1.86 times that of the compared methods and no loss of prediction accuracy.

I designed and implemented the distributed full-batch GNN training framework. The [light-dist-gnn](https://github.com/chenzhao/light-dist-gnn) repository contains the training and experiment code, including node-feature and graph-partition caches, distributed GAT, CSR graphs, and half-precision training. The training code depends on PyTorch.

The work received the [VLDB 2022 Best Regular Research Paper Award](https://cse.hkust.edu.hk/News/VLDB2022/).
