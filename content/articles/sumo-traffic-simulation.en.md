+++
title = 'Traffic Flow Simulation with SUMO'
layout = 'project'
affiliation = 'Personal'
project_period = 2026
description = 'I used SUMO to test a few theories and hunches about traffic flow.'
ai_translation = true
translation_source_language = 'zh'
links = [{name = "Background", url = "/en/articles/about-traffic-flow/"}, {name = "Experimental data and code", url = "https://github.com/chenzhao/traffic-simulation"}]
+++

After reading up on traffic flow (see [On Traffic Jams](/en/articles/about-traffic-flow/)), I was itching to try a few things for myself. Thanks to AI, writing the code for experiments like these now costs next to nothing.

**In short**, even with a simple model of driver behavior, I could get phantom traffic jams to form spontaneously in SUMO. The simulations also suggest there’s room to improve variable speed limit (VSL) algorithms. And they confirmed my hunch that the share of drivers who cut in affects how many vehicles get through.

## Experiment 1 — Cutting in and spontaneous congestion waves

I used the same 12 km stretch of three-lane highway throughout, with no ramps along the way. I varied how many vehicles tried to enter the road (16 levels from 6,000 to 7,500 vehicles per hour) and the share of drivers who cut in (seven levels from 0% to 30%).

SUMO gives you plenty of parameters to describe how people drive. I had Chinese expressways in mind when I picked two to vary. I left the rest at their defaults, including a time headway of 1 second and a minimum gap of 2.5 meters at a standstill.

If everyone wants to drive at the same speed, there’s little to gain from changing lanes. So I used `speedFactor` to set four desired speeds of 110, 120, 130, and 144 km/h, with 25% of drivers in each group.

I modeled cutting in with `lcAssertive`, which controls how small a gap a driver will accept when changing lanes. With `lcAssertive = 2`, a driver will change lanes with just half the gap SUMO normally considers safe. Each of the four speed groups had the same share of drivers who cut in.

Two findings stood out.

- **When traffic was light, a higher share of drivers cutting in meant fewer vehicles got through.** At entry demands of 6,000–6,400 vehicles per hour, I raised that share from 0% to 30%. Average flow at the midpoint of the road fell from 6,186 to 5,373 vehicles per hour, a drop of 13.2%.

- **Congestion waves formed more often as the share of drivers who cut in rose.** At lower demand, waves appeared in 3% of runs when no one cut in. As the share of drivers who cut in rose to 5%, 10%, and 15%, the share of runs with a wave rose to 26%, 58%, and 85%, respectively. After that, it leveled off. By then, almost every run had a traffic jam. You can see this in the plots below.

The share of drivers who cut in made a big difference across demand levels. I ran each combination with 20 different random seeds. A dot on the heatmap means the queue at the entrance kept growing in at least 11 of the 20 runs. In other words, more vehicles were trying to enter than the road could handle even under ideal conditions.

![Traffic flow at the midpoint of the road for each combination of entry demand and share of drivers who cut in](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/flow_heatmap.en.svg)

Here’s the average effect on flow at lower entry demands.

![At lower entry demands, average midpoint flow falls as the share of drivers who cut in rises](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/flow_profile.en.svg)

Here’s how often congestion waves formed over the same range.

![At lower entry demands, the likelihood of a congestion wave rises with the share of drivers who cut in and then levels off](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/wave_profile.en.svg)

If you set aside the dotted cells at 6,800 vehicles per hour and above, the correlation between cutting in and congestion waves looks pretty strong.

![Congestion wave incidence by entry demand and share of drivers who cut in. Dots mark persistent queues at the entrance.](/images/articles/sumo-traffic-simulation/ghost-grid-expanded/wave_heatmap.en.svg)

## Experiment 2 — Variable speed limits after an incident

I kept the same road and driver settings, except that no one cut in this time. I simulated an incident that blocked one lane for a set period. Six entry demand levels, three blockage durations (5, 10, and 20 minutes), and five incident start times gave me 90 scenarios.

I tried SPECIALIST first, and sure enough, it worked. The idea is simple. Use the current traffic conditions to predict when and where the jam will clear. Then set a speed limit upstream so that a car entering the zone reaches that spot just as the jam disappears. That way, the car never catches up to the queue.

What held SPECIALIST back was the mismatch between its traffic flow model and what actually happened on the road. So I tried measuring the congestion and recalculating the speed limit plan every 30 seconds. SPECIALIST bases its plan on the initial conditions, but the jam keeps changing. Replanning helped, as you’d expect, though it would be tricky to do in practice. There’s another approach in the code that you can ignore. I’d meant to have AI use earlier results to refine the model and improve its predictions, but the implementation went off track.

I looked at two measures. How long did it take for the jam to clear once the lane reopened? How much time did drivers lose in total? The jam cleared noticeably sooner, but total delay fell only slightly. SPECIALIST-Dynamic, the version that replans every 30 seconds, did better than the original on both counts. That suggests there’s still room, at least in theory, to get more traffic through.

Here’s how much sooner the jam cleared.

![Percentage reduction in recovery time compared with no variable speed limits, with a table of mean recovery times in seconds](/images/articles/sumo-traffic-simulation/incident-vsl/recovery_profile.en.svg)

And here’s how much total delay that saved.

![Percentage reduction in total delay compared with no variable speed limits, with a table of mean total delay per scenario in vehicle-hours](/images/articles/sumo-traffic-simulation/incident-vsl/delay_profile.en.svg?v=47e87cd2ba)

I’ve put the [code and data on GitHub](https://github.com/chenzhao/traffic-simulation).
