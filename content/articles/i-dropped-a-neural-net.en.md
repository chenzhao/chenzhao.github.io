+++
title = "Recovering Layer Order in Jane Street’s Drop-a-Net"
date = "2026-05-17T00:00:00+08:00"
draft = false
layout = 'project'
ai_translation = true
translation_source_language = "zh"
translation_source_hash = '2ff4f0bdffd683fdf88d56c52d04eda1bdd181bf58e0076905babc4c0c272d1c'
translation_reviewed_on = '2026-11-05'
translation_review_method = 'Codex self-translation and paragraph-by-paragraph back-translation'

[[links]]
name = "Source code on GitHub"
url = "https://github.com/chenzhao/janestreet-drop-a-net"

[[links]]
name = "Jane Street challenge"
url = "https://huggingface.co/spaces/jane-street/droppedaneuralnet"
+++

## Background

The problem comes from Jane Street: https://huggingface.co/spaces/jane-street/droppedaneuralnet . My first thought was: we have the data and the parameters, and just need to recover a permutation. Surely that is easy? Has Jane Street dumbed things down? A good chance to test what AI can do.

## Working Through the Problem
I gave the problem straight to Codex (a version from shortly after Chinese New Year in 2026). It headed in completely the wrong direction. So this was, at least, a genuinely new problem. Not trivial.

I gave Codex a few blunt, data-driven ideas to try: for example, train networks with the same architecture on the supplied data, then learn the relationship between layer order and parameters. They all did something, but quickly stalled. I had no idea how far they were from the right answer, either. A permutation of 48 layers lands just at NP-hard-level difficulty. There was something to this problem after all.

Reading the problem carefully again, I spotted the clue in the residual connections. The biases in later layers connect not only straight to the output, but also to one another through the residual connections, so part of the gradient propagates stably. Sorting by bias similarity along these lines gave a beautiful plot. Halfway there.

Then I got careless. I thought it was easy again and handed it back to Codex to learn the relationship between earlier and later layers from data. The results were still poor. Time to switch on the human brain. I remembered those painful approximation algorithms from my PhD: we needed at least a heuristic direction. Then it hit me: the loss was a ready-made heuristic. And then I got careless again, asking Codex to search by loss. It produced a mess of stupid but tireless beam search. With no choice, I switched the human brain back on. Here was the problem: choose one layer at a time, get no feedback along the way, and see the result only once all the choices have been made. RL. Obviously RL. Does a human really have to think of that? AI cannot even spot this? Disappointing.

Codex could execute, though. It quickly established that soft permutation did not work, but policy gradient did. The loss still would not go low enough. A brute-force search over two steps revealed that one later layer was misplaced. Put it right, and there was the correct answer.

## Summary

It really is a good problem.

First, it is new. Looking at gradients and using policy gradient are both simple methods (and probably not the only solutions), but there is not even a similar overall structure to draw on. So AI, at the time, was helpless. The problem has now been public for so long that models such as Fable 5 may already have learned it.

Second, the difficulty is well judged. 48! is just the right size, and there is some interference in the later-layer gradients too (perhaps from staged training, or from freezing the last layer during training, or something along those lines). There are details you can appreciate only by doing it yourself.

Conclusion: humans > AI.

AI is good enough for the supporting work. Here is the code Codex organized: https://github.com/chenzhao/janestreet-drop-a-net .

---

*Machine-translated from Chinese by Codex, with paragraph-by-paragraph self-review and back-translation.*
