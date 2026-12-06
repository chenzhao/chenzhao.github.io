+++
title = 'When Training Labels Are Wrong'
date = '2026-01-11T00:35:08+08:00'
draft = false

categories = ["research", "machine learning"]
+++

I want to sort out where errors in machine-learning data come from and what we can do about them.

Given inputs $X$ and labels $Y$, it's easy enough to see why supervised learning works. Suppose $X$ and $Y$ come from a distribution $P$, and pick a family of distributions in which to estimate its parameters. A little probability and statistics is enough to follow the idea. But some papers claim that this can work even when $Y$ is wrong. That's less obvious.

Take the simplest case, a binary classifier $h$. Its error rate on the underlying distribution is called its *true risk*, or *generalization error*, $R(h)$. We can't observe it directly, but we can estimate it from a finite sample of inputs and labels. That estimate is the *empirical risk*, $\hat{R}(h)$, and the difference between the two is the *generalization gap*. For a fixed classifier evaluated on independent examples, one way to bound that gap is with Hoeffding's inequality. The one-sided form is

$$P(\hat{\mu}-\mu \geq \epsilon ) \leq e^{-2n\epsilon^2}$$

Taking both tails gives the following bound with probability at least $1-\delta$. It's good for the algebra and not much else:

$$ R(h) \leq \hat{R}(h) + \sqrt{\frac{\ln(2/\delta)}{2n}} , \delta= 2e^{-2n\epsilon^2}$$

Still, it tells us that more data gives a better estimate (hardly a revelation), and it puts a rate on that improvement: $O(\frac{1}{\sqrt{n}})$.

(A quick aside: the proof of Hoeffding's inequality uses the same trick with exponentials and products of probabilities that I mentioned in the [essay on exponentials](../exponentials-and-logarithms/).)

Even the best possible classifier usually makes mistakes, because in the real world the feature distributions of different classes can overlap. That is, both $P(y=1\mid x)$ and $P(y=0\mid x)$ can be positive. Suppose you know that, for a given $x$, the probabilities are 0.9 and 0.1. The best you can do is always pick the more likely class. The classifier that applies this rule at every $x$ is the *Bayes classifier*, $h^{\ast}$. So $0 \leq R(h^{\ast})\leq R(h) \approx \hat{R}(h)$.

The aim of training is to close the gap to the Bayes classifier. The difference $R(h)-R(h^{\ast})$ is called the *excess risk*. (Learning theory also distinguishes the best $h$ within your hypothesis class and calls the shortfall of that class its *approximation error*. The formulas are lovely; in practice they don't tell me much.) In practice, the model often makes fewer mistakes on the training split than it does in the world, where $R(h)$ is estimated on a test split. That difference is also called the generalization gap. The rough PAC takeaway is that if your training set is large enough for the hypothesis class you're searching, overfitting needn't be a problem.

Now suppose each label in $Y$ flips independently with probability $p$, the same for both classes. (See [this paper](https://proceedings.neurips.cc/paper/2013/file/3871bd64012152bfb53fdf04b401193f-Paper.pdf) for a more general model.) Write $R(h)$ for the error rate against the original labels and $R^{\prime}(h)$ for the error rate against the flipped ones. There are two ways for $h$ to get a noisy label wrong: the prediction was wrong and the label didn't flip, which contributes $(1-p)R(h)$; or the prediction was right and the label flipped, which contributes $p(1-R(h))$. So

$$R^{\prime}(h)=(1-p)R(h)+p(1-R(h))= p + (1-2p)R(h) $$

This holds for every classifier, including $h^{\ast}$. Subtract the two equations and you get

$$ R^{\prime}(h)-R^{\prime}(h^{\ast})=(1-2p)(R(h)-R(h^{\ast})) $$

So, for $p<1/2$, a given excess-risk bound on the noisy labels becomes $1/(1-2p)$ times as large when expressed in terms of the original labels. That sounds alarming, but the gap itself is often small. Say the Bayes accuracy is 95% and your classifier gets 90%. With a 20% flip rate, scaling that five-point gap gives about 8.3 points instead: a loss of roughly 3.3 percentage points in this calculation. If we go back to the PAC rate $O(1/\sqrt{n})$, label noise makes each sample effectively worth $(1-2p)^2$ of a clean one. To make up those 3.3 points by collecting more data, the bound says we'd need $n/(1-2p)^2=2.78 n$ samples. Again, that's a conservative theoretical guarantee, not a number I'd plan around. But it does raise a useful question: if the budget is fixed, should we spend it on lowering $p$ or increasing $n$?

People have been working on that question for a long time, and [new results](https://arxiv.org/abs/2402.02249) are still coming out. In active learning, you have to decide what to label next; in crowdsourcing, you have to decide how to collect the labels. Different lines of work model the problem differently, and there's no single framework that covers them all.

I think of data programming, including Snorkel, and crowdsourcing as two ways of approaching the same problem: how do you infer a true label from several noisy sources? We don't know the true label $Y$. All we can see are the unreliable labels from sources $S_1,\ldots,S_m$. We model $P(S_1,\ldots,S_m\mid Y)$ to estimate how reliable the sources are and infer the posterior distribution of $Y$.

A basic crowdsourcing model, Dawid–Skene (DS), gives each worker a confusion matrix, assumes that workers' answers are independent given the true class, and uses expectation–maximization (EM) to estimate the matrices. Snorkel does something similar, but instead of people it uses *labeling functions* (LFs). Each function can assign a class or abstain. The main difference in the setup is that you have only so many LFs to work with, but once you've written one, you can call it at no additional labeling cost. Snorkel also allows for dependence between LFs. In that sense, DS looks like a special case that leaves out those dependencies. (Some later crowdsourcing methods do model dependencies between workers, but that isn't the norm.) FABLE, a later development in the Snorkel line, takes a cue from crowdsourcing: how well an LF does depends on the instance it's labeling. Yet DS often does better on later weak-supervision benchmarks. In practice, the most useful way to improve label quality is to write more LFs.

*Confident Learning* (CL) comes at the problem from another direction. It uses what a model learns to find suspect examples. Removing mislabeled examples can improve training, which is in line with the $1-2p$ result above. The basic idea is simple: use cross-validation to get an out-of-sample prediction for each label, and flag an example if the model disagrees with the given label and is confident about it.

The details are fairly intuitive, too. (I've made up my own notation here, so it may differ from the paper.) Suppose labels flip at rates that depend on the true class, with noise matrix $T_{ij}= P(\tilde{y}=j\mid y=i)$. Assume the diagonal entries dominate the others in their rows and columns, written here as $T_{ii}>T_{i\neg i}, T_{\neg ii}$. That seems reasonable. The key assumption is about what an ideal classifier would predict: for an example whose true class is $i$, assign class $j$ probability $\hat{p}(j\mid y=i) = T_{ij}$.

Any true class can in principle produce an observed label $j$. Take an example that really belongs to class $i$ but is labeled $j$. The ideal classifier assigns it probability $\hat{p}(j\mid y=i, \tilde{y}=j)$ for class $j$. Under the ideal-classifier assumption, the observed label doesn't affect this probability: it's still $T_{ij}$. That's a very strong assumption. It gives CL a best-case setting for the argument; the method can still work well in practice when the classifier falls short of that ideal.

Now average over the possible true classes of examples labeled $j$. The ideal classifier's marginal probability of predicting $j$ is

$$
\begin{aligned}
 t_j &= \sum_i \hat{p}(j|y=i, \tilde{y}=j) P(y=i|\tilde{y}=j) \\\\
     &= \sum_i T_{ij}P(y=i|\tilde{y}=j)
\end{aligned}
$$

The weights describe where the observed label $j$ came from. They add to one, so $t_j$ is a weighted average of the entries $T_{ij}$ with $j$ held fixed.

One more step gives a property that isn't especially useful. By Bayes' rule, the weights are

$$P(y=i|\tilde{y}=j) = \frac{P(\tilde{y}=j|y=i) P(y=i)}{P(\tilde{y}=j)}= \frac{T_{ij} P(y=i)}{P(\tilde{y}=j)}$$

The observed label distribution comes from applying the noise matrix to the true label distribution:

$$P(\tilde{y}=j) = \sum_{i}T_{ij}P(y=i)$$

Substituting gives

$$t_j=\frac{\sum_{i}T_{ij}^2P(y=i)}{\sum_{i}T_{ij}P(y=i)}$$

So $t_j$ depends only on $T$ and the true label distribution. Given the ideal-classifier assumption, that's not much of a surprise.

We can estimate the threshold from the data. Let $X_j$ be the set of examples labeled $j$. Their mean predicted probability for class $j$, $\frac{\sum_{x\in X_j} p(j|x)}{|X_j|} \approx E[\hat{p}(j)|\tilde{y}=j]$, is an unbiased estimate of $t_j$ under the idealized model.

For each candidate class $j$, count only examples whose predicted probability clears the threshold: $C_{ij} = \lvert\lbrace\tilde{y}=i,\hat{p}(j)>t_j\rbrace\rvert$. Because $t_j$ is a weighted average and $T_{jj}$ is the largest entry in its column, the threshold cannot exceed $T_{jj}$. If an example clears more than one class's threshold, pick the class with the highest predicted probability, using the assumption that the diagonal also dominates within each row. This leaves the examples we're more confident about. Normalize $C$, aligning its indices with $T$, and we have an estimate of the noise matrix.

*This article was translated from the original Chinese by AI.*
