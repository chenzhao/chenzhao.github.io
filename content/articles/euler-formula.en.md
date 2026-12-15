+++
title = "Euler's Formula"
date = "2026-03-10T15:25:28+08:00"
draft = false
categories = ['math']
ai_translation = true
translation_source_language = 'zh'
translation_source_hash = 'a959d743855bddb54821cb7acfa1bbc5855211cbf2064f325c500f03d8115c68'
translation_reviewed_on = '2026-12-16'
translation_review_method = 'Codex translation checked against the Chinese text paragraph by paragraph'
+++

Let’s start by looking at what the functions do.

The exponential function is its own derivative. Its growth rate equals its value. In the language of motion, velocity equals position. $y'=y \space \iff \space y=e^x$

Let’s take that idea a little further.

What if the growth rate of the growth rate equals the function itself? We still get an exponential: the growth rate is constrained by the function itself, so it cannot grow any faster.

What if the growth rate is the opposite of the function itself? An exponential with a negative exponent.

What if the growth rate of the growth rate is the opposite of the function itself? Surprisingly, we get trigonometric functions!
$y''=-y \space \iff \space y=A\cos x+B\sin x$

When the acceleration is the negative of the position, the object oscillates back and forth in simple harmonic motion. Sines and cosines describe how far it is from equilibrium at each instant.
From another angle, both trigonometric functions and simple harmonic motion are projections of uniform circular motion. We can move between all three descriptions.

- From simple harmonic motion to a circle:

    At time t, the oscillating object has position y and velocity v. The relation between their changes is $\dot y=v,\space \dot v=-y$.

    Thus, at $t+\Delta t$, its velocity is $v-y\Delta t$ and its position is $y+v\Delta t$.

    So the point $(y,v)$ moves in the direction $(v,-y)$. In the $(y,v)$ plane, that direction is always perpendicular to the line from the origin to the point. The point traces a circle.

- From a circle to trigonometric functions (we can describe a circle as a path at a constant distance from the origin, or as motion perpendicular to the direction from the origin; the result is the same):

    At time t, consider counterclockwise motion around a circle of radius R centered at the origin. The object is in the first quadrant at $(x,y)$, at an angle $\theta$ radians to the x-axis (i.e. $x=R\cos\theta, y=R\sin\theta$), moving at speed v.

    After $\Delta t$, it has traveled an arc length $v\Delta t$, corresponding to an angular change $\Delta\theta=\frac{v\Delta t}{R}$. Approximating this as a straight line, its new position is $(x-\frac{yv\Delta t}{R}, y+\frac{xv\Delta t}{R})$. The point of writing $x^2+y^2+{\Delta t}^2$ here is that the change in the distance from the center is only of second order in the time step.

    Looking just at the changes in x and y, $\Delta y=\frac{xv{\Delta t}}{R}$,
    $\Delta x=-\frac{yv{\Delta t}}{R}$, so $\frac{\Delta y}{\Delta \theta}=x,\space \frac{\Delta x}{\Delta \theta}=-y$.

    Solving the differential equation gives $x(\theta)=\cos(\theta), y(\theta)=\sin(\theta)$.

$\pi$, half the circumference of the unit circle, is the time it takes to turn gradually until facing the opposite direction: a quantity describing rotation. Going from velocity v to -v and back to v in simple harmonic motion can also be understood as one rotation. Intuitively, the two are connected.

A negative number points in the opposite direction to a positive one. Intuitively, the minus sign means turning around on the number line. In the language of groups, negation gives the additive inverse. To make addition reversible, we need an operation that reverses direction, represented by multiplying by -1. If we also require multiplication to be reversible, we must extend the integers to the rationals. Thus we need at least the rational numbers to form a field. Once we have multiplication, we have squaring and square roots. To make taking square roots a closed operation, we have to extend the field. Square roots of positive numbers still lie on the number line, but square roots of negative numbers cannot be represented there.

On the number line alone, reversing direction is an atomic operation: it cannot be made by combining two identical operations. But once we leave the number line, two dimensions are enough to describe an operation that, repeated, eventually reverses direction: gradual turning. Define $i^2=-1$. Multiplying by i means rotating counterclockwise by 90 degrees. Rotation was already described by pi; here pi and i become connected.

Operations on complex numbers: multiplying by a real number means repeating an operation (or its inverse); multiplying a real number by a real number means repeatedly moving forward (or backward). Multiplying by i means rotating 90 degrees, and multiplying by bi means first multiplying by b and then by i. Adding a real number means moving forward; adding bi means rotating the operation “move forward by b” through 90 degrees (that is, moving upward by b). Multiplication by a complex number follows the same idea (<https://betterexplained.com/articles/understanding-why-complex-multiplication-works/>).

Successive powers of a complex number trace out a chain of similar triangles, each sharing a side with the next. When the modulus is 1, the triangles are congruent.
Start taking powers of $1+xi$ until we have gone halfway around the circle. The way the modulus grows brings compound interest to mind. We end up with the familiar expression $(1+x/n)^n$, and there’s e.

Look at it the other way around: $\cos x+i\sin x$ is 1 rotated through x radians. How do we rotate through x radians? Rotate a little each time by multiplying by $(1+ix/n)$, for n rotations totaling exactly x. As n increases, the increase in the triangle's side length shrinks even faster, so the limit is e. With the side length unchanged, the operation is multiplication by $e^{ix}$.

Another approach: i represents a rotation of $\pi/2$, so $i^2$ represents rotating through pi to reach -1, and $\sqrt{i}$ represents rotating through $\pi/4$. In other words, $i^{x}$ represents a rotation of $\frac{\pi}{2}x$. Let $R(x)=i^{x}$. Clearly, $R(x)*R(y)=R(x+y)$. Differentiating with respect to y at y=0 gives $R'(x)=R(x)*R'(0)$. On the other hand, $R'(0)$ is the rotation of 1, namely the perpendicular i, so solving the differential equation gives $R(x)=e^{ix}$.

So there are all these ways to explain Euler's formula. e, i, and pi are connected by their very definitions.

Special form:

$$e^{i\pi}+1=0$$

General form:

$$e^{i\theta}=\cos\theta+i\sin\theta$$

Actually, we need not go to all this trouble. Taylor expansions give a constructive proof:

$$
\begin{aligned}
e^x &= \sum_{n=0}^{\infty}\frac{x^n}{n!}, \\\\
\cos x &= 1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots, \\\\
\sin x &= x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots.
\end{aligned}
$$

---

*Machine-translated from Chinese by Codex and checked against the original, paragraph by paragraph.*
