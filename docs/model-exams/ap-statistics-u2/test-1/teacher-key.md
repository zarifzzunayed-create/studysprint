# AP Statistics Unit 2 Model Exam, Test 1: Probability (Topics 2.3 to 2.7)

**Teacher key and scoring guidelines (do not distribute to students)**

| Section | Questions | Points | Suggested time |
|---|---|---|---|
| Section I: Multiple Choice | 10 | 10 | 22 minutes |
| Section II: Free Response | 1 | 5 | 13 minutes |
| **Total** | **11** | **15** | **35 minutes** |

Calculator: permitted. A graphing calculator with statistical capabilities is expected, as on both sections of the AP exam.

## Answer key: Section I: Multiple Choice

| Question | Answer | Topic | Skill |
|---|---|---|---|
| 1 | A | 2.3 | 4.D |
| 2 | B | 2.3 | 3.C |
| 3 | B | 2.3 | 3.C |
| 4 | D | 2.4 | 3.C |
| 5 | A | 2.5 | 4.B |
| 6 | C | 2.6 | 3.C |
| 7 | A | 2.6 | 3.C |
| 8 | D | 2.7 | 3.C |
| 9 | B | 2.5 | 4.B |
| 10 | C | 2.6 | 3.C |

### Explanations

**1. Answer (A)** (topic 2.3, skill 4.D)

A basketball player makes 80% of her free throws in the long run, and the results of her free throws are independent of one another. Which of the following statements is true?

A probability is a long-run relative frequency. By the law of large numbers, for independent trials the proportion of free throws made approaches 0.80 as the number of free throws grows.

- (B) Probability describes the long run, not a guarantee for a short set: she could make 6, 7, 9, or 10 of 10.
- (C) Because the free throws are independent, earlier misses do not change the probability of the next make (she is not "due").
- (D) The law of large numbers applies to many trials; after only 5 free throws the proportion can easily be far from 0.80 (for example, 3 of 5).

**2. Answer (B)** (topic 2.3, skill 3.C)

At a grocery store, 35% of customers use a loyalty card. A manager wants to use a table of random digits to simulate whether each of the next 20 customers uses a loyalty card. Which of the following is a correct way to assign digits to simulate one customer?

Pairs 00 to 99 give 100 equally likely values. Assigning the 35 values 00 to 34 to "uses a card" gives a probability of $\frac{35}{100} = 0.35$.

- (A) Four of the ten digits gives a probability of 0.40, not 0.35.
- (C) The values 00 to 35 are 36 values, which gives a probability of 0.36.
- (D) After skipping 70 to 99, 35 of the 70 remaining values mean "uses a card", which gives a probability of 0.50.

**3. Answer (B)** (topic 2.3, skill 3.C)

A cereal company puts one of 4 different toys, chosen at random with equal probability, in each box. A student simulated buying boxes until all 4 toys were collected and recorded the number of boxes needed. The table shows the results of 100 trials. Based on the simulation, what is the estimated probability that more than 8 boxes are needed to collect all 4 toys?

| Boxes needed | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 or more | Total |
|---|---|---|---|---|---|---|---|---|---|
| Number of trials | 9 | 15 | 14 | 13 | 12 | 9 | 7 | 21 | 100 |

More than 8 boxes means 9, 10, or 11 or more boxes: $\frac{9 + 7 + 21}{100} = \frac{37}{100} = 0.37$.

- (A) This is the estimated probability of needing exactly 8 boxes.
- (C) This includes the 12 trials that needed exactly 8 boxes; "more than 8" does not include 8.
- (D) This is the estimated probability of needing 8 or fewer boxes, the complement of the event asked about.

*Questions 4 to 6 refer to the following information. A high school surveyed random samples of 100 juniors and 100 seniors about the primary way each student gets to school. Each student reported exactly one primary way. The results are shown in the table. Suppose one of the 200 surveyed students is selected at random.*

| Grade | Bus | Car | Walk or bike | Total |
|---|---|---|---|---|
| Junior | 38 | 40 | 22 | 100 |
| Senior | 22 | 62 | 16 | 100 |
| Total | 60 | 102 | 38 | 200 |

**4. Answer (D)** (topic 2.4, skill 3.C)

What is the probability that the selected student does not take the bus?

$P(\text{not bus}) = 1 - P(\text{bus}) = 1 - \frac{60}{200} = 0.70$.

- (A) This is $P(\text{bus}) = \frac{60}{200}$, not its complement.
- (B) This is $P(\text{car}) = \frac{102}{200}$; students who walk or bike also do not take the bus.
- (C) This is the proportion of juniors who do not take the bus, $\frac{40 + 22}{100}$; the question is about all 200 students.

**5. Answer (A)** (topic 2.5, skill 4.B)

Which of the following correctly justifies that the events "the selected student takes the bus" and "the selected student walks or bikes" are mutually exclusive?

Two events are mutually exclusive when they cannot occur together, that is, when their joint probability is 0. Each student reported exactly one primary way, so no student is in both events.

- (B) A sum less than 1 does not show that the events cannot occur together.
- (C) Equal conditional and unconditional probabilities would show independence, not mutual exclusivity (and here $P(\text{bus} \mid \text{walk or bike}) = 0$).
- (D) This equation is the condition for independence, not for mutual exclusivity.

**6. Answer (C)** (topic 2.6, skill 3.C)

Given that the selected student gets to school by car, what is the probability that the student is a senior?

$P(\text{senior} \mid \text{car}) = \frac{P(\text{senior} \cap \text{car})}{P(\text{car})} = \frac{62/200}{102/200} = \frac{62}{102} \approx 0.608$.

- (A) This is the joint probability $P(\text{senior} \cap \text{car}) = \frac{62}{200}$, not a conditional probability.
- (B) This is $P(\text{car}) = \frac{102}{200}$.
- (D) This is $P(\text{car} \mid \text{senior}) = \frac{62}{100}$, the conditional probability in the other direction.

**7. Answer (A)** (topic 2.6, skill 3.C)

A box contains 8 phone chargers, 3 of which are defective. An inspector selects 2 chargers at random, one after the other, without replacement. What is the probability that both selected chargers are defective?

By the general multiplication rule, $P(\text{both defective}) = P(D_1) \cdot P(D_2 \mid D_1) = \frac{3}{8} \cdot \frac{2}{7} = \frac{6}{56} \approx 0.107$.

- (B) This uses $\frac{3}{8} \cdot \frac{3}{8}$, as if the first charger were replaced; without replacement the second probability is $\frac{2}{7}$.
- (C) This is the probability that the first charger selected is defective, $\frac{3}{8}$; the second charger must also be defective.
- (D) This is the probability that exactly one of the two chargers is defective, $2 \cdot \frac{3}{8} \cdot \frac{5}{7}$.

**8. Answer (D)** (topic 2.7, skill 3.C)

A building has two security sensors that operate independently. If someone enters, the first sensor detects the person with probability 0.9 and the second detects the person with probability 0.8. What is the probability that at least one of the sensors detects a person who enters?

$P(A \cup B) = P(A) + P(B) - P(A \cap B)$, and independence gives $P(A \cap B) = (0.9)(0.8) = 0.72$. So $P(A \cup B) = 0.9 + 0.8 - 0.72 = 0.98$. (Equivalently, $1 - (0.1)(0.2) = 0.98$.)

- (A) This is the probability that exactly one sensor detects the person, $(0.9)(0.2) + (0.1)(0.8)$.
- (B) This is the probability that both sensors detect the person.
- (C) This is the probability for the first sensor alone; the second sensor adds coverage when the first one misses.

**9. Answer (B)** (topic 2.5, skill 4.B)

At a high school, a student is selected at random. Let $F$ be the event that the student is a freshman and $S$ be the event that the student is a senior. Both events have probability greater than 0. Which of the following is true about events $F$ and $S$?

No student is both a freshman and a senior, so $P(F \cap S) = 0$: the events are mutually exclusive. Independence would require $P(F \cap S) = P(F) \cdot P(S)$, which is greater than 0. Equivalently, knowing the student is a freshman changes the probability of being a senior to 0.

- (A) A joint probability of 0 makes the events mutually exclusive, which is different from independent; here it rules out independence.
- (C) Independence depends on $P(F \cap S) = P(F) \cdot P(S)$, not on the sum of the probabilities.
- (D) The class sizes are not needed: any positive probabilities give $P(F) \cdot P(S) > 0 = P(F \cap S)$.

**10. Answer (C)** (topic 2.6, skill 3.C)

A factory produces parts, and 4% of them are defective. An automatic inspection flags 95% of the defective parts and also flags 10% of the parts that are not defective. A part is selected at random and is flagged. What is the probability that the part is defective?

$P(\text{defective} \cap \text{flagged}) = (0.04)(0.95) = 0.038$ and $P(\text{flagged}) = 0.038 + (0.96)(0.10) = 0.134$. So $P(\text{defective} \mid \text{flagged}) = \frac{0.038}{0.134} \approx 0.284$.

- (A) This is $P(\text{defective} \cap \text{flagged})$, the joint probability.
- (B) This is $P(\text{flagged})$, the probability that a randomly selected part is flagged.
- (D) This is $P(\text{flagged} \mid \text{defective})$, the conditional probability in the other direction.

## Solutions and scoring guidelines: Section II: Free Response

### Question 1: Theater ticket buyers (5 points)

A community theater surveyed a random sample of 300 people who bought tickets last season. Each buyer was classified by ticket type (single-show ticket or season pass) and by how the ticket was purchased (online, at the box office, or by phone). The results are shown in the table.

| Ticket type | Online | Box office | Phone | Total |
|---|---|---|---|---|
| Single-show ticket | 90 | 60 | 30 | 180 |
| Season pass | 85 | 15 | 20 | 120 |
| Total | 175 | 75 | 50 | 300 |

#### Part A (3 points)

Suppose one of the 300 surveyed buyers is selected at random.

**A (i) Calculate the probability that the selected buyer purchased online or has a season pass. Show your work.** *(1 point; topic 2.7, skill 3.C)*

*Solution.* $P(\text{online} \cup \text{season}) = P(\text{online}) + P(\text{season}) - P(\text{online} \cap \text{season}) = \frac{175}{300} + \frac{120}{300} - \frac{85}{300} = \frac{210}{300} = 0.70$.

- **1 point:** Correct probability 0.70 with supporting work
- *Note:* Responses that earn this point: a correct expression with the values substituted and the answer 0.70, for example $\frac{175}{300} + \frac{120}{300} - \frac{85}{300} = 0.70$, or a count of the buyers in the union, $\frac{90 + 85 + 15 + 20}{300} = \frac{210}{300} = 0.70$.
- *Note:* Responses that do not earn this point: the answer 0.70 with no supporting work; $\frac{175 + 120}{300} \approx 0.983$ (the 85 online season-pass holders are counted twice); $\frac{85}{300}$ (the intersection, not the union).

**A (ii) Calculate the probability that the selected buyer has a season pass, given that the buyer purchased online. Show your work.** *(1 point; topic 2.6, skill 3.C)*

*Solution.* $P(\text{season} \mid \text{online}) = \frac{P(\text{season} \cap \text{online})}{P(\text{online})} = \frac{85/300}{175/300} = \frac{85}{175} \approx 0.486$.

- **1 point:** Correct conditional probability $\frac{85}{175} \approx 0.486$ with supporting work
- *Note:* Responses that earn this point: $\frac{85}{175}$ or $\frac{85/300}{175/300}$, with the answer approximately 0.486 (0.49 is acceptable).
- *Note:* Responses that do not earn this point: the answer with no supporting work; $\frac{85}{120} \approx 0.708$ (this is $P(\text{online} \mid \text{season})$); $\frac{85}{300} \approx 0.283$ (the joint probability).

**A (iii) Determine whether the events "the buyer has a season pass" and "the buyer purchased by phone" are independent. Justify your answer.** *(1 point; topic 2.7, skill 4.B)*

*Solution.* $P(\text{season} \mid \text{phone}) = \frac{20}{50} = 0.40$ and $P(\text{season}) = \frac{120}{300} = 0.40$. Because $P(\text{season} \mid \text{phone}) = P(\text{season})$, knowing that a buyer purchased by phone does not change the probability that the buyer has a season pass, so the events are independent.

- **1 point:** Concludes the events are independent, with a correct comparison of probabilities
- *Note:* Responses that earn this point: a correct comparison with values and the conclusion "independent": $P(\text{season} \mid \text{phone}) = \frac{20}{50} = 0.40 = P(\text{season}) = \frac{120}{300}$; or $P(\text{phone} \mid \text{season}) = \frac{20}{120} = \frac{1}{6} = P(\text{phone}) = \frac{50}{300}$; or $P(\text{season} \cap \text{phone}) = \frac{20}{300} \approx 0.0667 = P(\text{season}) \cdot P(\text{phone}) = (0.40)\left(\frac{1}{6}\right)$.
- *Note:* Responses that do not earn this point: a conclusion with no comparison; "not independent because a buyer can have a season pass and buy by phone" (this confuses independence with mutual exclusivity); a comparison of two unrelated probabilities, such as $P(\text{season} \mid \text{phone})$ with $P(\text{phone})$.

#### Part B (2 points)

The theater's director claims that 40% of all ticket buyers have season passes. A staff member assumed the director's claim is true and simulated selecting random samples of 10 ticket buyers. For each simulated buyer, a random integer from 1 to 10 was generated, with 1 to 4 representing a season-pass holder and 5 to 10 representing a single-show buyer. The staff member ran 200 trials and recorded the number of season-pass holders in each simulated sample of 10. The results are shown in the table.

| Season-pass holders in the sample of 10 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Number of trials | 1 | 9 | 23 | 44 | 49 | 41 | 23 | 7 | 2 | 1 | 0 | 200 |

**B (i) Use the simulation results to estimate the probability that a random sample of 10 ticket buyers includes 8 or more season-pass holders, assuming the director's claim is true.** *(1 point; topic 2.3, skill 3.C)*

*Solution.* In 2 + 1 + 0 = 3 of the 200 trials, the simulated sample included 8 or more season-pass holders. The estimated probability is $\frac{3}{200} = 0.015$.

- **1 point:** Correct estimate $\frac{3}{200} = 0.015$
- *Note:* Responses that earn this point: $\frac{2 + 1 + 0}{200} = \frac{3}{200} = 0.015$, or the answer 0.015 with the counts 2, 1, and 0 identified.
- *Note:* Responses that do not earn this point: $\frac{2}{200} = 0.01$ (exactly 8 only); $\frac{10}{200} = 0.05$ (7 or more); a probability calculated from a formula instead of from the simulation results.

**B (ii) In a random sample of 10 ticket buyers this month, 8 had season passes. Does this result give reason to doubt the director's claim? Justify your answer using your estimate from part B (i).** *(1 point; topic 2.3, skill 4.B)*

*Solution.* Yes. If 40% of all ticket buyers had season passes, a random sample of 10 with 8 or more season-pass holders would happen in only about 1.5% of samples (3 of 200 simulated samples). Because this result would be very unusual if the claim were true, it gives reason to doubt the director's claim (it suggests the proportion of season-pass holders is greater than 40%).

- **1 point:** Concludes there is reason to doubt the claim, justified by the small estimated probability under the claim
- *Note:* Responses that earn this point: "yes" (or "the claim is doubtful"), with reasoning that 8 or more season-pass holders is unlikely (about 0.015) when the claim is true. A response that reads a large estimate from part B (i) correctly as "no reason to doubt" also earns this point.
- *Note:* Responses that do not earn this point: a conclusion that does not refer to the estimated probability; a statement that the sample proves the claim is false; reasoning that 8 of 10 is 80%, which is not 40%, without considering how likely such a sample is if the claim is true.

## Coverage of topics

| Topic | Points |
|---|---|
| 2.3 Estimating Probabilities Using Simulation | 5 |
| 2.4 Introduction to Probability | 1 |
| 2.5 Mutually Exclusive Events | 2 |
| 2.6 Conditional Probability | 4 |
| 2.7 Independent Events and Unions of Events | 3 |
| **Total** | **15** |

## About this exam

- Framework: AP Statistics Course and Exam Description, effective Fall 2026 (current PDF on AP Central), Unit 2: Probability, Random Variables, and Probability Distributions, topics 2.3-2.7. [Course and Exam Description (PDF)](https://apcentral.collegeboard.org/media/pdf/ap-statistics-course-and-exam-description.pdf)
- Covers learning objectives 2.3.A, 2.4.A, 2.5.A, 2.6.A, and 2.7.A only. Random variables, the binomial distribution, and the normal distribution (topics 2.8 to 2.10) are not assessed; part B uses a simulation, not a binomial formula.
- Questions 4 to 6 form a multiple-choice set on one stimulus, as the revised exam's multiple-choice section includes set-based questions.
- The free-response question is scored analytically, one point at a time, with decision rules for each point, following the format of the Fall 2026 exam's scoring guidelines (each AP free-response question there is worth 10 points; this one is shorter).
- Calculations follow the CED's expectation that work shows the structure of the rule, the substituted values, and the answer.
- Scoring: Multiple choice: 1 point each, no penalty for wrong answers. Free response: 5 points, one per subpart, each earned independently according to its decision rules.
- Timing: Suggested only; scaled from AP pacing (42 multiple-choice questions in 90 minutes, about 2.1 minutes each; a 10-point free-response question in about 22.5 minutes, about 2.25 minutes per point).
- Rights: Original questions, data, and review material written for StudySprint; all scenarios and data are hypothetical. No College Board questions, stimuli, or scoring guidelines were copied or adapted; the scoring format imitates the general style of AP free-response scoring.
- Review status: Answers recomputed by tools/checks/recompute/model_exam_stats_u2_test1.py. Not yet reviewed by a statistics teacher.
