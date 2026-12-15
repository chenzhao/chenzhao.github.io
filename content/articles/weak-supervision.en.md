+++
title = 'Errors in Machine Learning Data'
date = '2026-01-11T00:35:08+08:00'
draft = false

categories = ["research", "machine learning"]
ai_translation = true
translation_source_language = 'zh'
translation_source_hash = 'fbd4a6d1f0dce81391bb7d621c235b8a21e5120fc75029e28e799a0076d7f11c'
translation_reviewed_on = '2026-12-16'
translation_review_method = 'Codex translation checked against the Chinese text paragraph by paragraph'
+++

I’ve been trying to work out where errors in machine learning data come from and what we can do about them.

Given $X Y$, it’s easy to see why supervised learning works. Assume $X Y \sim P $ and estimate the parameters of P. Anyone who knows a little probability and statistics can follow that. What’s less obvious is how, as some papers claim, you can still learn when the labels Y are unreliable.

Take the simplest case, a binary classifier h. Its error rate in the real world, R(h), is called its true risk or generalization error. We cannot observe it directly, but can estimate it using the empirical risk $\hat{R}(h)$ calculated from a finite set of X and Y. The difference is called the generalization gap. PAC theory uses Hoeffding's inequality here (in simplified form),
$$P(\hat{\mu}-\mu \geq \epsilon ) \leq e^{-2n\epsilon^2}$$
to give a bound so loose that it is not much use beyond deriving formulas:
$$ R(h) \leq \hat{R}(h) + \sqrt{\frac{\ln(2/\delta)}{2n}} , \delta= 2e^{-2n\epsilon^2}$$
Still, it at least proves that more data gives a more accurate estimate (obviously...). The effect is specifically $O(\frac{1}{\sqrt{n}})$.

(An aside: the proof of Hoeffding's inequality also uses that trick involving exponentials and multiplying probabilities. See the article on exponentials.)

We also generally assume that even the theoretically best classifier makes mistakes. In the real world, feature distributions for different classes often overlap: P(y=1|x)>0 and P(y=0|x)>0. Even if we know the posterior probabilities for every feature vector (say, P(y=1|x)=0.9 and P(y=0|x)=0.1), the best we can do is always choose the larger one, minimizing the proportion of wrong choices. This is the so-called Bayes classifier, denoted $h^{\ast}$. Clearly, $0 \leq R(h^{\ast})\leq R(h) \approx \hat{R}(h)$.
Training aims to close the gap to the best classifier, $R(h)-R(h^{\ast})$, called the excess risk. (Machine learning theory also introduces a best h within the chosen hypothesis class, with approximation error arising from the hypothesis class itself. The formulas are pretty, but not much practical use.) In practice, a trained model often performs better on the training split than R(h), estimated on the test split. That difference is also called the generalization gap. (A crude application of PAC theory: if the training split is large enough relative to the hypothesis space, overfitting ceases to be a problem.)

Now consider how data quality affects the model. Suppose Y is flipped with probability p. (Here I simplify to label-independent flips; for the more complicated case, see https://proceedings.neurips.cc/paper/2013/file/3871bd64012152bfb53fdf04b401193f-Paper.pdf.) Let the error rate on the original Y be R(h), and that on the flipped Y be $R'(h)$. $R'(h)$
has two components: predictions that were wrong on the original Y and whose labels were not flipped, (1-p)R(h), and predictions that were right on the original Y but whose labels were flipped, p(1-R(h)). Thus,
$$R'(h)=(1-p)R(h)+p(1-R(h))= p + (1-2p)R(h) $$
The h in this relationship is any classifier, so it obviously holds for the best h* as well. Subtract the two relationships to obtain
$$ R'(h)-R'(h^{\ast})=(1-2p)(R(h)-R(h^{\ast})) $$
That is, flipping labels with probability p increases excess risk by a factor of 1/(1-2p). This looks alarming, but the effect is actually modest because excess risk is usually small. For example, with Bayes accuracy of 95% and model accuracy of 90%, even p=20% takes the gap from 5% to 8.3%: at most a 3.3% loss in accuracy. If we apply the PAC bound above, $O(1/\sqrt{n})$, data efficiency actually falls to $(1-2p)^2$ of its original level. Eliminating that 3.3% loss would then require a frightening $n/(1-2p)^2=2.78 n$ data points. Again, the PAC bound is very loose: 2.78n is a conservative theoretical guarantee, with little practical significance. But this raises another question: with a limited budget, should we reduce p or increase n?

It’s an important question with a long history, and there’s been [recent progress](https://arxiv.org/abs/2402.02249) too. In active learning we have to decide what to do next. In crowdsourcing we have to decide how to allocate the labeling work. Everyone models the problem a little differently, and we still don’t have a common framework for solving it.

<!-- For crowdsourcing, the goals fall into several categories: inferring ground truth from existing annotations; spending an annotation budget to get the most accurate labels; and improving model performance through the overall annotation process. -->

<!-- The earliest crowdsourcing work is usually traced back to a 1979 paper, abbreviated DS: Dawid–Skene. DS assumes that each worker has a class-dependent confusion matrix and that workers are independent, then uses EM to infer all the matrices. -->

We group data programming/Snorkel and crowdsourcing together: both start with the sources of labels. In theory, Snorkel and crowdsourcing have the same core problem: inferring labels from multiple noisy sources. The true label $Y$ is unknown. We observe only unreliable labels from sources $S_1,\ldots,S_m$, and model $P(S_1,\ldots,S_m\mid Y)$ to estimate the sources' reliability and the posterior probabilities of the true labels.
The simple crowdsourcing model, DS, assumes a class-dependent confusion matrix for each worker and independence between workers, then uses EM to infer all the matrices.
Snorkel's model is similar, replacing human workers with labeling functions (LFs): an LF can output a class or abstain. The main difference in setup is that there are finitely many LFs, but they can be called at no cost. Snorkel also considers correlations between LFs. From that perspective, DS is a special case of Snorkel that ignores correlations. (Later crowdsourcing work does consider correlations between workers, but that is not mainstream.) The latest follow-up to Snorkel is FABLE, which assumes that LF performance depends on the instance—an assumption borrowed from crowdsourcing work... Yet DS often does better on subsequent weak-supervision benchmarks. So, in practice, the most useful way to improve annotation quality is to write more LFs.

Another approach is Confident Learning: use training results to infer which data are problematic, then remove them to improve training (consistent with the 1-2p conclusion above).
The CL procedure is simple: train models through cross-validation to predict each y. If a model's prediction disagrees with the label and the model is very confident, treat the label as wrong.
The details are intuitive too. (I am writing the notation offhand; it may differ from the paper.)
Assume labels are obtained through class-dependent flips, with flip-probability matrix $T_{ij}= P(\tilde{y}=j|y=i)$, where $T_{ii}>T_{i\neg i}, T_{\neg ii}$—a reasonable assumption. If the classifier is ideal (the central assumption), the probability that a true class-i instance is classified as j should likewise be $\hat{p}(j|y=i) = T_{ij}$.

Every class can flip to j. For an x whose true class is i but apparent class is j, the ideal classifier's probability of assigning it to j is $\hat{p}(j|y=i, \tilde{y}=j)$. Under the ideal-classifier assumption, this probability is independent of $\tilde{y}$ and always equals $T_{ij}$. (This assumption is too strong: if it held, CL would be 100% effective. That does not change the fact that CL works very well in practice.)

The ideal classifier's marginal probability of assigning a sample x with apparent class j to class j is therefore

 $$
\begin{aligned}
 t_j=& \sum_i \hat{p}(j|y=i, \tilde{y}=j) P(y=i|\tilde{y}=j)  \\\\
 =  &\sum_i T_{ij}P(y=i|\tilde{y}=j)
\end{aligned}
  $$

The second factor tells us what fraction of the examples labeled j actually come from each true class. Those fractions add up to 1. So $t_j$ is a weighted average over all possible true classes in $T$ for a fixed observed label $j$.

One more step gives a property of little use. The weights are
$$P(y=i|\tilde{y}=j) = \frac{P(\tilde{y}=j|y=i) P(y=i)}{P(\tilde{y}=j)}= \frac{T_{ij} P(y=i)}{P(\tilde{y}=j)}$$
Here the apparent label distribution $P(\tilde(y)=j)$ comes from flipping the true label distribution through T:
$$P(\tilde{y}=j) = \sum_{i}T_{ij}P(y=i)$$
Substitute back, and we find
$$t_j=\frac{\sum_{i}T_{ij}^2P(y=i)}{\sum_{i}T_{ij}P(y=i)}$$
which depends only on T and the true label distribution. (Reasonable, given the ideal-classifier assumption.)

Now let $X_j$ be the set of examples whose observed label is j. The average probability our trained model assigns to class j on those examples, $\frac{\sum_{x\in X_j} p(j|x)}{|X_j|} \approx E[\hat{p}(j)|\tilde{y}=j]$, is an unbiased estimate of $t_j$.

We use $t_j$ as a threshold for class j and count only the examples whose predicted probability exceeds it. $C_{ij} = |\{\tilde{y}=i , \hat{p}(j)>t_j\}|$. Because this is a weighted average and we assume that $T_{jj}$ is the largest entry in its row, $t_j$ is guaranteed to be smaller than $T_{jj}$. If the probabilities for several classes exceed $t_j$, choose the class with the highest probability, since we assume that $T_{jj}$ is also the largest entry in its column. That leaves us with a set of predictions we can be fairly confident in. Normalize the resulting counts in C and we have an estimate of T.

---

*Machine-translated from Chinese by Codex and checked against the original, paragraph by paragraph.*
