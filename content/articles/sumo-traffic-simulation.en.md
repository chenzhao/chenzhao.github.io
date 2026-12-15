+++
title = 'Traffic Flow Simulation with SUMO'
layout = 'project'
ai_translation = true
translation_source_language = 'zh'
+++

## Experiment 1: Cutting in and spontaneous congestion waves

This SUMO experiment tests how the share of drivers who accept smaller gaps when cutting in affects midpoint traffic flow, congestion waves, and queues at the entry under different entry demands.

The experiment crosses 16 entry demand levels from 6,000 to 7,500 vehicles per hour with seven shares of drivers who cut in, from 0% to 30%. Each combination was run with 20 random seeds, for 2,240 simulations. The line charts summarize demands from 6,000 to 6,400 vehicles per hour and show 95% bootstrap confidence intervals across seeds. Dots on the heatmaps mark cells where the entry queue grew persistently in at least 11 of 20 runs.

- **More cutting in reduced throughput at lower demand.** At entry demands of 6,000–6,400 vehicles per hour, raising the share from 0% to 30% reduced mean midpoint flow from 6,186 to 5,373 vehicles per hour, a 13.2% drop. The highest midpoint flow in the grid was about 6,415 vehicles per hour, at 0% cutting in and an entry demand of 6,500 vehicles per hour.
- **Congestion waves appeared at lower demand, and their incidence climbed before levelling off.** Across the same lower-demand range, mean incidence rose from 3% with no cutting in to 26%, 58%, and 85% at shares of 5%, 10%, and 15%, then levelled off at 92%–93%. The first tested demand at which incidence reached 50% fell from 6,700 vehicles per hour at 0% to 6,400 at 5% and 6,200 at 10%. At 15%, it reached the lowest tested demand of 6,000 vehicles per hour.
- **Persistent entry queues also appeared at lower demand.** The first tested demand at which queues grew persistently in a majority of runs fell from 6,800 vehicles per hour at shares of 0%–5% to 6,700 at 10%–15% and 6,600 at 20%–30%. At 6,900 vehicles per hour and above, all runs had persistent entry queues across all shares. At 7,400–7,500 vehicles per hour, congestion waves were rarely detected, while midpoint flow was only about 2,700–3,020 vehicles per hour and the entry queues persisted.

### Midpoint flow

![Mean midpoint flow falls as the share of drivers who accept smaller gaps rises at lower entry demands](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/flow_profile.en.svg)

![Midpoint flow by entry demand and driver share, with dots marking persistent entry queues](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/flow_heatmap.en.svg)

### Congestion wave incidence

![At lower entry demands, congestion wave incidence rises with the share of drivers accepting smaller gaps and levels off](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/wave_profile.en.svg)

![Congestion wave incidence by entry demand and driver share, with dots marking persistent entry queues](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/wave_heatmap.en.svg)

## Experiment 2: Variable speed limits after an incident

This experiment compares SPECIALIST (V1), SPECIALIST-Dynamic (V4), and SPECIALIST-Delay (V5) against uncontrolled recovery to see whether they clear congestion sooner, reduce total vehicle delay, and improve both outcomes after the blocked lane reopens.

The experiment combines six entry demand levels, blockage durations of 5, 10, and 20 minutes, and five incident command times, for 90 scenarios. The figures show V1, V4, and uncontrolled recovery for the same scenarios. The V5 results come from the experiment data tables. Each point in the line charts summarizes 15 scenarios with congestion after reopening. The table below each chart gives the mean time from reopening to recovery. Each heatmap cell covers five incident times, and the left panel shows uncontrolled recovery times. A grey dash marks zero activations. A triangle marks activation at some of the five times.

- **V4 cleared congestion fastest on average, and V5 saved the most total delay.** Across the 75 scenarios with congestion after reopening, V1, V4, and V5 shortened mean recovery time by 34, 94, and 68 seconds, respectively. They saved 0.93, 1.13, and 1.14 vehicle-hours of total delay and improved both outcomes in 70.7%, 80.0%, and 74.7% of scenarios, respectively. V4 recorded the fastest mean recovery in all five incident-time groups, clearing congestion 89–99 seconds sooner. V4 and V5 saved similar amounts of delay on average.
- **Short blockages yielded the most consistent benefits.** At 4,800–6,000 vehicles per hour and blockage durations of 5 or 10 minutes, all three strategies improved both outcomes at every tested incident time. V4 shortened recovery by an average of 236 seconds at 5,700 vehicles per hour with a 10-minute blockage. V5 saved an average of 3.18 vehicle-hours at 6,000 vehicles per hour with a 5-minute blockage.
- **For 20-minute blockages, results depended on demand.** At 4,800 vehicles per hour, V4 and V5 improved both outcomes at all five incident times, while V1 did so at one. At 5,200 vehicles per hour, only V4 improved both outcomes, in four of five cases. At 5,500 vehicles per hour all three strategies reduced average total delay, but V4 and V5 prolonged mean recovery. At 5,700 vehicles per hour all three prolonged mean recovery and increased mean total delay.
- **Speed limits were activated selectively.** At 3,000 vehicles per hour, none of the strategies activated. At 6,000 vehicles per hour with a 20-minute blockage, V4 and V5 did not activate. V1 activated at four of five incident times and increased total delay by an average of about 0.20 vehicle-hours.

### Reduction in recovery time

![Percentage reduction in recovery time relative to natural recovery by incident time, with a table of mean recovery times](/images/articles/sumo-traffic-simulation/incident-vsl/recovery_profile.en.svg)

![Uncontrolled recovery time and mean recovery time saved by V1 and V4 across entry demands and blockage durations](/images/articles/sumo-traffic-simulation/incident-vsl/recovery_heatmap.en.svg)

### Total delay saved

![Percentage reduction in total delay relative to natural recovery by incident time, with a table of mean recovery times](/images/articles/sumo-traffic-simulation/incident-vsl/delay_profile.en.svg)

![Uncontrolled recovery time and mean total delay saved by V1 and V4 across entry demands and blockage durations](/images/articles/sumo-traffic-simulation/incident-vsl/delay_heatmap.en.svg)

### Scenarios improving both outcomes

![Share of cases where V1 and V4 improved both outcomes by incident time, with a table of recovery times](/images/articles/sumo-traffic-simulation/incident-vsl/joint_profile.en.svg)

![Uncontrolled recovery time and the share of cases where V1 and V4 improved both outcomes across demands and blockage durations](/images/articles/sumo-traffic-simulation/incident-vsl/joint_heatmap.en.svg)
