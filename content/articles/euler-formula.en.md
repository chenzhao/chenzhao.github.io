+++
title = "Euler's Formula"
date = "2026-03-10T15:25:28+08:00"
draft = false
categories = ['math']
+++

The exponential function has a curious property: its slope at any point is equal to its value there. Think of that as a rule of motion: the velocity is equal to the position. If we start at $y(0)=1$, then $y^{\prime}=y$ gives $y=e^x$.

Now change the rule a little. What if it's the *rate of change of the growth rate* that equals the function itself? The equation $y^{\prime\prime}=y$ still gives us exponentials, this time a combination of $e^x$ and $e^{-x}$. If the growth rate itself points the other way, $y^{\prime}=-y$, we get exponential decay. But let the second derivative point the other way and something different happens:

$$y^{\prime\prime}=-y \quad\Longleftrightarrow\quad y=A\cos x+B\sin x.$$

The acceleration always points back toward the equilibrium. Instead of running away or simply dying out, the motion keeps swinging back and forth. That's simple harmonic motion, and its displacement over time is sinusoidal. We can also get that same motion by projecting uniform circular motion onto a line. The differential equation, the sine wave, and the circle are three ways of looking at the same thing.

## From an oscillation to a circle, and back

**From an oscillation to a circle.** At time $t$, let $y$ be the displacement and $v$ the velocity. Then $\dot y=v$ and $\dot v=-y$. Over a short time $\Delta t$, the displacement is approximately $y+v\Delta t$ and the velocity is approximately $v-y\Delta t$. So if we plot the state as the point $(y,v)$, its direction of motion is $(v,-y)$. That direction is always perpendicular to the radius from the origin. The state moves around a circle, even though the object itself just goes back and forth.

**From a circle to sine and cosine.** Imagine a point moving counterclockwise at speed $v$ on a circle of radius $R$ centered at the origin. At angle $\theta$, its coordinates are $(x,y)=(R\cos\theta,R\sin\theta)$. In a short time $\Delta t$ it travels an arc of length $v\Delta t$, turning through $\Delta\theta=v\Delta t/R$. If we approximate that arc by a step along the tangent, the new point is

$$
\left(x-\frac{yv\Delta t}{R},y+\frac{xv\Delta t}{R}\right).
$$

This tangent step changes the squared distance from the origin only by a term of order $(\Delta t)^2$. And as the step tends to zero, the coordinate changes give $dy/d\theta=x$ and $dx/d\theta=-y$. On the unit circle, starting at $(1,0)$, these equations give $x(\theta)=\cos\theta$ and $y(\theta)=\sin\theta$.

On the unit circle, $\pi$ is the length of a semicircle and the angle you turn through to face the opposite way. In an oscillation, you can think of the velocity going from $v$ to $-v$ and back to $v$ over one cycle as part of the same picture: one complete turn in the space of positions and velocities.

## Why bring in $i$?

A minus sign can mean a change of direction. On the number line, multiplying by $-1$ sends you to the opposite point. In algebraic terms, it gives you the additive inverse. Requiring division by nonzero numbers takes us from the integers to the rationals, where we have a field. But even on the full real line there is no square root of a negative number.

On a line, you can't break a reversal into two identical turns while staying on the line. Give yourself a second dimension and you can: turn $90^\circ$ twice. Define $i^2=-1$, and multiplication by $i$ becomes a counterclockwise quarter turn. That's the first place where $i$ and $\pi$ meet: one marks a quarter turn algebraically, and the other gives us the language for measuring turns.

It's worth separating addition from multiplication here. Adding a real number moves you horizontally; adding $bi$ moves you vertically. Multiplying by a real number scales your position, reversing its direction if the number is negative. Multiplying by $bi$ scales by $b$ and then makes a quarter turn. More generally, multiplying by a complex number combines a scaling and a rotation. [This geometric explanation of complex multiplication](https://betterexplained.com/articles/understanding-why-complex-multiplication-works/) has a useful picture of it.

## Many tiny turns

Raise a complex number to successive powers and you can draw a chain of similar triangles, each turned and scaled from the last. If the multiplier has modulus $1$, the triangles are all the same size. A multiplier like $1+ix$ makes you think of compound interest: in the real-valued version, dividing the growth into smaller steps gives $(1+x/n)^n$, which tends to $e^x$.

Now work backward. The point $\cos x+i\sin x$ is what you get by turning $1$ through $x$ radians. How can we make that turn using multiplication? Try multiplying by $1+ix/n$, $n$ times. Each step turns through $\arctan(x/n)$, so the total turn tends to $x$. Each step also increases the modulus slightly, but the accumulated increase vanishes in the limit:

$$
\left|1+\frac{ix}{n}\right|^n
=\left(1+\frac{x^2}{n^2}\right)^{n/2}\longrightarrow 1.
$$

What we're left with is pure rotation. The complex version of the exponential limit gives precisely that:

$$\left(1+\frac{ix}{n}\right)^n\longrightarrow e^{ix}.$$

There's another way to get there. If $i$ represents a quarter turn, then $i^2=-1$ represents a half turn, and the square root of $i$ obtained by halving the angle makes a turn of $\pi/4$. Following that choice of angle continuously, $i^x$ represents a turn of $\pi x/2$. It's easier to measure the input directly in radians: let $R(x)$ mean rotation through $x$ radians applied to $1$. Then $R(x)R(y)=R(x+y)$. Differentiate with respect to $y$ at $y=0$, and we get $R^{\prime}(x)=R(x)R^{\prime}(0)$. At $x=0$ we start at $1$ and move upward at unit speed, so $R^{\prime}(0)=i$. The solution with $R(0)=1$ is $R(x)=e^{ix}$.

I hadn't expected so many ways of arriving at the same formula. The connection among $e$, $i$, and $\pi$ is already there in what they describe.

The special case:

$$e^{i\pi}+1=0$$

And the general formula:

$$e^{i\theta}=\cos\theta+i\sin\theta.$$

Of course, there's a shorter proof. Expand $e^x$, $\cos x$, and $\sin x$ in Taylor series:

$$
\begin{aligned}
e^x &= \sum_{n=0}^{\infty}\frac{x^n}{n!}, \\\\
\cos x &= 1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots, \\\\
\sin x &= x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots.
\end{aligned}
$$

Substitute $ix$ for $x$ in the first series: the even powers give $\cos x$, and the odd powers give $i\sin x$.

*This article was translated from the original Chinese by AI.*
