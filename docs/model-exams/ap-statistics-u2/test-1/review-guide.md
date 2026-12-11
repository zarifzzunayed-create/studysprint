# Review guide: Probability (Topics 2.3 to 2.7)

*AP Statistics Unit 2 Model Exam, Test 1: Probability (Topics 2.3 to 2.7)*

This guide covers the probability topics on the test: simulation, basic probability rules, mutually exclusive events, conditional probability, and independence and unions. A graphing calculator and the AP formula sheet are allowed on the test. The examples here are different from the test questions.

## 2.3 Estimating probabilities using simulation

- A random process produces results determined by chance. An outcome is the result of one trial; an event is a collection of outcomes.
- The probability of an event is its long-run relative frequency: the proportion of times it happens over a very large number of trials.
- Law of large numbers: for independent trials, the relative frequency of an event gets closer and closer to a single value (the probability) as the number of trials increases. It says nothing about the short run, and outcomes are never "due".
- To simulate: (1) assign values to outcomes so each has the correct probability, (2) describe one trial and what you record, (3) run many trials, (4) estimate the probability as (number of trials in which the event happened) / (total number of trials).

**Example.** A spinner lands on red with probability 0.25. Describe how to use random digits to simulate one spin, and estimate the probability of at least 2 reds in 3 spins if 50 simulated trials of 3 spins gave at least 2 reds in 8 trials.

*Solution.* Use pairs of digits: 00 to 24 is red and 25 to 99 is not red, so red has probability $\frac{25}{100} = 0.25$. Read three pairs for one trial and record whether at least 2 are red. Estimate: $\frac{8}{50} = 0.16$. (The exact value is about 0.156; more trials would bring the estimate closer.)

**Common mistakes**

- Assigning digits that give the wrong probability (00 to 25 is 26 values, not 25).
- Reading a short-run result as a guarantee, or believing a result is "due" after a streak.
- Counting "more than" as "at least" (or the reverse) when reading simulation tables.

## 2.4 Introduction to probability

- The sample space is the set of all possible non-overlapping outcomes; its probability is 1. Every probability is between 0 and 1, inclusive.
- If all outcomes are equally likely, $P(E) = \frac{\text{number of outcomes in } E}{\text{total number of outcomes}}$.
- Complement rule: $P(E') = 1 - P(E)$. Use it for "not" and "at least one" questions.

**Example.** Two fair six-sided dice are rolled. Find the probability that the sum is at least 3.

*Solution.* There are 36 equally likely outcomes, and only (1, 1) has a sum below 3. $P(\text{sum} \ge 3) = 1 - P(\text{sum} = 2) = 1 - \frac{1}{36} = \frac{35}{36} \approx 0.972$.

**Common mistakes**

- Forgetting that a complement includes every other outcome, not just one other category.
- Giving a probability greater than 1 or less than 0 without noticing.

## 2.5 Mutually exclusive events

- The joint probability $P(A \cap B)$ is the probability that A and B both occur.
- A and B are mutually exclusive (disjoint) if they cannot occur at the same time, which means $P(A \cap B) = 0$. To justify it, show that the joint probability is 0 (for example, no individual is in both categories).
- Mutually exclusive is not the same as independent. Two mutually exclusive events with positive probabilities are never independent: knowing one happened makes the other impossible.

**Example.** A card is drawn from a standard 52-card deck. Are "the card is a heart" and "the card is a club" mutually exclusive? Are "the card is a heart" and "the card is a king" mutually exclusive?

*Solution.* No card is both a heart and a club, so $P(\text{heart} \cap \text{club}) = 0$: mutually exclusive. The king of hearts is both a heart and a king, so $P(\text{heart} \cap \text{king}) = \frac{1}{52} \ne 0$: not mutually exclusive.

**Common mistakes**

- Justifying mutual exclusivity with $P(A) + P(B) < 1$ or with $P(A \cap B) = P(A)P(B)$; only $P(A \cap B) = 0$ shows it.
- Calling events independent because they "have nothing in common".

## 2.6 Conditional probability

- $P(A \mid B)$ is the probability that A occurs given that B has occurred: $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$.
- In a two-way table, the condition picks the row or column you divide by: $P(A \mid B) = \frac{\text{count in both A and B}}{\text{count in B}}$.
- General multiplication rule: $P(A \cap B) = P(A) \cdot P(B \mid A)$. Use it for two-stage processes (tree diagrams) and for sampling without replacement.
- $P(A \mid B)$ and $P(B \mid A)$ are usually different. Read which event is given.

**Example.** In a group of 120 pets, 70 are dogs and 50 are cats; 28 of the dogs and 30 of the cats live mostly indoors. (a) Find P(indoor | cat). (b) Find P(cat | indoor). (c) Two of the 50 cats are chosen at random without replacement. Find the probability both live mostly indoors.

*Solution.* (a) $\frac{30}{50} = 0.60$. (b) There are $28 + 30 = 58$ indoor pets, so $\frac{30}{58} \approx 0.517$. (c) $\frac{30}{50} \cdot \frac{29}{49} = \frac{870}{2450} \approx 0.355$.

**Common mistakes**

- Dividing by the grand total instead of by the count of the given event.
- Reversing the condition: $P(\text{flagged} \mid \text{defective})$ is not $P(\text{defective} \mid \text{flagged})$.
- Using the same probability twice when sampling without replacement.

## 2.7 Independent events and unions of events

- A and B are independent if knowing whether A occurred does not change the probability of B: $P(B \mid A) = P(B)$, equivalently $P(A \mid B) = P(A)$ or $P(A \cap B) = P(A) \cdot P(B)$.
- To justify independence (or dependence), compute both sides of one of these equations with numbers and compare them.
- Addition rule: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. Subtract the joint probability so outcomes in both events are not counted twice. If A and B are mutually exclusive, $P(A \cup B) = P(A) + P(B)$.
- For independent events, $P(\text{at least one}) = 1 - P(\text{neither})$ is often fastest.

**Example.** A runner's two alarms work independently: the phone alarm goes off with probability 0.95 and the clock alarm with probability 0.70. Find the probability that at least one goes off, and check independence in a table where 30 of 75 band members and 50 of 125 non-band members play a sport.

*Solution.* $P(\text{phone} \cup \text{clock}) = 0.95 + 0.70 - (0.95)(0.70) = 0.985$, or $1 - (0.05)(0.30) = 0.985$. For the table: $P(\text{sport} \mid \text{band}) = \frac{30}{75} = 0.40$ and $P(\text{sport}) = \frac{80}{200} = 0.40$, so playing a sport and being in the band are independent.

**Common mistakes**

- Adding $P(A) + P(B)$ for events that can overlap.
- Multiplying $P(A) \cdot P(B)$ for events that are not independent.
- Concluding independence or dependence without comparing numbers.

## Showing your work

- On the AP exam, a probability calculation earns credit when it shows the structure of the rule, the values substituted from the problem, and the answer. For example: $P(A \mid B) = \frac{P(A \cap B)}{P(B)} = \frac{0.12}{0.40} = 0.30$.
- Name events clearly (for example, $S$ = has a season pass) and answer in context.
- Choosing a rule: "or" uses the addition rule; "and" uses the multiplication rule (with $P(B \mid A)$ unless the events are independent); "given" or "of those who" is a conditional probability; "not" or "at least one" often uses the complement.

## Checklist before the test

- [ ] I can assign random digits that match a given probability and estimate a probability from simulation results.
- [ ] I can explain the law of large numbers and why short-run results vary.
- [ ] I can find probabilities, complements, joint probabilities, and conditional probabilities from a two-way table.
- [ ] I can justify that two events are mutually exclusive using their joint probability.
- [ ] I can use the general multiplication rule for two-stage problems and sampling without replacement.
- [ ] I can determine and justify whether two events are independent.
- [ ] I can use the addition rule for the union of two events.
