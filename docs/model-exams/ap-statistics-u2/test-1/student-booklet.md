# AP Statistics Unit 2 Model Exam, Test 1: Probability (Topics 2.3 to 2.7)

**Student booklet**

| Section | Questions | Points | Suggested time |
|---|---|---|---|
| Section I: Multiple Choice | 10 | 10 | 22 minutes |
| Section II: Free Response | 1 | 5 | 13 minutes |
| **Total** | **11** | **15** | **35 minutes** |

Calculator: permitted. A graphing calculator with statistical capabilities is expected, as on both sections of the AP exam.

**Formulas.** Probability formulas as given on the AP Statistics formula sheet.

- $P(A \cup B) = P(A) + P(B) - P(A \cap B)$
- $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$

Name: ______________________________ Date: ______________ Period: ______

---

## Section I: Multiple Choice (10 points)

*Choose the best answer for each question. A graphing calculator is permitted.*

**1.** A basketball player makes 80% of her free throws in the long run, and the results of her free throws are independent of one another. Which of the following statements is true?

(A) Over a very large number of free throws, the proportion she makes will get closer and closer to 0.80.  
(B) In any set of 10 free throws, she will make exactly 8 of them, because 80% of 10 is 8.  
(C) After she misses two free throws in a row, she is more likely than usual to make the next one.  
(D) After her first 5 free throws of a game, the proportion she has made will be very close to 0.80.  

**2.** At a grocery store, 35% of customers use a loyalty card. A manager wants to use a table of random digits to simulate whether each of the next 20 customers uses a loyalty card. Which of the following is a correct way to assign digits to simulate one customer?

(A) Use one digit: 0 to 3 represents using a card, and 4 to 9 represents not using a card.  
(B) Use a pair of digits: 00 to 34 represents using a card, and 35 to 99 represents not using a card.  
(C) Use a pair of digits: 00 to 35 represents using a card, and 36 to 99 represents not using a card.  
(D) Use a pair of digits: 00 to 34 represents using a card, 35 to 69 represents not using a card, and 70 to 99 is skipped.  

**3.** A cereal company puts one of 4 different toys, chosen at random with equal probability, in each box. A student simulated buying boxes until all 4 toys were collected and recorded the number of boxes needed. The table shows the results of 100 trials. Based on the simulation, what is the estimated probability that more than 8 boxes are needed to collect all 4 toys?

| Boxes needed | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 or more | Total |
|---|---|---|---|---|---|---|---|---|---|
| Number of trials | 9 | 15 | 14 | 13 | 12 | 9 | 7 | 21 | 100 |

(A) 0.12  
(B) 0.37  
(C) 0.49  
(D) 0.63  

*Questions 4 to 6 refer to the following information. A high school surveyed random samples of 100 juniors and 100 seniors about the primary way each student gets to school. Each student reported exactly one primary way. The results are shown in the table. Suppose one of the 200 surveyed students is selected at random.*

| Grade | Bus | Car | Walk or bike | Total |
|---|---|---|---|---|
| Junior | 38 | 40 | 22 | 100 |
| Senior | 22 | 62 | 16 | 100 |
| Total | 60 | 102 | 38 | 200 |

**4.** What is the probability that the selected student does not take the bus?

(A) 0.30  
(B) 0.51  
(C) 0.62  
(D) 0.70  

**5.** Which of the following correctly justifies that the events "the selected student takes the bus" and "the selected student walks or bikes" are mutually exclusive?

(A) No student reported both ways as a primary way, so $P(\text{bus} \cap \text{walk or bike}) = 0$.  
(B) $P(\text{bus}) + P(\text{walk or bike}) = \frac{98}{200}$, which is less than 1.  
(C) $P(\text{bus} \mid \text{walk or bike})$ is equal to $P(\text{bus})$.  
(D) $P(\text{bus} \cap \text{walk or bike})$ is equal to $P(\text{bus}) \cdot P(\text{walk or bike})$.  

**6.** Given that the selected student gets to school by car, what is the probability that the student is a senior?

(A) 0.310  
(B) 0.510  
(C) 0.608  
(D) 0.620  

**7.** A box contains 8 phone chargers, 3 of which are defective. An inspector selects 2 chargers at random, one after the other, without replacement. What is the probability that both selected chargers are defective?

(A) 0.107  
(B) 0.141  
(C) 0.375  
(D) 0.536  

**8.** A building has two security sensors that operate independently. If someone enters, the first sensor detects the person with probability 0.9 and the second detects the person with probability 0.8. What is the probability that at least one of the sensors detects a person who enters?

(A) 0.26  
(B) 0.72  
(C) 0.90  
(D) 0.98  

**9.** At a high school, a student is selected at random. Let $F$ be the event that the student is a freshman and $S$ be the event that the student is a senior. Both events have probability greater than 0. Which of the following is true about events $F$ and $S$?

(A) They are independent, because $P(F \cap S) = 0$.  
(B) They are not independent, because $P(F \cap S) = 0$ but $P(F) \cdot P(S) > 0$.  
(C) They are independent only if $P(F) + P(S) = 1$.  
(D) It cannot be determined whether they are independent without the class sizes.  

**10.** A factory produces parts, and 4% of them are defective. An automatic inspection flags 95% of the defective parts and also flags 10% of the parts that are not defective. A part is selected at random and is flagged. What is the probability that the part is defective?

(A) 0.038  
(B) 0.134  
(C) 0.284  
(D) 0.950  

---

## Section II: Free Response (5 points)

*Show all of your work. For each calculation, show the expression or rule you use, the values you substitute, and your answer. Clearly explain your reasoning and state conclusions in context. Label your answers by part and subpart (for example, A (i)).*

### Question 1 (5 points)

A community theater surveyed a random sample of 300 people who bought tickets last season. Each buyer was classified by ticket type (single-show ticket or season pass) and by how the ticket was purchased (online, at the box office, or by phone). The results are shown in the table.

| Ticket type | Online | Box office | Phone | Total |
|---|---|---|---|---|
| Single-show ticket | 90 | 60 | 30 | 180 |
| Season pass | 85 | 15 | 20 | 120 |
| Total | 175 | 75 | 50 | 300 |

**Part A** *(3 points)* Suppose one of the 300 surveyed buyers is selected at random.

**i.** Calculate the probability that the selected buyer purchased online or has a season pass. Show your work. *(1 point)*

&nbsp;

**ii.** Calculate the probability that the selected buyer has a season pass, given that the buyer purchased online. Show your work. *(1 point)*

&nbsp;

**iii.** Determine whether the events "the buyer has a season pass" and "the buyer purchased by phone" are independent. Justify your answer. *(1 point)*

&nbsp;

**Part B** *(2 points)* The theater's director claims that 40% of all ticket buyers have season passes. A staff member assumed the director's claim is true and simulated selecting random samples of 10 ticket buyers. For each simulated buyer, a random integer from 1 to 10 was generated, with 1 to 4 representing a season-pass holder and 5 to 10 representing a single-show buyer. The staff member ran 200 trials and recorded the number of season-pass holders in each simulated sample of 10. The results are shown in the table.

| Season-pass holders in the sample of 10 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Number of trials | 1 | 9 | 23 | 44 | 49 | 41 | 23 | 7 | 2 | 1 | 0 | 200 |

**i.** Use the simulation results to estimate the probability that a random sample of 10 ticket buyers includes 8 or more season-pass holders, assuming the director's claim is true. *(1 point)*

&nbsp;

**ii.** In a random sample of 10 ticket buyers this month, 8 had season passes. Does this result give reason to doubt the director's claim? Justify your answer using your estimate from part B (i). *(1 point)*

&nbsp;
