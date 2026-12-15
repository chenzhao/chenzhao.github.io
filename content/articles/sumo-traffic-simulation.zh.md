+++
title = 'SUMO 交通流量模拟'
layout = 'project'
affiliation = 'Personal'
project_period = 2026
description = '用 SUMO 验证一些交通理论和猜想'
translate = false
links = [{name = "基础知识", url="/zh/articles/about-traffic-flow/"}, { name = "实验数据和代码", url = "https://github.com/chenzhao/traffic-simulation" }]
+++


学习了一些交通知识 ( [关于堵车](/zh/articles/about-traffic-flow/) ) , 不免技痒想自己验证一下. 感谢 AI, 这样的代码工作几乎零成本了.

tldr: 用 SUMO 验证了自发幽灵堵车在简单的司机模型上确实成立; VSL 算法在理论上还有改进空间; 另外还验证了个朴素的猜想: 加塞司机比例影响交通流量.


## 实验一：加塞与自发拥堵波

固定的 12km,  3 车道封闭道路环境, 分别变化:  6,000–7,500 辆/小时的 16 档入口车辆 和  0%–30% 的 7 档加塞型司机占比.

SUMO司机的参数有很多, 我按照对中国高速的理解简化成了两个, 其他参数默认 (跟车时距 1 秒，最小静止间距 2.5 米, etc. ).

必须要有车速区别才有变道获益, 所以先定义 期望车速/speedFactor	110、120、130、144 km/h	各 25% .

加塞是用换道激进程度/lcAssertive 定义的, 加塞型司机lcAssertive=2 表示一半的标准安全间距就会变道, 等分布在四挡期望车速中. 安全间距也是 SUMO 默认.

验证了这两个结论:
- **车不多的时候，加塞比例越高，实际流量越少。** 入口为 6,000–6,400 辆/小时时，加塞型司机占比从 0% 增至 30%，平均断面流量从 6,186 降至 5,373 辆/小时，下降 13.2%。

- **加塞比越高, 拥堵波越多** 低流量是拥堵波发生率从 0% 加塞时的 3% 升至 5% 加塞时的 26%、10% 加塞时的 58% 和 15% 加塞时的 85%，然后基本饱和,就是一直堵. (图在后边)


可以看出各档流量下加塞比例的影响都很大.
(每组参数运行 20 个随机种子，热力图中的圆点表示 20 次运行中至少 11 次出现持续入口积压, 即入口流量已经超过了道路理想承载能力. )

![各入口需求与加塞型司机占比组合的断面流量](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/flow_heatmap.svg)

汇总一个平均影响:

![较低入口需求下，平均断面流量随加塞型司机占比上升而下降](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/flow_profile.svg)


拥堵波的图:

![较低入口需求下，拥堵波发生率随加塞型司机占比上升而增加并趋稳](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/wave_profile.svg)

6800 以上有圆点的不算, 可以说相关性很高了:
![各入口需求与加塞型司机占比组合的拥堵波发生率，圆点标示持续入口积压](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/wave_heatmap.svg)


## 实验二：事故解除后的动态限速

场地和司机设定和前边一样, 只是没有加塞, 在一条车道加入一个有时长的事故. 6 档入口流量、5／10／20 分钟三档事故占道时长和 5 个事故发生时刻，共 90 个场景。

先试了 SPECIALIST, 发现果然有效. 它的主要思路是先测量拥堵情况, 然后设置一个限速区域, 让区域起点的车恰好不要碰到拥堵, 即在预计拥堵消散时到达消散的位置, 非常简单直接.

然后发现 SPECIALIST 的效果不够理想是因为实际路况和流量模型并不一样, 给了一个 naive 改进: 每 30 秒重新测量拥堵重新规划. 因为 SP 是根据最初状态给的解, 而堵车状态是动态变化的, 这个思路显然有效, 只是实际应用不容易. 代码里另一个思路本意是让 AI 根据前边结果修正模型去预测得更准, 但实现偏了, 无视吧.

看两个指标，事故处理完毕之后拥堵消除的时间 和 车辆总延误时间. 散堵效果明显, 但总延误减少不多. Dynamic 两个指标都有提高, 说明道路流量还有理论上的提升空间呀.


提前散堵时间:

![相对自然恢复的散堵用时缩短比例，附平均散堵用时表](/images/articles/sumo-traffic-simulation/incident-vsl/recovery_profile.svg)


节省总延误:

![相对自然恢复的总延误减少比例，附平均散堵用时表](/images/articles/sumo-traffic-simulation/incident-vsl/delay_profile.svg)

代码和数据都放 github 了 [这里](https://github.com/chenzhao/traffic-simulation)
