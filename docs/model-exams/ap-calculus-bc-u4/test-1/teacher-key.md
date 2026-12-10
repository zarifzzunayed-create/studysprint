# AP Calculus BC Unit 4 Model Exam, Test 1: Contextual Applications of Differentiation

**Teacher key and scoring guidelines (do not distribute to students)**

| Section | Questions | Points | Suggested time |
|---|---|---|---|
| Section I: Multiple Choice | 8 | 8 | 16 minutes |
| Section II: Free Response | 5 | 26 | 44 minutes |
| **Total** | **13** | **34** | **60 minutes** |

Calculator: not permitted. Every question is written to be done without a calculator, like Section I Part A and Section II Part B of the AP exam.

## Answer key: Section I: Multiple Choice

| Question | Answer | Topic | Skill |
|---|---|---|---|
| 1 | A | 4.1 | 3.F |
| 2 | C | 4.2 | 1.E |
| 3 | B | 4.5 | 3.F |
| 4 | A | 4.6 | 1.F |
| 5 | B | 4.6 | 1.E |
| 6 | C | 4.7 | 3.D |
| 7 | D | 4.7 | 3.D |
| 8 | D | 4.7 | 3.D |

### Explanations

**1. Answer (A)** (topic 4.1, skill 3.F)

$W'(5)$ is the instantaneous rate of change of the amount of water at $t = 5$ (5:00 p.m.). Its units are gallons per hour, and the negative sign means the amount is decreasing.

- (B) This describes the total change $W(5) - W(0)$, not the rate at one instant.
- (C) This describes the second derivative $W''(5)$, whose units would be gallons per hour per hour.
- (D) The derivative gives an instantaneous rate; it only approximates the change over the next hour, and only if the rate stays near $-12$.

**2. Answer (C)** (topic 4.2, skill 1.E)

$A(5) = 12.5$ m and $B(5) = 30 - 2.5 = 27.5$ m, so runner B is ahead. $A'(t) = t$ and $B'(t) = 6 - 0.2t$, so $A'(5) = 5$ m/sec and $B'(5) = 5$ m/sec: the velocities are equal even though the distances are not.

- (A) $A(5) = 12.5 < B(5) = 27.5$, so runner A is behind, and the velocities are equal.
- (B) Runner B is ahead, but $B'(5) = 5 = A'(5)$, so runner B is not faster at $t = 5$.
- (D) The positions are 12.5 m and 27.5 m, which are different; being farther ahead does not depend on who is faster at that instant.

**3. Answer (B)** (topic 4.5, skill 3.F)

When $V = 20$, $P = 600/20 = 30$. Differentiating $PV = 600$ with respect to $t$ gives $P\frac{dV}{dt} + V\frac{dP}{dt} = 0$, so $30(2) + 20\frac{dP}{dt} = 0$ and $\frac{dP}{dt} = -3$ kPa per minute.

- (A) The rate is $-3$, not $3$: when the volume grows, the pressure must fall to keep $PV$ constant.
- (C) This omits the factor $\frac{dV}{dt} = 2$; $-\frac{P}{V} = -1.5$ is not yet the rate.
- (D) A constant product does not make each factor constant; $P$ must change to offset the change in $V$.

**4. Answer (A)** (topic 4.6, skill 1.F)

$f(2) = \sqrt{9} = 3$ and $f'(x) = \frac{1}{2}(2x + 5)^{-1/2} \cdot 2 = \frac{1}{\sqrt{2x + 5}}$, so $f'(2) = \frac{1}{3}$. The tangent line gives $f(2.3) \approx 3 + \frac{1}{3}(0.3) = 3.1$. Because the graph is concave down, the tangent line lies above the graph near $x = 2$, so 3.1 is an overestimate.

- (B) The value is right, but a concave-down graph lies below its tangent lines, so the tangent-line value is too large, not too small.
- (C) This uses $f'(2) = \frac{2}{3}$, dropping the $\frac{1}{2}$ from the power rule.
- (D) This uses $f'(2) = \frac{2}{3}$ and also reverses the effect of concavity.

**5. Answer (B)** (topic 4.6, skill 1.E)

$s(8) = 2$ and $s'(V) = \frac{1}{3}V^{-2/3}$, so $s'(8) = \frac{1}{3} \cdot \frac{1}{4} = \frac{1}{12}$. Then $s(8.3) \approx 2 + \frac{1}{12}(0.3) = 2.025$ feet.

- (A) This uses $s'(8) = \frac{1}{24}$, as if $8^{-2/3}$ were $\frac{1}{8}$.
- (C) This uses $s'(8) = \frac{1}{6}$, as if $8^{-2/3}$ were $8^{-1/3} = \frac{1}{2}$.
- (D) This uses a slope of $\frac{1}{3}$, leaving out the factor $V^{-2/3}$.

**6. Answer (C)** (topic 4.7, skill 3.D)

The limit has the form $\frac{0}{0}$. L'Hospital's Rule gives $\lim_{x \to 0} \frac{3e^{3x} - 3}{2x}$, which is again $\frac{0}{0}$. Applying the rule again gives $\lim_{x \to 0} \frac{9e^{3x}}{2} = \frac{9}{2}$.

- (A) After one application the form is still $\frac{0}{0}$; it is not a limit of 0.
- (B) This differentiates $3e^{3x}$ as $3e^{3x}$, leaving out the chain-rule factor of 3.
- (D) This differentiates only the numerator the second time; the denominator $2x$ must also be differentiated, giving $\frac{9e^{3x}}{2}$.

**7. Answer (D)** (topic 4.7, skill 3.D)

The limit has the form $\frac{\infty}{\infty}$. L'Hospital's Rule gives $\lim_{x \to \infty} \frac{2x/(x^2 + 1)}{1/x} = \lim_{x \to \infty} \frac{2x^2}{x^2 + 1} = 2$.

- (A) Both logarithms grow without bound; the numerator grows about twice as fast, so the ratio does not shrink to 0.
- (B) This inverts the ratio: the numerator, not the denominator, is the faster-growing logarithm.
- (C) Both grow slowly, but $\ln(x^2 + 1)$ behaves like $2\ln x$ for large $x$, so the ratio approaches 2, not 1.

**8. Answer (D)** (topic 4.7, skill 3.D)

At $x = 2$ the numerator is $8 - 8 = 0$ and the denominator is $\ln 1 = 0$, so the form is $\frac{0}{0}$. L'Hospital's Rule gives $\lim_{x \to 2} \frac{3x^2}{1/(x - 1)} = \frac{12}{1} = 12$.

- (A) A numerator of 0 does not make the limit 0 when the denominator is also 0.
- (B) This inverts the ratio of the derivatives.
- (C) This differentiates $x^3 - 8$ as $3x^2 - 8$; the derivative of a constant is 0.

## Solutions and scoring guidelines: Section II: Free Response

### Question 1: Elevator velocity (6 points)

An elevator moves vertically in a building. Its velocity $v(t)$, in feet per second, is a differentiable function of time $t$, in seconds, for $0 \le t \le 20$. The velocity is positive when the elevator moves up. Selected values of $v(t)$ are given in the table.

| $t$ (seconds) | 0 | 4 | 8 | 12 | 16 | 20 |
|---|---|---|---|---|---|---|
| $v(t)$ (feet per second) | 0 | 5 | 11 | 9 | 4 | -3 |

**(a) Use the data in the table to estimate the acceleration of the elevator at time $t = 12$ seconds. Show the computations that lead to your answer. Indicate units of measure.** *(2 points; topic 4.2, skill 1.E)*

*Solution.* $a(12) = v'(12) \approx \frac{v(16) - v(8)}{16 - 8} = \frac{4 - 11}{8} = -\frac{7}{8}$ feet per second per second.

- **1 point:** A difference quotient using values from the table around $t = 12$
- **1 point:** Estimate, with units (ft/sec$^2$)
- *Note:* One-sided estimates are also acceptable: $\frac{v(12) - v(8)}{4} = -\frac{1}{2}$ or $\frac{v(16) - v(12)}{4} = -\frac{5}{4}$ ft/sec$^2$.
- *Note:* A correct estimate with missing or incorrect units earns the first point only.

**(b) Find the average acceleration of the elevator over the interval $0 \le t \le 8$ seconds. Interpret your answer in the context of the problem.** *(2 points; topic 4.1, skill 3.F)*

*Solution.* Average acceleration $= \frac{v(8) - v(0)}{8 - 0} = \frac{11 - 0}{8} = \frac{11}{8}$ feet per second per second. Over the first 8 seconds, the elevator's upward velocity increases at an average rate of $\frac{11}{8}$ feet per second each second.

- **1 point:** Average acceleration $\frac{11}{8}$ ft/sec$^2$
- **1 point:** Interpretation: on average over $0 \le t \le 8$, the velocity increases by $\frac{11}{8}$ ft/sec per second
- *Note:* The interpretation must mention the interval (or the first 8 seconds) and describe a change in velocity, not a change in position.

**(c) Assume that the acceleration of the elevator at $t = 12$ has the same sign as your estimate in part (a). Is the speed of the elevator increasing or decreasing at $t = 12$? Give a reason for your answer.** *(2 points; topic 4.2, skill 3.E)*

*Solution.* $v(12) = 9 > 0$ and $a(12) < 0$. Because the velocity and the acceleration have opposite signs, the speed of the elevator is decreasing at $t = 12$.

- **1 point:** Uses $v(12) > 0$ and $a(12) < 0$
- **1 point:** Answer "decreasing" with the reason that the velocity and acceleration have opposite signs
- *Note:* "Decreasing because the acceleration is negative" alone does not earn the second point: the sign of the velocity is also needed.

### Question 2: Draining conical tank (6 points)

A water tank is shaped like an inverted right circular cone (vertex at the bottom) with height 12 feet and radius 6 feet at the top. Water drains out of the tank at a constant rate of $4\pi$ cubic feet per minute. At time $t$ minutes, the water in the tank has depth $h$ feet, and the surface of the water is a circle with radius $r$ feet. (The volume of a cone with radius $r$ and height $h$ is $V = \frac{1}{3}\pi r^2 h$.)

**(a) Find the rate at which the depth of the water is changing at the instant when the depth is 4 feet. Indicate units of measure.** *(3 points; topic 4.4, skill 1.E)*

*Solution.* By similar triangles, $\frac{r}{h} = \frac{6}{12}$, so $r = \frac{h}{2}$ and $V = \frac{1}{3}\pi \left(\frac{h}{2}\right)^2 h = \frac{\pi}{12}h^3$. Then $\frac{dV}{dt} = \frac{\pi}{4}h^2\frac{dh}{dt}$. When $h = 4$: $-4\pi = \frac{\pi}{4}(16)\frac{dh}{dt} = 4\pi\frac{dh}{dt}$, so $\frac{dh}{dt} = -1$ foot per minute.

- **1 point:** $r = \frac{h}{2}$ (or $h = 2r$) from similar triangles
- **1 point:** $\frac{dV}{dt} = \frac{\pi}{4}h^2\frac{dh}{dt}$, or an equivalent equation relating the rates
- **1 point:** Answer $-1$ foot per minute, with units
- *Note:* A response that differentiates $V = \frac{1}{3}\pi r^2 h$ with the product rule, using both $\frac{dr}{dt}$ and $\frac{dh}{dt}$ and then $r = \frac{h}{2}$, is equally acceptable.
- *Note:* A response using $\frac{dV}{dt} = +4\pi$ can earn the first two points but not the third.

**(b) Find the rate at which the radius of the water's surface is changing at the instant when the depth is 4 feet.** *(1 point; topic 4.4, skill 1.E)*

*Solution.* $r = \frac{h}{2}$, so $\frac{dr}{dt} = \frac{1}{2}\frac{dh}{dt} = \frac{1}{2}(-1) = -\frac{1}{2}$ foot per minute.

- **1 point:** $-\frac{1}{2}$ foot per minute
- *Note:* Read with the answer from part (a): a correct use of an incorrect $\frac{dh}{dt}$ earns this point.

**(c) Find the rate at which the area of the water's surface is changing at the instant when the depth is 4 feet.** *(1 point; topic 4.4, skill 1.E)*

*Solution.* The surface area is $A = \pi r^2$, so $\frac{dA}{dt} = 2\pi r\frac{dr}{dt}$. When $h = 4$, $r = 2$, so $\frac{dA}{dt} = 2\pi(2)\left(-\frac{1}{2}\right) = -2\pi$ square feet per minute.

- **1 point:** $-2\pi$ square feet per minute
- *Note:* Read with the answer from part (b).

**(d) The water continues to drain at a constant rate of $4\pi$ cubic feet per minute. Is the depth of the water decreasing faster when the depth is 4 feet or when the depth is 2 feet? Explain your reasoning in the context of the problem.** *(1 point; topic 4.5, skill 3.F)*

*Solution.* When $h = 2$: $-4\pi = \frac{\pi}{4}(4)\frac{dh}{dt}$, so $\frac{dh}{dt} = -4$ feet per minute, compared with $-1$ foot per minute when $h = 4$. The depth decreases faster when the depth is 2 feet: near the vertex the water's surface is smaller, so removing the same volume each minute lowers the level more.

- **1 point:** Answer "2 feet" with a supporting computation or explanation (the smaller surface area near the vertex means the same volume per minute corresponds to a larger drop in depth)

### Question 3: Cooling soup (5 points)

A pot of soup is removed from a stove at time $t = 0$. The temperature of the soup, in degrees Fahrenheit ($^\circ$F), is modeled by a differentiable, decreasing function $T$ of time $t$, in minutes. Selected values of $T(t)$ are given in the table.

| $t$ (minutes) | 0 | 5 | 10 | 15 | 25 |
|---|---|---|---|---|---|
| $T(t)$ ($^\circ$F) | 200 | 170 | 148 | 132 | 112 |

**(a) Find the average rate of change of the temperature of the soup over the interval $0 \le t \le 25$ minutes. Indicate units of measure.** *(1 point; topic 4.3, skill 1.E)*

*Solution.* $\frac{T(25) - T(0)}{25 - 0} = \frac{112 - 200}{25} = -\frac{88}{25} = -3.52$ degrees Fahrenheit per minute.

- **1 point:** $-3.52$ $^\circ$F per minute, with units

**(b) Use the average rate of change of $T$ over the interval $5 \le t \le 15$ to estimate $T'(10)$. Interpret the meaning of your estimate in the context of the problem.** *(2 points; topic 4.3, skill 3.F)*

*Solution.* $T'(10) \approx \frac{T(15) - T(5)}{15 - 5} = \frac{132 - 170}{10} = -3.8$ degrees Fahrenheit per minute. At time $t = 10$ minutes, the temperature of the soup is decreasing at a rate of approximately 3.8 degrees Fahrenheit per minute.

- **1 point:** Estimate $-3.8$
- **1 point:** Interpretation with units: at $t = 10$ minutes the temperature is decreasing at about 3.8 $^\circ$F per minute
- *Note:* The interpretation must refer to the instant $t = 10$ (not the interval) and to the rate at which the temperature changes.

**(c) The graph of $T$ is concave up for $0 < t < 25$, and $T'(10) = -3.6$. Use the line tangent to the graph of $T$ at $t = 10$ to approximate the temperature of the soup at time $t = 12$ minutes. Is your approximation an overestimate or an underestimate of $T(12)$? Give a reason for your answer.** *(2 points; topic 4.6, skill 1.F)*

*Solution.* The tangent line is $y = 148 - 3.6(t - 10)$, so $T(12) \approx 148 - 3.6(2) = 140.8$ degrees Fahrenheit. Because the graph of $T$ is concave up, the tangent line lies below the graph near $t = 10$, so 140.8 is an underestimate of $T(12)$.

- **1 point:** Approximation $T(12) \approx 140.8$ $^\circ$F
- **1 point:** "Underestimate" with the reason that the graph of $T$ is concave up (the tangent line lies below the graph)

### Question 4: Cart on a track (6 points)

A remote-controlled cart moves along a straight track. Its position at time $t$ seconds, measured in meters from a sensor at the end of the track, is given by $x(t) = t^3 - 6t^2 + 9t + 2$ for $0 \le t \le 5$. The cart moves to the right when $x(t)$ is increasing.

**(a) For what values of $t$, $0 < t < 5$, is the cart moving to the left? Justify your answer.** *(2 points; topic 4.2, skill 3.E)*

*Solution.* $v(t) = x'(t) = 3t^2 - 12t + 9 = 3(t - 1)(t - 3)$. The cart moves to the left when $v(t) < 0$, which is on the interval $1 < t < 3$.

- **1 point:** $v(t) = 3t^2 - 12t + 9$
- **1 point:** Interval $1 < t < 3$ with the justification $v(t) < 0$

**(b) For what values of $t$, $0 < t < 5$, is the speed of the cart increasing? Give a reason for your answer.** *(2 points; topic 4.2, skill 3.E)*

*Solution.* $a(t) = v'(t) = 6t - 12$, which is negative for $t < 2$ and positive for $t > 2$. The speed increases when $v(t)$ and $a(t)$ have the same sign: both are negative on $1 < t < 2$, and both are positive on $3 < t < 5$. The speed is increasing on $1 < t < 2$ and on $3 < t < 5$.

- **1 point:** $a(t) = 6t - 12$, with its sign on each side of $t = 2$
- **1 point:** Both intervals, $1 < t < 2$ and $3 < t < 5$, with the reason that $v(t)$ and $a(t)$ have the same sign
- *Note:* A response that gives only one of the two intervals with a correct reason earns the first point only.

**(c) Find the total distance traveled by the cart over the time interval $0 \le t \le 4$ seconds.** *(2 points; topic 4.2, skill 1.E)*

*Solution.* The cart changes direction at $t = 1$ and $t = 3$. $x(0) = 2$, $x(1) = 6$, $x(3) = 2$, and $x(4) = 6$. Total distance $= |6 - 2| + |2 - 6| + |6 - 2| = 4 + 4 + 4 = 12$ meters. (The displacement, $x(4) - x(0) = 4$ meters, is smaller because the cart moves left for part of the time.)

- **1 point:** Considers the changes of direction at $t = 1$ and $t = 3$ (evaluates $x$ at $0, 1, 3, 4$)
- **1 point:** Total distance 12 meters
- *Note:* The answer $x(4) - x(0) = 4$ earns no points.

### Question 5: Limit from a table (3 points)

The functions $f$ and $g$ are differentiable for all real numbers. Selected values of $f$, $f'$, $g$, and $g'$ are given in the table.

| $x$ | $f(x)$ | $f'(x)$ | $g(x)$ | $g'(x)$ |
|---|---|---|---|---|
| 1 | 4 | -2 | 5 | 3 |
| 2 | 3 | 5 | 2 | -1 |
| 3 | 7 | 1 | -1 | 4 |

**Find $\displaystyle\lim_{x \to 2} \frac{f(x)g(x) - 6}{x^2 - 4}$. Show the work that leads to your answer.** *(3 points; topic 4.7, skill 3.C)*

*Solution.* Because $f$ and $g$ are differentiable, they are continuous, so $\lim_{x \to 2} \left(f(x)g(x) - 6\right) = f(2)g(2) - 6 = 3 \cdot 2 - 6 = 0$ and $\lim_{x \to 2} (x^2 - 4) = 0$. By L'Hospital's Rule, the limit equals $\lim_{x \to 2} \frac{f'(x)g(x) + f(x)g'(x)}{2x} = \frac{5 \cdot 2 + 3 \cdot (-1)}{4} = \frac{7}{4}$.

- **1 point:** Shows that both the numerator and the denominator have limit 0
- **1 point:** Applies L'Hospital's Rule with the product rule: $\frac{f'(x)g(x) + f(x)g'(x)}{2x}$
- **1 point:** Answer $\frac{7}{4}$
- *Note:* A response that does not show the $\frac{0}{0}$ form earns at most the last two points.
- *Note:* Using $f'(x)g'(x)$ in the numerator earns the first point only.

## Coverage of Unit 4 topics

| Topic | Points |
|---|---|
| 4.1 Interpreting the Meaning of the Derivative in Context | 3 |
| 4.2 Straight-Line Motion: Connecting Position, Velocity, and Acceleration | 11 |
| 4.3 Rates of Change in Applied Contexts Other Than Motion | 3 |
| 4.4 Introduction to Related Rates | 5 |
| 4.5 Solving Related Rates Problems | 2 |
| 4.6 Approximating Values of a Function Using Local Linearity and Linearization | 4 |
| 4.7 Using L'Hospital's Rule for Determining Limits of Indeterminate Forms | 6 |
| **Total** | **34** |

## About this exam

- Framework: AP Calculus AB and BC Course and Exam Description (current PDF on AP Central, cover 'Effective Fall 2020'; College Board lists no course content changes for 2026-27), Unit 4, topics 4.1-4.7. [Course and Exam Description (PDF)](https://apcentral.collegeboard.org/media/pdf/ap-calculus-ab-and-bc-course-and-exam-description.pdf)
- L'Hospital's Rule is assessed only for the indeterminate forms 0/0 and infinity/infinity (LIM-4.A, with its exclusion statement); no other forms are used.
- Over- and underestimates are decided from the stated concavity of the graph near the point of tangency (CHA-3.F.2), so no second-derivative test from Unit 5 is needed.
- No question needs integration, the Mean Value Theorem, or other content from later units.
- Scoring: Multiple choice: 1 point each, no penalty for wrong answers. Free response: points as listed in each part's scoring guideline.
- Suggested timing: Suggested only; scaled from AP pacing (about 2 minutes per multiple-choice question and about 1.7 minutes per free-response point).
- Rights: Original questions written for StudySprint. No College Board questions, stimuli, or scoring guidelines were copied or adapted; the scoring-guideline format imitates the general style of AP free-response scoring.
- Review status: Answers recomputed by tools/checks/recompute/model_exam_calc_bc_u4_test1.py. Not yet reviewed by a calculus teacher.
