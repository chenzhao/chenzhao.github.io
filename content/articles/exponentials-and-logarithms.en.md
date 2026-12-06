+++
title = 'Exponentials and Logarithms'
date = '2025-12-05T00:00:00+08:00'
draft = false
categories = ['math']
+++

*This article was translated from the original Chinese by AI.*

Some things naturally multiply: the probabilities of independent events, the numbers of ways different stages can turn out, and the gains of amplifiers connected in series. What if you want a measure that adds instead? Think of thermodynamic entropy or gain in decibels. With a little regularity, a logarithm is the only way to turn those products into sums.

In mathematical terms, if a differentiable function satisfies $\phi(xy)=\phi(x)+\phi(y)$ for positive $x$ and $y$, it has to be of the form $\phi(x)=c\ln x$. The proof is short. Hold $x$ fixed and differentiate with respect to $y$ to get $x\phi^{\prime}(xy)=\phi^{\prime}(y)$. Setting $y=1$ gives $x\phi^{\prime}(x)=\phi^{\prime}(1)$, so $\phi^{\prime}(x)=c/x$. And since $\phi(1)=0$, there is no extra constant to add. In the other direction, the continuous, positive solutions of $\psi(s+t)=\psi(s)\psi(t)$ are the functions $\psi(t)=e^{ct}$.

Put a little more abstractly, the continuous homomorphisms from the additive group of real numbers to the multiplicative group of positive real numbers are precisely these exponentials. You can see the same idea either in the derivative or in the limit of repeated compounding. Start with

$$f(x+y)=f(x)f(y).$$

Then

$$\frac{f(x+y)-f(x)}{y}=f(x)\frac{f(y)-1}{y}.$$

Let $y$ tend to zero and you get

$$f^{\prime}(x)=f(x)f^{\prime}(0).$$

Now split $t$ into $n$ equal steps. Applying the same rule over and over gives

$$f(t)=f\left(\frac{t}{n}\right)^n.$$

For large $n$, each factor is close to $f(0)+f^{\prime}(0)t/n=1+f^{\prime}(0)t/n$. In the limit,

$$f(t)=\lim_{n\to\infty}\left(1+f^{\prime}(0)\frac{t}{n}\right)^n.$$

So turning products into sums, growing at a rate proportional to your current size, and compounding in ever smaller steps are three ways of looking at the same thing. Set the proportionality constant to $1$, and you get the familiar function that equals its own derivative.

#### Probability and Information

The clearest example is the amount of information in an event. Learning that two independent events happened should give you the sum of the information from each one. More generally, it shouldn't matter how you arrive at the same piece of information.

Take three nested events $A\subseteq B\subseteq C$, and suppose you already know that $C$ happened. You could learn that $A$ happened right away. Or you could first learn that $B$ happened, then learn that $A$ happened. The amount of information should be the same either way:

$$I(A\mid C)=I(B\mid C)+I(A\mid B).$$

The corresponding conditional probabilities multiply:

$$P(A\mid C)=P(B\mid C)P(A\mid B).$$

There's our pattern again. If the information depends only on the probability, then $I=\phi(P)$ must satisfy $\phi(xy)=\phi(x)+\phi(y)$. It has to be logarithmic. The minus sign in $-\log p$ makes the result intuitive: the less likely an event was, the more you learn when it happens.

That's why logarithms and exponentials keep turning up wherever there's probability, especially in statistical machine learning. A higher logit means a class is more likely. If increments in a score are to add while their effects on relative probability multiply, the weights must be exponential in the logits. Normalize those weights, with the usual choice of scale, and you get softmax. A logit itself is often a linear combination of features: in that model each feature contributes an additive term to the score, or equivalently, a multiplicative factor to the class's unnormalized weight.

A brief detour. Once you've accepted $-\log p$ as the information in an outcome, Shannon entropy is just the average of that quantity over a distribution. Use base 2 and the information is measured in bits: the entropy is the ideal average code length.

Cross-entropy, $H(p,q)=-\sum_x p(x)\log q(x)$, is what you get when the outcomes come from $p$ but you work out their information using $q$. In coding terms, you've built your code for the wrong distribution. The KL divergence tells you how much that costs: it's the gap in average information, or the extra code length.

Mutual information, $I(X;Y)=H(X)-H(X\mid Y)$, asks how much uncertainty about $X$ goes away once you observe $Y$. If the two are independent, none of it goes away. In coding terms, it's the average number of bits you can save when $Y$ is already known.

#### Elo Ratings

Elo ratings are a particularly nice application. There are two common ways to model who will win, or more generally to compare two contestants. In a Thurstone model, both contestants' performances are normally distributed; the win probability comes from the normal distribution of the difference. In a Bradley–Terry model, each contestant has a positive strength, and their chances of winning are proportional to their respective strengths. The odds are therefore a ratio of strengths. Strengths on that scale are awkward to compare by subtraction, so take their logarithms.

The idea behind Elo is to give each player a number that reflects how well they do over a series of matches. In the Bradley–Terry version, when players $A$ and $B$ meet, $A$'s expected score is

$$E_A=\frac{1}{1+10^{(R_B-R_A)/400}}.$$

It's an *expected score*, not necessarily a win probability, because a draw also counts. After the match, update the rating with $R^{\prime}=R+K(S-E)$, where $S$ is the actual score and $E$ the expected score. Common values of $K$ are 16 and 32.

A good rating system makes the gap between two numbers meaningful: who is favored, and by how much? The Elo rating gap is proportional to the log of the ratio of their expected scores. Without draws, this ratio is the odds of one player beating the other—the same sense of *odds* used in logistic regression and sports betting.

$$\frac{E_A}{E_B}=10^{(R_A-R_B)/400},\qquad R_A-R_B=C\log(E_A/E_B).$$

The base of 10 and the 400-point scale are meant to make this easier to remember and the odds easier to work out. (Well, easier in theory.) A 400-point gap means odds of 10 to 1, an 800-point gap means 100 to 1, and so on.

You can see the same logarithm argument here. Ignore draws, so $P(A>B)+P(A\lt B)=1$. Think of matches against different opponents as independent, and suppose the model's odds compose multiplicatively across opponents. For three players $A$, $B$, and $C$ in order of increasing rating, the score differences add:

$$d(A,C)=d(A,B)+d(B,C).$$

The odds multiply:

$$\frac{P(A>C)}{P(C>A)}
=\frac{P(A>B)}{P(B>A)}\frac{P(B>C)}{P(C>B)}.$$

So the score difference has to be proportional to the log of the odds. Or, looking the other way, the odds have to be exponential in the rating difference: $P(A>B)/P(B>A)=e^{c[R(A)-R(B)]}$, where $c$ sets the rating scale.

#### Thermodynamics and Statistical Mechanics

Maxwell used the same idea in early statistical mechanics. He assumed that the distribution of molecular velocities didn't favor any direction: it depended on a molecule's speed, or equivalently on its kinetic energy. A molecule moving at $(0,3,4)$ and one moving at $(5,0,0)$ have the same speed. The velocity density can therefore be written as

$$f(v_x,v_y,v_z)=F(v_x^2+v_y^2+v_z^2).$$

He also assumed that the components of velocity were independent:

$$f(v_x,v_y,v_z)=\phi(v_x)\phi(v_y)\phi(v_z).$$

Once again, there's a sum on one side and a product on the other. A short derivation gives a velocity density proportional to an exponential in the squared speed, and a density for each component proportional to an exponential in that component's square. Boltzmann extended the idea from kinetic energy to a particle's total energy, and also used the number of microstates to define thermodynamic entropy.

Feynman gives a neat derivation in his discussion of statistical mechanics. Start with the ideal gas law $PV=NkT$, or $P=nkT$, where $n$ is the number of molecules per unit volume. How much does gravity change the pressure between the bottom and the top of a gas? Picture a tall, sealed column of air at a uniform temperature. Take a thin slice between heights $h$ and $h+dh$. The upward force from the pressure at the bottom has to balance the downward pressure force at the top plus the weight of the gas in the slice. Per unit cross-sectional area, that gives

$$dP=P_{h+dh}-P_h=-mg n dh.$$

Here $n dh$ is the number of molecules in the slice per unit cross-sectional area. Substitute the ideal gas law and eliminate $P$ to get

$$kT dn=-mg n dh,\qquad \frac{dn}{dh}=-\frac{mg}{kT}n.$$

There's the telltale sign again: the rate at which $n$ changes is proportional to $n$ itself. So the number density falls exponentially with height:

$$n=ce^{-mgh/kT}.$$
