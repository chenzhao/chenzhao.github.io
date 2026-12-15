+++
title = 'Exponentials and Logarithms'
date = '2025-12-05T00:00:00+08:00'
draft = false
categories = ['math']
ai_translation = true
translation_source_language = 'zh'
translation_source_hash = '2c6fa576c14891aa5543a9179aa2a86216f2fde6f279f037ffe3da092d63c71f'
translation_reviewed_on = '2026-12-16'
translation_review_method = 'Codex translation checked against the Chinese text paragraph by paragraph'
+++

Think of quantities that multiply when you combine them. The probabilities of independent events do this, as do the numbers of possible states at successive stages (think thermodynamic entropy) and the gains of amplifiers in a chain (think decibels). Suppose you want to measure some aspect of those quantities on a scale where the measurements add up. You need a logarithm. It turns multiplication of the original quantities into addition on the new scale.

In mathematical terms, the only function satisfying $\phi(xy)=\phi(x)+\phi(y)$ is $\phi(x)=c\ln x$. The proof is simple: hold x fixed and differentiate with respect to y to get $x\phi'(xy)=\phi'(y)$. Set y=1, giving $x\phi'(x)=\phi'(1)$, or $\phi'(x) = \frac{c}{x}$. Conversely, by similar reasoning, the only function satisfying $\psi(s+t)=\psi(s)\psi(t)$ is $\psi(t)=e^{ct}$.

More abstractly, the exponential is the unique continuous homomorphism from the additive group to the multiplicative group. This property shows up as “the derivative is itself” or “the limit of continuous growth.” Written out:
$$f(x+y)=f(x)f(y)$$

$$\frac{f(x+y)-f(x)}{y}=f(x)\frac{f(y)-1}{y}$$
As y approaches 0,
$$f'(x)=f(x)f'(0)$$
When x=y=t/n,
$$f(\frac{t}{n}+ \frac{t}{n}+ ...) = f(\frac{t}{n})f(\frac{t}{n})*...$$
For large n, $f(\frac{t}{n})= f(0)+f'(0)\frac{t}{n}=1+f'(0)\frac{t}{n}$, so
$$f(t)=(1+f'(0)\frac{t}{n})^n$$
Thus, going from multiplication to addition, being one's own derivative, and being a limit of growth are really the same thing. In all three cases, the exponential is the unique solution.

#### Probability and information content
The clearest example is probability and information content. The information content of an event of probability p has to be logarithmic in p if we require the following: the information contents of two (independent) events should obviously add. Equivalently, different procedures for learning about the same event should ultimately yield the same information content; the information content should not depend on how we observe it. For events $A\subseteq B\subseteq C$, given C, the information gained by going directly from C to A should equal the sum of that gained by first going from C to B and then from B to A. That is,
$I(A\mid C)=I(B\mid C)+I(A\mid B)$. We also have $P(A\mid C)=P(B\mid C)\,P(A\mid B)$, so the relation between I and P is a function $I=\phi(P)$ satisfying $\phi(xy)=\phi(x)+\phi(y)$. There is the pattern again: it has to be a logarithm. Usually $-\log p$ fits our intuition better.

The link between logarithms and probability is a mathematical necessity. That is why logarithms keep appearing wherever probabilities appear, especially in machine learning based on statistics. A larger logit means a class is more likely. This takes addition of scores to multiplication of probabilities, so the probabilities have to be exponentials of the logits: softmax is the unique solution. Also, a logit is usually a linear combination of features, another result of addition. We are therefore effectively assuming that each dimension independently makes an additive contribution to the probability.

A few unrelated remarks while I am here. Once we accept that information content is $-\log p$, Shannon entropy is the expected information content of a distribution. That much information requires that many bits to encode: the ideal average code length.

Cross entropy, $H(p,q)=-\sum_x p(x) \log q(x)$, is the expected information content calculated using the wrong distribution, or the length produced by using the wrong coding scheme. KL divergence tells us how much that expectation differs because we used the wrong distribution: how much longer the code becomes.

Mutual information, $I(p,q) = H(p)-H(p|q)$, is how much the information content of p decreases after observing q (if they are independent, it does not decrease). Given q, how much code length can we save when encoding p?

#### Elo
Elo and other ratings that predict the chances of winning make a particularly nice example. There are two main ways to model the outcome of a match, or more generally a comparison between two contestants. In the Thurstone model, each player’s performance follows a normal distribution, and the probability of winning follows from the normal distribution of the difference in their performances. In the Bradley–Terry model, each player’s chance of winning is proportional to their strength. The ratio of the two probabilities, the odds, is also the ratio of the two strengths. The nonlinear relationship makes comparisons awkward, so we take the logarithm of each player’s strength.

Elo aims to measure skill over a series of matches. In the Bradley–Terry version, when A plays B, A’s expected score is $E_{A}={\frac {1}{1+10^{(R_{B}-R_{A})/400}}}$. Calling it the “expected score” lets us account for draws. Ratings are updated according to the actual result, $R'=R+K(S-E)$, usually with K set to 16 or 32.
Ideally, the gap between two ratings should tell us who’s more likely to win and by how much. In Elo that gap is proportional to the logarithm of the ratio of the expected scores. That ratio plays the role of the *odds* in logistic regression or betting odds in sports. $\frac{E_A}{E_B}=10^{(R_A-R_B)/400}, R_A-R_B =C \log (E_A/E_B)$. The constants 400 and 10 make ratings easier to remember and make the meaning of a rating difference easier to calculate (not really...). A gap of 400 points gives odds of 10 to 1, a gap of 800 points gives 100 to 1, and so on.

Apply the earlier reasoning about why logarithms inevitably appear. Let A's probability of winning be P(A>B). Ignoring draws, P(A>B)+P(A\<B)=1.
Now assume that results against different opponents are independent. For three players A, B, C whose ratings increase in that order,
$d(A,C)=d(A,B)+d(B, C)$, $\frac{P(A>C)}{P(C>A)} = \frac{P(A>B)}{P(B>A)} \frac{P(B>C)}{P(C>B)}$. Then d can only be logarithmic in P, or P exponential in d: $\frac{P(A>B)}{P(B>A)}\propto e^{R(A)-R(B)}$.

#### Thermodynamics and statistical mechanics
Maxwell also used this “it has to be exponential” pattern in early statistical mechanics. He first assumed that gas molecules' velocities are independent of direction and depend only on kinetic energy, or speed. In any xyz coordinate system, molecules with velocities (0,3,4) and (5,0,0) are therefore of the same kind. In other words, some F expresses the joint velocity distribution using speed alone: $f(v_x,v_y,v_z)=F(v_x^2+v_y^2+v_z^2)$. He also assumed that the distributions of the components in different directions are independent: $f(v_x,v_y,v_z)=\phi(v_x)\phi(v_y)\phi(v_z)$. There is the pattern again: multiplication on one side, addition on the other. A little algebra gives us a velocity density that depends exponentially on the square of the speed. The same reasoning applies to the square of each velocity component. Boltzmann extended this kinetic energy to a particle's total energy and introduced the number of microstates to define thermodynamic entropy.

Feynman gives another concise derivation in his lectures on statistical mechanics. Given the ideal gas law $PV=NkT$ or $P=nkT$, where n is the number of molecules per unit volume, we want to know how gravity makes the pressure of gas higher up differ from the pressure lower down. Imagine a very tall, enclosed, isothermal column of air. Across a section at height $h+dh$—a very short cylinder—the upward pressure force at the bottom must equal the downward pressure force at the top plus the weight of every molecule inside. Thus $dP=P_{h+dh}-P_h=-mgndh$, where $ndh$ is the number of molecules in a volume with unit cross-sectional area. Substitute the ideal gas law to eliminate P, obtaining $dnkT=-mgndh$ and $\frac{dn}{dh}=-\frac{mg}{kT}n$. There is the pattern: n's rate of change is proportional to n itself. So n is exponential in h: $n=c e^{-mgh/kT}$.

---

*Machine-translated from Chinese by Codex and checked against the original, paragraph by paragraph.*
