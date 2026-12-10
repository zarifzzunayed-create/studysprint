# AP Calculus BC Unit 4 Model Exam, Test 2: Contextual Applications of Differentiation

**Teacher key and scoring guidelines (do not distribute to students)**

| Section | Questions | Points | Time allotted |
|---|---|---|---|
| Section I: Multiple Choice | 8 | 8 | 12 minutes |
| Section II: Free Response | 5 | 26 | 30 minutes |
| **Total** | **13** | **34** | **42 minutes** |

Calculator: not permitted. Every question is written to be done without a calculator, like Section I Part A and Section II Part B of the AP exam.

## Answer key: Section I: Multiple Choice

| Question | Answer | Topic | Skill |
|---|---|---|---|
| 1 | B | 4.1 | 3.F |
| 2 | D | 4.2 | 3.E |
| 3 | A | 4.4 | 1.E |
| 4 | C | 4.5 | 1.E |
| 5 | B | 4.6 | 1.E |
| 6 | D | 4.6 | 1.F |
| 7 | C | 4.7 | 3.D |
| 8 | A | 4.7 | 3.D |

### Explanations

**1. Answer (B)** (topic 4.1, skill 3.F)

$T'(50)$ has units of years per thousand people: when the population is 50 thousand, it takes about 0.4 year for each additional thousand people. The population's rate of change at that moment is the reciprocal, $P'(T(50)) = \frac{1}{T'(50)} = \frac{1}{0.4} = 2.5$ thousand people per year.

- (A) 0.4 is measured in years per thousand people, not thousand people per year; the population's rate is its reciprocal.
- (C) The input of $T$ is a population (50 thousand people), not a year, and 0.4 is not the population's rate.
- (D) The rate 2.5 is correct, but the input 50 is a population of 50 thousand, not the year 2050.

**2. Answer (D)** (topic 4.2, skill 3.E)

$v_P(t) = 3t^2 - 6$ and $v_Q(t) = 4t$, so $v_P(1) = -3$ and $v_Q(1) = 4$: the speeds are 3 and 4, so $Q$ is faster. $a_P(t) = 6t$, so $a_P(1) = 6 > 0$. Because $v_P(1) < 0$ and $a_P(1) > 0$ have opposite signs, the speed of $P$ is decreasing.

- (A) Speed is the absolute value of velocity: $P$'s speed is 3 and $Q$'s is 4. Also, $v_P$ and $a_P$ have opposite signs, so $P$'s speed is decreasing.
- (B) $P$'s speed is decreasing, but its speed (3) is less than $Q$'s speed (4).
- (C) A positive acceleration increases speed only when the velocity is also positive; here $v_P(1) = -3$.

**3. Answer (A)** (topic 4.4, skill 1.E)

$A = \ell w$, so $\frac{dA}{dt} = \frac{d\ell}{dt}w + \ell\frac{dw}{dt} = 3(5) + 8(-4) = -17$. $P = 2\ell + 2w$, so $\frac{dP}{dt} = 2(3) + 2(-4) = -2$. Both are decreasing.

- (B) The sign of $\frac{dw}{dt}$ is negative, so the product-rule sum is $15 - 32 = -17$: the area is decreasing.
- (C) This multiplies the two rates, $3(-4) = -12$, instead of using the product rule.
- (D) $\frac{dP}{dt} = 2(3) + 2(-4) = -2$, so the perimeter is decreasing, not increasing.

**4. Answer (C)** (topic 4.5, skill 1.E)

With $x$ the distance from the wall, $\cos\theta = \frac{x}{13}$. Differentiating, $-\sin\theta\frac{d\theta}{dt} = \frac{1}{13}\frac{dx}{dt}$. When $x = 5$, the top is 12 feet up, so $\sin\theta = \frac{12}{13}$ and $-\frac{12}{13}\frac{d\theta}{dt} = \frac{2}{13}$, giving $\frac{d\theta}{dt} = -\frac{1}{6}$.

- (A) This is the rate at which the top of the ladder slides down, $\frac{dy}{dt} = -\frac{5}{6}$ foot per second, not the rate of change of the angle.
- (B) This uses $\sin\theta = \frac{5}{13}$, the ratio for the angle at the top of the ladder instead of the angle at the ground.
- (D) This leaves out the factor $\sin\theta$ that comes from differentiating $\cos\theta$.

**5. Answer (B)** (topic 4.6, skill 1.E)

Implicit differentiation gives $2xy + x^2\frac{dy}{dx} + 3y^2\frac{dy}{dx} = 0$, so $\frac{dy}{dx} = -\frac{2xy}{x^2 + 3y^2}$. At $(1, 2)$ the slope is $-\frac{4}{13}$, and $f(1.13) \approx 2 - \frac{4}{13}(0.13) = 2 - 0.04 = 1.96$.

- (A) This drops the $3y^2\frac{dy}{dx}$ term, giving a slope of $-4$.
- (C) This differentiates $x^2y$ as $2x\frac{dy}{dx}$ only, which makes the slope 0; the product rule is needed.
- (D) This uses a slope of $+\frac{4}{13}$; the slope is negative.

**6. Answer (D)** (topic 4.6, skill 1.F)

$D(3.6) \approx D(4) + D'(4)(3.6 - 4) = 6 + (-0.3)(-0.4) = 6.12$ meters. A concave-up graph lies above its tangent lines on both sides of the point of tangency, so 6.12 is an underestimate, even though $t = 3.6$ is before $t = 4$.

- (A) This uses $+0.4$ for $3.6 - 4$ and also reverses the effect of concavity.
- (B) This uses $+0.4$ for $3.6 - 4$; moving back in time while the depth is falling gives a larger depth.
- (C) The value is right, but a concave-up graph lies above its tangent line on both sides, so the tangent-line value is too small.

**7. Answer (C)** (topic 4.7, skill 3.D)

The form is $\frac{0}{0}$. L'Hospital's Rule gives $\lim_{x \to 0} \frac{2\sin(2x)}{\sin x + x\cos x}$, again $\frac{0}{0}$. Applying it again gives $\lim_{x \to 0} \frac{4\cos(2x)}{2\cos x - x\sin x} = \frac{4}{2} = 2$.

- (A) This differentiates $x\sin x$ as $\cos x$, leaving out the product rule, so the first quotient wrongly tends to 0.
- (B) This leaves out a chain-rule factor of 2 in one of the two applications.
- (D) After one application the form is still $\frac{0}{0}$, which calls for another application, not the conclusion that the limit does not exist.

**8. Answer (A)** (topic 4.7, skill 3.D)

The form is $\frac{0}{0}$ for every $a$. After one application of L'Hospital's Rule the quotient is $\frac{ae^{ax} - 2}{2x}$. Its denominator tends to 0, so for a finite limit the numerator must also tend to 0: $a - 2 = 0$, so $a = 2$. A second application then gives $\lim_{x \to 0} \frac{4e^{2x}}{2} = 2$.

- (B) This leaves out the denominator's factor of 2: the second derivative of $x^2$ is 2.
- (C) This differentiates $2e^{2x}$ as $2e^{2x}$, leaving out the chain-rule factor of 2.
- (D) When $a = 2$ the limit is finite; any other value of $a$ makes it infinite.

## Solutions and scoring guidelines: Section II: Free Response

### Question 1: Drone velocity (6 points)

A delivery drone moves vertically above a landing pad. Its velocity $v(t)$, in meters per second, is a differentiable function of time $t$, in seconds, for $0 \le t \le 15$. The velocity is positive when the drone moves up. Selected values of $v(t)$ are given in the table. The time intervals between measurements are not equal.

| $t$ (seconds) | 0 | 2 | 5 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|
| $v(t)$ (meters per second) | 3 | 7 | 4 | -2 | -6 | -5 |

**(a) Use the data in the table to estimate the acceleration of the drone at time $t = 9$ seconds. Show the computations that lead to your answer. Indicate units of measure.** *(2 points; topic 4.2, skill 1.E)*

*Solution.* $a(9) = v'(9) \approx \frac{v(12) - v(5)}{12 - 5} = \frac{-6 - 4}{7} = -\frac{10}{7}$ meters per second per second.

- **1 point:** A difference quotient using values from the table around $t = 9$
- **1 point:** Estimate, with units (m/sec$^2$)
- *Note:* One-sided estimates are also acceptable: $\frac{v(9) - v(5)}{4} = -\frac{3}{2}$ or $\frac{v(12) - v(9)}{3} = -\frac{4}{3}$ m/sec$^2$.
- *Note:* A quotient that divides by a wrong time difference (for example, by 2 for unequal intervals) does not earn the first point.

**(b) Find the average acceleration of the drone over the interval $2 \le t \le 12$ seconds. Interpret your answer in the context of the problem.** *(2 points; topic 4.1, skill 3.F)*

*Solution.* Average acceleration $= \frac{v(12) - v(2)}{12 - 2} = \frac{-6 - 7}{10} = -1.3$ meters per second per second. From $t = 2$ to $t = 12$ seconds, the drone's velocity decreases at an average rate of 1.3 meters per second each second.

- **1 point:** Average acceleration $-1.3$ m/sec$^2$
- **1 point:** Interpretation: over $2 \le t \le 12$, the velocity decreases on average by 1.3 m/sec per second
- *Note:* "The drone slows down by 1.3 m/sec each second" does not earn the interpretation point: the velocity changes sign on this interval, so the speed does not decrease throughout.

**(c) Assume that the acceleration of the drone at $t = 9$ has the same sign as your estimate in part (a). At $t = 9$, is the drone moving up or down, and is its speed increasing or decreasing? Give a reason for each answer.** *(2 points; topic 4.2, skill 3.E)*

*Solution.* $v(9) = -2 < 0$, so the drone is moving down at $t = 9$. Also $a(9) < 0$. Because the velocity and the acceleration are both negative, the speed of the drone is increasing at $t = 9$.

- **1 point:** "Down" because $v(9) < 0$
- **1 point:** "Increasing" because $v(9)$ and $a(9)$ have the same sign (both negative)
- *Note:* "Decreasing because the acceleration is negative" earns no credit for the second point.

### Question 2: Filling a leaking conical tank (6 points)

A tank is shaped like an inverted right circular cone (vertex at the bottom) with height 9 feet and radius 3 feet at the top. Water is pumped into the tank at a constant rate of $8\pi$ cubic feet per minute. At the same time, water leaks out through a small hole at the vertex at a rate of $\pi h$ cubic feet per minute, where $h$ is the depth of the water in feet. At time $t$ minutes, the surface of the water is a circle with radius $r$ feet. (The volume of a cone with radius $r$ and height $h$ is $V = \frac{1}{3}\pi r^2 h$.)

**(a) Find the rate at which the depth of the water is changing at the instant when the depth is 6 feet. Indicate units of measure.** *(3 points; topic 4.4, skill 1.E)*

*Solution.* By similar triangles, $\frac{r}{h} = \frac{3}{9}$, so $r = \frac{h}{3}$ and $V = \frac{1}{3}\pi\left(\frac{h}{3}\right)^2 h = \frac{\pi}{27}h^3$. Then $\frac{dV}{dt} = \frac{\pi}{9}h^2\frac{dh}{dt}$. When $h = 6$, the net rate is $\frac{dV}{dt} = 8\pi - 6\pi = 2\pi$, so $2\pi = \frac{\pi}{9}(36)\frac{dh}{dt} = 4\pi\frac{dh}{dt}$ and $\frac{dh}{dt} = \frac{1}{2}$ foot per minute.

- **1 point:** $r = \frac{h}{3}$ and the net rate $\frac{dV}{dt} = 8\pi - \pi h$ ($= 2\pi$ when $h = 6$)
- **1 point:** $\frac{dV}{dt} = \frac{\pi}{9}h^2\frac{dh}{dt}$, or an equivalent equation relating the rates
- **1 point:** Answer $\frac{1}{2}$ foot per minute, with units
- *Note:* A response that uses $\frac{dV}{dt} = 8\pi$ (ignoring the leak) can earn the second point but not the first or third.
- *Note:* Differentiating $V = \frac{1}{3}\pi r^2 h$ with the product rule, using both $\frac{dr}{dt}$ and $\frac{dh}{dt}$ and then $r = \frac{h}{3}$, is equally acceptable.

**(b) Find the rate at which the radius of the water's surface is changing at the instant when the depth is 6 feet.** *(1 point; topic 4.4, skill 1.E)*

*Solution.* $r = \frac{h}{3}$, so $\frac{dr}{dt} = \frac{1}{3}\frac{dh}{dt} = \frac{1}{3} \cdot \frac{1}{2} = \frac{1}{6}$ foot per minute.

- **1 point:** $\frac{1}{6}$ foot per minute
- *Note:* Read with the answer from part (a).

**(c) Find the rate at which the area of the water's surface is changing at the instant when the depth is 6 feet.** *(1 point; topic 4.4, skill 1.E)*

*Solution.* The surface area is $A = \pi r^2$, so $\frac{dA}{dt} = 2\pi r\frac{dr}{dt}$. When $h = 6$, $r = 2$, so $\frac{dA}{dt} = 2\pi(2)\left(\frac{1}{6}\right) = \frac{2\pi}{3}$ square feet per minute.

- **1 point:** $\frac{2\pi}{3}$ square feet per minute
- *Note:* Read with the answer from part (b).

**(d) At what depth is the depth of the water not changing? If the tank starts empty and the pump keeps running, will the tank overflow? Explain your reasoning in the context of the problem.** *(1 point; topic 4.5, skill 3.F)*

*Solution.* The depth is not changing when the inflow equals the leak: $8\pi = \pi h$, so $h = 8$ feet ($\frac{dV}{dt} = 0$, so $\frac{dh}{dt} = 0$). For $0 < h < 8$ the inflow is greater than the leak, so the depth rises toward 8 feet, where it stops changing. Because 8 feet is less than the tank's height of 9 feet, the tank does not overflow.

- **1 point:** $h = 8$ feet, with the conclusion that the tank does not overflow because the depth stops rising at 8 feet, below the 9-foot rim

### Question 3: Snow on a roof (5 points)

During a storm, snow falls on a flat roof and later begins to melt. The depth of the snow on the roof, in inches, is modeled by a differentiable function $S$ of time $t$, in hours after midnight, for $0 \le t \le 12$. Selected values of $S(t)$ are given in the table.

| $t$ (hours) | 0 | 3 | 5 | 8 | 12 |
|---|---|---|---|---|---|
| $S(t)$ (inches) | 4 | 10 | 13 | 15 | 11 |

**(a) Find the average rate of change of $S$ over the interval $3 \le t \le 12$. Indicate units of measure, and interpret your answer in the context of the problem.** *(2 points; topic 4.3, skill 3.F)*

*Solution.* $\frac{S(12) - S(3)}{12 - 3} = \frac{11 - 10}{9} = \frac{1}{9}$ inch per hour. Between 3:00 a.m. and noon, the depth of the snow increased at an average rate of $\frac{1}{9}$ inch per hour (a net increase of 1 inch over the 9 hours, even though the depth rose and then fell).

- **1 point:** $\frac{1}{9}$ inch per hour, with units
- **1 point:** Interpretation as an average rate over $3 \le t \le 12$
- *Note:* The interpretation must describe an average (or net) change over the interval, not the rate at a single time.

**(b) It is known that $S'(8) = -0.5$ and that the graph of $S$ is concave down for $0 < t < 12$. Use the line tangent to the graph of $S$ at $t = 8$ to approximate $S(9)$. Is your approximation an overestimate or an underestimate of $S(9)$? Give a reason for your answer.** *(2 points; topic 4.6, skill 1.F)*

*Solution.* The tangent line is $y = 15 - 0.5(t - 8)$, so $S(9) \approx 15 - 0.5(1) = 14.5$ inches. Because the graph of $S$ is concave down, the tangent line lies above the graph near $t = 8$, so 14.5 is an overestimate of $S(9)$.

- **1 point:** Approximation $S(9) \approx 14.5$ inches
- **1 point:** "Overestimate" with the reason that the graph of $S$ is concave down (the tangent line lies above the graph)

**(c) The tangent line from part (b) predicts that the depth of the snow will fall to 13 inches at a certain time after $t = 8$. Find that time. Does the actual depth $S(t)$ reach 13 inches before or after that time? Explain your reasoning.** *(1 point; topic 4.6, skill 3.E)*

*Solution.* Solving $15 - 0.5(t - 8) = 13$ gives $t = 12$, that is, at noon. Because the graph of $S$ is concave down, the tangent line lies above the graph for $8 < t \le 12$, so the actual depth is less than the tangent-line value at each of those times. The actual depth therefore falls to 13 inches before $t = 12$. (This agrees with the table: $S(12) = 11 < 13$.)

- **1 point:** $t = 12$, and "before" with a reason based on concavity (the tangent line overestimates the depth) or on $S(12) = 11 < 13$

### Question 4: Two robots on a rail (6 points)

Two robots move along a straight rail. Their positions, in meters relative to a charging station, are given by $x_P(t) = 2t^3 - 15t^2 + 36t - 20$ for robot $P$ and $x_Q(t) = 3t^2 - 18t + 30$ for robot $Q$, where $t$ is measured in seconds and $0 \le t \le 4$. Positive positions are to the right of the charging station.

**(a) For what values of $t$, $0 < t < 4$, are the two robots moving in opposite directions? Justify your answer.** *(2 points; topic 4.2, skill 3.E)*

*Solution.* $v_P(t) = 6t^2 - 30t + 36 = 6(t - 2)(t - 3)$ and $v_Q(t) = 6t - 18 = 6(t - 3)$. Robot $P$ moves right on $0 < t < 2$, left on $2 < t < 3$, and right on $3 < t < 4$. Robot $Q$ moves left on $0 < t < 3$ and right on $3 < t < 4$. The robots move in opposite directions when $v_P(t)$ and $v_Q(t)$ have opposite signs, which is on $0 < t < 2$.

- **1 point:** $v_P(t) = 6t^2 - 30t + 36$ and $v_Q(t) = 6t - 18$
- **1 point:** Interval $0 < t < 2$, justified by the signs of $v_P$ and $v_Q$

**(b) For what values of $t$, $0 < t < 4$, is the speed of robot $P$ increasing? Give a reason for your answer.** *(2 points; topic 4.2, skill 3.E)*

*Solution.* $a_P(t) = 12t - 30$, which is negative for $t < 2.5$ and positive for $t > 2.5$. The speed increases when $v_P(t)$ and $a_P(t)$ have the same sign: both are negative on $2 < t < 2.5$, and both are positive on $3 < t < 4$. On $0 < t < 2$ and $2.5 < t < 3$ they have opposite signs, so the speed decreases there.

- **1 point:** $a_P(t) = 12t - 30$, with its sign on each side of $t = 2.5$
- **1 point:** Both intervals, $2 < t < 2.5$ and $3 < t < 4$, with the reason that $v_P(t)$ and $a_P(t)$ have the same sign
- *Note:* A response that gives only one of the two intervals with a correct reason earns the first point only.

**(c) Find the total distance traveled by robot $P$ over the time interval $0 \le t \le 4$ seconds.** *(2 points; topic 4.2, skill 1.E)*

*Solution.* Robot $P$ changes direction at $t = 2$ and $t = 3$. $x_P(0) = -20$, $x_P(2) = 8$, $x_P(3) = 7$, and $x_P(4) = 12$. Total distance $= (8 - (-20)) + (8 - 7) + (12 - 7) = 28 + 1 + 5 = 34$ meters.

- **1 point:** Considers the changes of direction at $t = 2$ and $t = 3$ (evaluates $x_P$ at $0, 2, 3, 4$)
- **1 point:** Total distance 34 meters
- *Note:* The displacement $x_P(4) - x_P(0) = 32$ earns no points.

### Question 5: Limit of a composition from a table (3 points)

The functions $f$ and $g$ are differentiable for all real numbers. Selected values of $f$, $f'$, $g$, and $g'$ are given in the table.

| $x$ | $f(x)$ | $f'(x)$ | $g(x)$ | $g'(x)$ |
|---|---|---|---|---|
| 1 | 2 | 6 | 3 | -2 |
| 2 | 1 | -1 | 4 | 0 |
| 3 | 4 | 5 | 1 | 7 |

**Find $\displaystyle\lim_{x \to 1} \frac{f(g(x)) - 4}{\ln x}$. Show the work that leads to your answer.** *(3 points; topic 4.7, skill 3.C)*

*Solution.* Because $f$ and $g$ are differentiable, they are continuous, so $\lim_{x \to 1}\left(f(g(x)) - 4\right) = f(g(1)) - 4 = f(3) - 4 = 4 - 4 = 0$ and $\lim_{x \to 1} \ln x = 0$. By L'Hospital's Rule, the limit equals $\lim_{x \to 1} \frac{f'(g(x))g'(x)}{1/x} = \frac{f'(3)g'(1)}{1} = 5(-2) = -10$.

- **1 point:** Shows that both the numerator and the denominator have limit 0
- **1 point:** Applies L'Hospital's Rule with the chain rule: $\frac{f'(g(x))g'(x)}{1/x}$
- **1 point:** Answer $-10$
- *Note:* A response that does not show the $\frac{0}{0}$ form earns at most the last two points.
- *Note:* Using $f'(g(x))$ without $g'(x)$, or $f'(1)$ in place of $f'(g(1))$, earns the first point only.

## Coverage of Unit 4 topics

| Topic | Points |
|---|---|
| 4.1 Interpreting the Meaning of the Derivative in Context | 3 |
| 4.2 Straight-Line Motion: Connecting Position, Velocity, and Acceleration | 11 |
| 4.3 Rates of Change in Applied Contexts Other Than Motion | 2 |
| 4.4 Introduction to Related Rates | 6 |
| 4.5 Solving Related Rates Problems | 2 |
| 4.6 Approximating Values of a Function Using Local Linearity and Linearization | 5 |
| 4.7 Using L'Hospital's Rule for Determining Limits of Indeterminate Forms | 5 |
| **Total** | **34** |

## About this exam

- Framework: AP Calculus AB and BC Course and Exam Description (current PDF on AP Central, cover 'Effective Fall 2020'; College Board lists no course content changes for 2026-27), Unit 4, topics 4.1-4.7. [Course and Exam Description (PDF)](https://apcentral.collegeboard.org/media/pdf/ap-calculus-ab-and-bc-course-and-exam-description.pdf)
- Same topics and format as Test 1, moderately harder: an inverse-function interpretation, speed with negative velocities, a related rate of an angle and a net (inflow minus leak) rate, implicit differentiation inside a tangent-line approximation, approximation on the far side of the point of tangency, a limit that fixes an unknown constant, and a chain-rule limit from a table.
- Three related-rates problems: multiple-choice 3 and 4 and free-response 2.
- L'Hospital's Rule is assessed only for the indeterminate forms 0/0 and infinity/infinity (LIM-4.A, with its exclusion statement).
- Over- and underestimates are decided from the stated concavity of the graph near the point of tangency (CHA-3.F.2).
- Implicit differentiation (multiple-choice 5) and derivatives of inverse functions (multiple-choice 1) come from Unit 3, which precedes this unit.
- No question needs integration, the Mean Value Theorem, or other content from later units.
- Scoring: Multiple choice: 1 point each, no penalty for wrong answers. Free response: points as listed in each part's scoring guideline.
- Suggested timing: The total of 42 minutes is fixed for this test; the split between sections is a suggestion. This is a faster pace than the AP exam's (about 1.5 minutes per multiple-choice question and about 1.15 minutes per free-response point, against about 2.1 and 1.7 on the AP exam).
- Rights: Original questions written for StudySprint. No College Board questions, stimuli, or scoring guidelines were copied or adapted; the scoring-guideline format imitates the general style of AP free-response scoring.
- Review status: Answers recomputed by tools/checks/recompute/model_exam_calc_bc_u4_test2.py. Not yet reviewed by a calculus teacher.
