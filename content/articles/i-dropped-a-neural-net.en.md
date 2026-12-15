+++
title = "Recovering Layer Order in Jane Street’s Drop-a-Net"
date = "2026-05-17T00:00:00+08:00"
draft = false
layout = 'project'
ai_translation = true
translation_source_language = 'zh'
translation_source_hash = 'f6d3e9c6f90de74f1b1c5a8f7a36b11494f2cca9ad71252f2310f8d566d20ac4'
translation_reviewed_on = '2026-12-16'
translation_review_method = 'Codex translation checked against the Chinese text paragraph by paragraph'

[[links]]
name = "Source code on GitHub"
url = "https://github.com/chenzhao/janestreet-drop-a-net"

[[links]]
name = "Jane Street challenge"
url = "https://huggingface.co/spaces/jane-street/droppedaneuralnet"
+++

## Background

This is a [Jane Street puzzle](https://huggingface.co/spaces/jane-street/droppedaneuralnet). When I first saw it, I thought, hang on, they give you the data *and* the parameters, and all you have to do is recover a permutation? Surely that’s easy. Has Jane Street dumbed things down? Just the thing to try out on AI.

## Solving the puzzle

I handed the problem straight to Codex, whichever version was around just after Chinese New Year in 2026. It went off in completely the wrong direction. So at least this was a genuinely new problem, and hardly trivial.

I gave Codex a few fairly brute-force, data-driven ideas to try. One was to train a bunch of networks with the same architecture on the supplied data, then learn how the parameters correlated with layer order. They all got somewhere and then promptly stalled. I had no idea how far we were from the right answer. With 48 layers to permute, we were getting a taste of what “NP-hard” feels like. There was something to this puzzle after all.

I went back and read the problem carefully. The clue was in the residual connections. The biases in the second layers of the blocks have a direct path to the output, and the residual connections also link them to one another. That gives part of the gradient a stable path through the network. Ordering those layers by how similar their biases were gave me a beautiful plot. Halfway there.

At this point I got careless. The problem looked easy again, so I handed it back to Codex to learn from the data which first layer went with which second layer. The results were still awful. Time to switch the human brain back on. I thought back to those excruciating approximation algorithms from my PhD days. At the very least, we needed a heuristic to tell us which way to go. Then it hit me. The loss was a ready-made heuristic. And then I got careless again. I told Codex to use the loss to guide the search, and out came a gloriously stupid, indefatigable beam search. Back to the human brain. We pick one layer at a time. We get no feedback along the way. Once we’ve picked them all, we get a score. Reinforcement learning. Obviously it’s reinforcement learning. Did we really need a human brain to think of that? AI couldn’t even spot this one? Disappointing.

Give Codex a concrete job, though, and it delivers. It quickly established that a soft permutation didn’t work but a policy gradient method did. Still, we couldn’t get the loss low enough. A couple of steps of brute-force search revealed that one of the second layers was out of place. Put it back where it belonged and there was the right answer.

## What I thought of it

It really is a good puzzle.

For one thing, it was new. Inspecting gradients and using policy gradients are both simple ideas. I doubt this is the only way to solve it, either. But I couldn’t think of another problem with anything like the same overall structure. The AI of the day was stumped. The puzzle’s been out for so long now that something like Fable 5 may well have learned how to do it.

For another, they pitched the difficulty just right. A search space of 48! is just the right size. There’s a bit of interference in the gradients of the second layers too, perhaps because they trained in stages, or froze the final layer during training, or something along those lines. Some of the finer points you can only appreciate by trying it yourself.

My verdict? Humans > AI.

AI is quite good enough as an assistant. Here’s the [code Codex tidied up](https://github.com/chenzhao/janestreet-drop-a-net).

---

*Machine-translated from Chinese by Codex and checked against the original, paragraph by paragraph.*
