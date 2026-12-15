+++
title = "On Traffic Jams"
date = "2026-11-16T19:56:11+08:00"
draft = false
translate = false
ai_translation = true
translation_source_language = "zh"
translation_source_hash = "b48a55421f18d5c1538b033f8ee26426c9dfb010d9afe4e7f3aeff0047723fbe"
+++

Whether you're behind the wheel or just along for the ride, you've probably caught yourself grumbling, “Stuck in traffic again? How come it's like this *every single day*?” Cities all over China are jammed. So are several big American cities and some of the more popular routes in the US. Even in *Cities: Skylines*, take your eye off the road for a minute and you've got a traffic jam. In the game you can just build more roads. In real life that's a little harder. What else can we do?

I did a bit of digging over the weekend. It turns out traffic flow theory (TFT) has been around for nearly a century. There's a whole slew of methods and models, and some of them have even made it out onto the road.

### A few things worth knowing

Let's start with the basics.

#### The simplest model of all — flow = speed × density ($q = vk$)

An American named Bruce D. Greenshields proposed a model like this back in 1935. His paper was one of the founding works of traffic flow theory.

Speed is self-explanatory. Density depends largely on how far apart the cars are. Obviously, there's an upper limit to each.

Here's the slightly counterintuitive bit. Most drivers follow the car ahead more closely when traffic slows down. If speeds drop just a little and the gaps between cars shrink a lot, you can actually get *more* cars past a given point per hour. So a slowdown doesn't necessarily mean a drop in flow.

The brute-force way to increase flow would be to hitch all the cars together into one long train. You'd get the highest possible density without sacrificing any speed. I guess we'll have to leave that one to self-driving cars.

#### Traffic jams travel

This one's a little counterintuitive too, though it's easy enough to see why it happens. People were already studying it in the 1950s.

<!-- The model gets a little more involved here. Let x be the position along the lane in a fixed coordinate system, and let k(x,t) be the traffic density at position x at time t. The simplest model holds at every point in space and time, q(x,t)=k(x,t)v(x,t). -->

Say there's a crash up ahead. Cars coming up behind it are moving along just fine until, over a short stretch of road, they slow down and join the jam. That short stretch is the upstream edge of the jam.

The curious thing is that this edge moves upstream, against the direction of traffic. Call free-flowing traffic state 1 and congested traffic state 2. The speed $w$ of the boundary between them is

$$
w = \frac{q_2 - q_1}{k_2 - k_1} = \frac{k_2 v_2 - k_1 v_1}{k_2 - k_1}.
$$

The derivation is pretty simple, too. Cars don't appear or disappear at the boundary. In any given second, as many cars must move away from it on the downstream side as reach it from upstream. Measured relative to the moving boundary, that gives us

$$
k_1(v_1 - w) = k_2(v_2 - w).
$$

Clearly $k_2 > k_1$, and usually $q_2 < q_1$. (If $q_2$ were higher, I'd hardly call it a jam. That would be the case we just saw, where traffic slows down and flow goes up.) So $w$ is usually negative, which means the jam spreads upstream.

This is called the Rankine–Hugoniot condition. We've written it here in discrete form. In fluid mechanics you usually see it in integral form, but the idea is the same. Who'd have thought a traffic jam had so much in common with the shock wave off a supersonic airplane? (That one may require a course in introductory aeronautics.)

There's an annoying consequence. By the time the wreck has been cleared and the original cause of the jam is gone, the back of the queue has already moved upstream. The jam sticks around. You have to wait for fewer cars to come in from upstream or for the downstream edge to catch up.

#### You don't need a crash to get a traffic jam

These are the so-called phantom traffic jams. One car slows down. The driver behind it may slow down a little more. A few rounds of that, with each driver slowing down more than the last, and you've got a jam. Even on a closed circuit, someone will always cut across a lane and make another driver slow down, or let their mind wander and end up braking harder than they had to. So phantom jams keep materializing out of thin air.

Going by the highly scientific sample I've collected from behind the wheel, this happens pretty often, especially on freeways where the cars are already packed pretty close together. [This study](https://doi.org/10.1088/1367-2630/15/10/103034) bears that out, too.

In 2008, researchers ran an experiment with real cars driving in a circle. [MIT has some more detailed simulations](https://math.mit.edu/sites/traffic/). In a [follow-up experiment in 2018](https://doi.org/10.1016/j.trc.2018.02.005), researchers added a single car whose job was to smooth out the changes in speed.

That car tried to keep its own speed as steady as possible. When the car ahead slowed down, it let the gap shrink as much as possible to absorb the slowdown. If it was already going fast enough and the car ahead suddenly took off, it didn't rush to catch up. That one car significantly reduced the fluctuations in speed and increased the flow of traffic around the whole circuit.

It's easy to see why. That car broke the chain of drivers braking one after another. Trouble is, hardly anybody drives like that in real life. Looks like we're back to counting on self-driving cars.

### What we can do about it

Besides building more roads, there are quite a few things we're already doing that work.

#### Ramp metering

Once you've got the basic idea, ramp metering comes pretty naturally. The more densely packed the cars on a freeway are, the more likely a jam becomes. Once a jam forms, flow drops. So one way to keep flow high is to control density. That's easy enough to do. When traffic on the freeway is light, let everybody on. When it gets heavy, let them on a few at a time.

There's a nice real-world test of how well this works. AI pointed me to [this report from Minnesota](https://www.dot.state.mn.us/rampmeter/pdf/finalreport/execsumm.pdf). Minnesota had installed a lot of ramp meters, but people were skeptical that they did any good. So the state tried switching them off. On four major freeways, traffic flow fell by 9%, average speed dropped by 22%, and the number of crashes rose by 26%. Quite a case for leaving the meters on.

I've run into ramp meters in the US. I looked it up and found that the Yangtze River Delta has them too. I've yet to see one in the Pearl River Delta. How about giving them a try on those stretches of freeway that clog up every weekend and holiday?

#### Green waves

You probably know the idea. Hit one green light and, if you keep to the right speed, you hit green after green all the way down the street. Green waves are common in China, especially in smaller cities and more remote areas.

At the right traffic volume, a green wave definitely helps traffic move more efficiently along a main road. Out on the street, things can get a little messier. Once the road gets congested, the same timing that worked so well before can actually make things worse, and the side streets feel it too. That may be why I see so few green waves in China's biggest cities. A county town often has just one main street and fairly light traffic. That's where a green wave really shines.

#### Variable speed limits (VSL)

As far back as the 1960s, traffic operators in Europe and the US were manually adjusting speed limits to suit the weather and traffic conditions. The original aim was safety. Over time, people realized that managing speeds could also ease congestion and keep traffic flowing.

The idea is to get everyone to slow down gradually, well before they reach the jam. Think back to how a jam forms and spreads. If fewer cars enter the jam each minute, its upstream edge moves back more slowly. With a bit of luck, the jam can disappear altogether. It's the same idea as the self-driving car we talked about earlier, using the space ahead of it to absorb a slowdown.

The results are pretty clear here, too. In [field trials in the Netherlands in 2009 and 2010](https://doi.org/10.1109/ITSC.2010.5624974), researchers found that one VSL algorithm could dissipate 77% of the traffic waves they studied.

Variable speed limits are widely used in Europe and the US. In China they're almost unheard of.

### A few other thoughts

One more thing that comes to mind is driving style. Obviously, the way people drive affects traffic. But it's hard to study driving styles experimentally, and just as hard to simulate them. Too many things go into how someone drives, including the traffic itself. So we still lack a comprehensive model of driving style and, with it, a systematic way to study the subject.

There are plenty of traffic simulators out there. [SUMO](https://eclipse.dev/sumo/) looks like the easiest one to use. I ran a few simulations of my own.<!-- and put them here — [Traffic Flow Simulation with SUMO](/en/articles/sumo-traffic-simulation/) -->
