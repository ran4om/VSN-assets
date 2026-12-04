# Mathematik: Lineare Gleichungssysteme & Matrizenrechnung

2IBK · Angewandte Mathematik (MAM) · 1. Schularbeit, 14.12.2026, 1 Stunde
Sources: Angewandte Mathematik @ HAK 2 (Veritas), S. 7–17, 20–22, 29–35, 42–44, Lösungen S. 139–143; lesson notes (THUER).

## [English]

Notation used in this file: a point or solution pair is written (x | y). A matrix is written row by row in square brackets, rows separated by a semicolon: [2 5 3; 0 6 9] has the rows (2 5 3) and (0 6 9). A column vector is written as (a, b, c)ᵀ or as [a; b; c].

### Linear systems in two variables (Lineare Gleichungssysteme mit 2 Variablen): definitions, solutions, word problems

#### Linear equation in two variables (lineare Gleichung in zwei Variablen)

[DEFINITION] An equation of the form a·x + b·y = c (a, b, c real numbers, a, b ≠ 0) is a **linear equation in the variables x and y (lineare Gleichung in den Variablen x und y)**. A pair of numbers (x | y) that makes the equation true is a **solution of the equation (Lösung der Gleichung)**.

- **Solution set (Lösungsmenge):** a linear equation in two variables has infinitely many solutions. Drawn in a coordinate system, they form a straight line (Gerade).
- To draw it, rewrite the equation as y = k·x + d (solve for y). k is the slope (Steigung), d the y-intercept.

**Example / Übung – Musterbeispiel 1.01 (Sachertorte):** One piece of Sachertorte and 2 cups of coffee cost € 8,50.
- Variables: x … price of one Sachertorte, y … price of one coffee.
- Equation: x + 2y = 8,50
- Solve for y: y = −½x + 4,25
- Some solutions: (1,00 | 3,75), (2,00 | 3,25), (3,00 | 2,75), (3,50 | 2,50).
- One possible answer: cake € 3,50, coffee € 2,50. All solutions lie on the line y = −½x + 4,25.

[DIAGRAM SUGGESTION: coordinate system, x and y in euro (0 to 9 and 0 to 4,5). Four dots (1 | 3,75), (2 | 3,25), (3 | 2,75), (3,5 | 2,5), then the full line y = −0,5x + 4,25 from (0 | 4,25) to (8,5 | 0).]

#### Linear system (lineares Gleichungssystem, LGS)

[DEFINITION] A **linear system with two equations in two variables (lineares Gleichungssystem)** has the form
I: a·x + b·y = c
II: d·x + e·y = f
A pair (x | y) that satisfies **both** equations is the **solution of the system (Lösung des Gleichungssystems)**. The numbers a, b, c, d, e, f are the **coefficients (Koeffizienten)**.

- Example: I: 2x − y = 5 → x has coefficient 2, y has coefficient −1. II: x + 6y = 3 → x has coefficient 1, y has coefficient 6.
- **Graphical meaning:** each equation is a line. The solution is the **intersection point S (Schnittpunkt)** of the two lines.

[INFO] Always check a solution by putting it into **both** original equations (Probe). Both sides must be equal.

#### Word problems (Textaufgaben): the 4 steps

[DEFINITION] Steps for a word problem:
1. **Define the variables (Variablendefinition):** "x … price of 1 kg apples" (with unit!).
2. **Set up two equations (Gleichungen aufstellen)** from the two pieces of information.
3. **Solve the system** with a method (see next section).
4. **Answer sentence (Antwortsatz)** with units, and do a check.

[TIP] Typical Schularbeit trap: two different units in one task (litres and bottles, kg and g, minutes and hours). Convert first. Another trap: forgetting the answer sentence. It costs points.

**Example / Übung – Musterbeispiel 1.02 (apples and pears, solved graphically):** Chef Toni buys 3 kg apples and 1 kg pears for € 7,20. A week later he pays € 15,20 for 2 kg apples and 5 kg pears.
- x … price of 1 kg apples, y … price of 1 kg pears
- I: 3x + y = 7,20 → y = −3x + 7,20
- II: 2x + 5y = 15,20 → y = −0,4x + 3,04
- Draw both lines. They meet at S(1,6 | 2,4).
- Answer: 1 kg apples costs € 1,60, 1 kg pears costs € 2,40.

[DIAGRAM SUGGESTION: coordinate system 0–8 (x in euro) and 0–7,5 (y in euro). Line I from (0 | 7,2) to (2,4 | 0), line II from (0 | 3,04) to (7,6 | 0). Mark S(1,6 | 2,4) in orange.]

**Example / Übung – Aufgabe 1.03 (Cheeseburger, as solved in class, Lesson 1):** One cheeseburger and three portions of fries cost € 6,00. Three cheeseburgers and two portions of fries cost € 6,80.
- x … price of 1 cheeseburger, y … price of 1 portion of fries
- I: x + 3y = 6,00
- II: 3x + 2y = 6,80
- Elimination: I · 3 → 3x + 9y = 18,00
- Subtract II: 7y = 11,20
- y = 11,20 : 7 = 1,60
- Put into I: x + 3 · 1,60 = 6,00 → x + 4,80 = 6,00 → x = 1,20
- Answer: a cheeseburger costs € 1,20, a portion of fries € 1,60. Graphically: S(1,20 | 1,60).

**Practice tasks (book p. 9 and 11) with verified answers:**
- **1.04** A landlord orders 180 litres of wine in 0,75 L and 1 L bottles; he gets 200 bottles.
  x … number of 0,75 L bottles, y … number of 1 L bottles
  I: x + y = 200
  II: 0,75x + y = 180
  I − II: 0,25x = 20 → x = 80, y = 120
  Answer: 80 bottles of 0,75 L and 120 bottles of 1 L.
- **1.05** Beer mats: 3 drinks X and 5 drinks Y cost € 18,90; 2 X and 3 Y cost € 11,90.
  I: 3x + 5y = 18,90; II: 2x + 3y = 11,90
  Result: x = 2,80, y = 2,10 → drink X € 2,80, drink Y € 2,10.
- **1.06** 7 calves and 4 foals bring € 14.200; 5 calves and 8 foals bring € 23.000.
  I: 7x + 4y = 14 200; II: 5x + 8y = 23 000
  Result: a calf costs € 600, a foal € 2.500.
- **1.07** Write a word problem for a given system. a) I: 2x + y = 8, II: 3x + 4y = 20 (book example: 2 pear juices and 1 raspberry juice cost € 8; 3 pear juices and 4 raspberry juices cost € 20; solution x = 2,40, y = 3,20). b) I: 2x + 2y = 26, II: x − y = 7 (marbles: twice the red plus twice the green = 26, 7 more red than green; solution 10 red, 3 green).
- **1.08** A guesthouse has 3-bed and 5-bed rooms, 59 beds in total. There is one more 3-bed room than 5-bed rooms.
  I: 3x + 5y = 59; II: x = y + 1
  Substitute: 3(y + 1) + 5y = 59 → 8y = 56 → y = 7, x = 8
  Answer: 8 three-bed rooms and 7 five-bed rooms.
- **1.09** Bikes and cars: 72 vehicles, 232 wheels.
  I: x + y = 72; II: 2x + 4y = 232
  Result: 28 bikes, 44 cars.
- **1.13** A librarian orders 60 novels and 40 chronicles for € 780. Each novel becomes € 1 cheaper, each chronicle € 2 cheaper; now he gets 70 novels and 50 chronicles for the same € 780.
  I: 60x + 40y = 780
  II: 70(x − 1) + 50(y − 2) = 780 → 70x + 50y = 950
  Result: x = 5, y = 12 → reduced chronicle: 12 − 2 = € 10.
- **1.15** A punch needs half as much sparkling wine as fruit juice. Together they are ¾ of the punch (z litres).
  I: x = y/2; II: x + y = ¾·z
  Result: x = z/4 litres sparkling wine, y = z/2 litres fruit juice.
- **1.16** (Cartoon) One Radler plus two bags of peanuts cost € 12; 6 Radler and 7 bags cost € 52,50.
  I: x + 2y = 12; II: 6x + 7y = 52,50
  Result: Radler € 4,20, peanuts € 3,90.
- **1.17** A youth hostel has 184 beds in 2-bed and 3-bed rooms, half as many 2-bed rooms as 3-bed rooms.
  I: x = y/2; II: 2x + 3y = 184
  Result: 23 two-bed rooms, 46 three-bed rooms.
- **1.18** 60 sheep and lambs. A lamb eats 1 kg grass a day, a sheep twice as much; 75 kg in total.
  I: x + y = 60; II: 2x + y = 75
  Result: 15 sheep, 45 lambs. b) sheep eat 30 kg, lambs 45 kg.
- **1.83** (theatre, USA) 2 adults + 2 children: 18 dollars; 1 adult + 3 children: 16.50 dollars.
  I: 2a + 2c = 18; II: a + 3c = 16,50
  Result: adult 5.25, child 3.75 → 3 adults + 3 children cost 27 dollars ("27 dollars, please").
- **1.82** (linear cost function K(x) = k·x + F) 20 pieces cost € 70.000, 80 pieces cost € 130.000.
  I: 70 000 = 20k + F; II: 130 000 = 80k + F
  II − I: 60 000 = 60k → k = 1 000, F = 50 000
  Answer: fixed costs € 50.000, costs per piece € 1.000.
- **1.74** Ali takes two loans, € 20.000 in total, at 3,5 % and 4 %; interest in year 1: € 725.
  I: x + y = 20 000; II: 0,035x + 0,04y = 725
  Result: loan 1 € 15.000, loan 2 € 5.000.

### Solving methods (Lösungsverfahren)

[DEFINITION] There are three calculation methods and one graphical method. All give the same solution.
- **Equating method (Gleichsetzungsverfahren / Komparationsverfahren):** solve both equations for the same variable and set the two expressions equal.
- **Substitution method (Einsetzungsverfahren / Substitutionsverfahren):** solve one equation for one variable and substitute (insert) it into the other equation.
- **Elimination / addition method (Additionsverfahren / Gaußsches Eliminationsverfahren):** multiply the equations by suitable numbers, then add or subtract them so that one variable disappears.
- **Graphical method (grafisches Lösen):** write both equations as y = k·x + d, draw both lines, read off the intersection point S(x | y).

[TIP] Which method is fastest? (book hints, Aufgabe 1.80)
- Gleichsetzungsverfahren: when both equations already read "y = …" (or "x = …").
- Einsetzungsverfahren: when one variable has the coefficient 1.
- Additionsverfahren: when one variable has the same (or opposite) coefficient in both equations, or one equation is easy to multiply to get that.

**Example / Übung – Musterbeispiel 1.10 (sheep and hens), all three methods:** On the farm there are sheep and hens: 40 eyes and 64 legs.
- x … number of sheep, y … number of hens
- I: 2x + 2y = 40 (every animal has 2 eyes)
- II: 4x + 2y = 64 (sheep 4 legs, hens 2)

Gleichsetzungsverfahren:
- I: y = 20 − x
- II: y = (64 − 4x) : 2 = 32 − 2x
- Set equal: 20 − x = 32 − 2x → x = 12
- y = 20 − 12 = 8

Einsetzungsverfahren:
- From I: y = 20 − x
- Into II: 4x + 2·(20 − x) = 64
- 4x + 40 − 2x = 64 → 2x = 24 → x = 12, then y = 8

Additionsverfahren:
- I · (−1): −2x − 2y = −40
- II: 4x + 2y = 64
- Add: 2x = 24 → x = 12, then y = 8

Answer: 12 sheep and 8 hens live on the farm.

**Example / Übung – Lesson 4, task 1 (class notes): 3x + 2y = 16, x − y = 2**
- Calculate (substitution): from II, x = y + 2
- 3(y + 2) + 2y = 16 → 5y + 6 = 16 → y = 2, x = 4
- Check: 3·4 + 2·2 = 16 ✓ and 4 − 2 = 2 ✓
- Draw: I: y = 8 − 1,5x, plot (0 | 8) and (2 | 5). II: y = x − 2, plot (0 | −2) and (2 | 0).
- The lines meet at S(4 | 2).

**Example / Übung – Lesson 4, task 4 (class notes): 3x + 4y = 18, 5x − 2y = 4**
- Calculate (elimination): II · 2 → 10x − 4y = 8
- Add I: 13x = 26 → x = 2
- Into II: 10 − 2y = 4 → y = 3
- Check: 3·2 + 4·3 = 18 ✓ and 5·2 − 2·3 = 4 ✓
- Draw: I: y = 4,5 − 0,75x, plot (0 | 4,5) and (6 | 0). II: y = 2,5x − 2, plot (0 | −2) and (2 | 3).
- The lines meet at S(2 | 3).

[DIAGRAM SUGGESTION: two small coordinate systems side by side. Left: lines y = 8 − 1,5x and y = x − 2 meeting at S(4 | 2). Right: lines y = 4,5 − 0,75x and y = 2,5x − 2 meeting at S(2 | 3). Mark the two plotted points on each line.]

[TIP] For a graph: two points per line are enough. Use x = 0 and an x where y is a whole number. Use a ruler. Label lines I and II and the point S.

**Practice tasks – Aufgabe 1.11 (solve and draw), verified:**
- a) I: 2x + y = 12, II: 5x + y = 18. I − II: −3x = −6 → x = 2, y = 8. Solution (2 | 8). (Solved in class, Lesson 1.)
- b) I: 6x − 12y = 24, II: 4x + 8y = 4. I − 1,5·II: −24y = 18 → y = −0,75, x = 2,5. Solution (2,5 | −0,75).
- c) I: 9y − 7x + 5 = 0, II: 10x − 18y = −10. Rewrite: I: −7x + 9y = −5, II : 2: 5x − 9y = −5. Add: −2x = −10 → x = 5, y = 10/3 ≈ 3,33. Solution (5 | 3,3̄).
- d) I: −6x + 5y = −6, II: 14x − 10y = 34. II : 2: 7x − 5y = 17. Add: x = 11, y = 12. Solution (11 | 12).
- e) I: x − 3y − 7/2 = 0, II: x − 18y = 20. I: x − 3y = 3,5. I − II: 15y = −16,5 → y = −1,1, x = 0,2. Solution (0,2 | −1,1).
- f) I: 8x/6 + 5y = 2/3, II: 2x + 20y/3 = 4. Solution (14 | −3,6).
- g) I: x = 1 + y, II: x = 5y/3 − 2. Equate: 1 + y = 5y/3 − 2 → y = 4,5, x = 5,5. Solution (5,5 | 4,5).
- h) I: −x/5 − y/4 = −6/40, II: x/5 − 2y/4 = −3/10. Add: −3y/4 = −9/20 → y = 0,6, x = 0. Solution (0 | 0,6).
- i) I: 8x + 14y = 40, II: x + 9y = 39/2. Solution (1,5 | 2).
- j) I: −0,7x = 5 − 3y, II: y = 5 − 0,6x. Substitute: −0,7x = 5 − 3(5 − 0,6x) = −10 + 1,8x → −2,5x = −10 → x = 4, y = 2,6. Solution (4 | 2,6).
- k) I: −2x − 3y = −86, II: −x = −y − 13. Solution (25 | 12).
- l) I: (14x + 8y)/5 = (10x + 2)/2, II: (5x + 1)/3 = (3y + 10)/8. Solution (1 | 2).

**Aufgabe 1.12 (first remove fractions/brackets), verified:**
- a) I: (x − 3)/2 = y + 1, II: (2x − 5)/3 − 10y = 6 → (4 | −0,5)
- b) I: (−3 + y)(2 + x) = (4 + y)(−3 + x), II: (x + 9)(−6 + y) = (y − 5)(x + 4) → (20/3 | 122/15) ≈ (6,67 | 8,13)
- c) → (3 | −2)
- d) I: 3/2 + (4x − 6)/12 = −(3y − 3x − 5)/4 + y, II: −2/12 = y/3 + x/2 → (−3 | 4)

**Aufgabe 1.14 (parameter a):** a) I: 2x − 4y = 4a, II: −2x + 5y = 5a. I + II: y = 9a, then x = 20a. Solution (20a | 9a). c) I: ax + y = 0, II: x − ay = 0. I − a·II: y(1 + a²) = 0 → y = 0, x = 0. Solution (0 | 0).

**Aufgabe 1.32 (find the mistake):**
- a) Method: Einsetzungsverfahren. II: 4x + 2y = 40 gives x = 10 − 0,5y ✓. Mistake: 5·(10 − 0,5y) is 50 − 2,5y, not 50 − 0,5y. Correct: 50 − 2,5y + y = 13 → y = 74/3, x = −7/3.
- b) Method: Additionsverfahren. Mistake: they subtracted instead of adding. Correct: I + II gives 8x = 48 → x = 6, y = −2.
- c) Method: Additionsverfahren. 67y = 201 → y = 3 is right. Mistake: x = −2. Correct: 6x + 15 = 27 → x = 2.

**Aufgabe 1.78 (check the transformation):** I: (3x + 2)/5 = (5y + 4)/6, II: (5y − 2x)/4 = (5x − 2y)/11.
- I · 30: 18x − 25y = 8 is correct. Then · 5 gives 90x − 125y = **40** (not 8).
- II · 44: 11(5y − 2x) = 4(5x − 2y) → 55y − 22x = 20x − 8y → **−42x + 63y = 0** (not −20x + 55y = 14).
- Correct solution: (6 | 4). Check: (18 + 2)/5 = 4 = (20 + 4)/6 ✓.

**Aufgabe 1.70 (mixed, verified):** a) (5 | −3) b) (2 | 7) c) (1 | 2) d) (−1 | 0) e) (2 | −3) f) (3 | −2) g) (2/3 | 3/4) h) (2,5 | −0,75) i) (1 | 2) j) (26 | 4) k) false statement → parallel lines, no solution l) (2,5 | 0,6).

**Aufgabe 1.72:** line through A(2 | 1) and B(6 | 7): 1 = 2k + d, 7 = 6k + d → k = 1,5, d = −2 → f(x) = 1,5x − 2. Through C(2 | 0), D(6 | −6): f(x) = −1,5x + 3.

**Aufgabe 1.69:** I: −3x − 2y = −4 → y = −1,5x + 2. II: −y + 2x = 1 → y = 2x − 1. Figure 1 is right: one line falls from (0 | 2), one rises from (0 | −1); they cross at about (0,86 | 0,71).

**Aufgabe 1.80 (choose a method):** a) I: 8x + 13y = 31, II: −2x − 7y = 12 → Additionsverfahren (II · 4, then add: x drops out). b) y = −5 + 4x, y = 5x + 20 → Gleichsetzungsverfahren (both already "y = …"). c) 2x − 4,5y = 1,5, −4x − 4y = 12 → Additionsverfahren (I · 2, add). d) 9x − 8y = 16, −9x − 7y = 14 → Additionsverfahren (add directly).

### Types of solutions (Lösungsfälle)

[DEFINITION] A linear system in two variables has either
- **exactly one solution (genau eine Lösung):** the lines intersect in one point S. Different slopes.
- **no solution (keine Lösung):** the lines are **parallel (parallel)**. Same slope, different y-intercept d. Calculating gives a **false statement (falsche Aussage)** like 0 = −10. Solution set L = { }.
- **infinitely many solutions (unendlich viele Lösungen):** the lines are **identical (identisch)**. Same slope and same d. Calculating gives a **true statement (wahre Aussage)** like 0 = 0. Every point on the line is a solution.

[TIP] Quick check without solving: write both equations as y = k·x + d. Different k → one solution. Same k, different d → none. Same k and same d → infinitely many. Or: if one equation is a multiple of the other on the left side only → none; on both sides → infinitely many.

**Example / Übung – Musterbeispiel 1.19 (exactly one solution):** I: x + y = 20, II: 2x + y = 32.
- I · (−2): −2x − 2y = −40
- Add II: −y = −8 → y = 8, x = 12
- Graph: I: y = −x + 20, II: y = −2x + 32 → intersection S(12 | 8).

**Example / Übung – Musterbeispiel 1.20 (no solution):** I: 2x + y = 10, II: 4x + 2y = 10.
- I · (−2): −4x − 2y = −20
- Add II: 0 = −10 → false statement
- Graph: I: y = −2x + 10, II: y = −2x + 5 → same slope, different d → parallel.

**Example / Übung – Musterbeispiel 1.21 (infinitely many solutions):** I: x + y = 20, II: 2x + 2y = 40.
- I · (−2): −2x − 2y = −40
- Add II: 0 = 0 → true statement
- Graph: both are y = −x + 20 → identical lines.

[DIAGRAM SUGGESTION: three coordinate systems side by side. 1) lines y = −x + 20 and y = −2x + 32 crossing at S(12 | 8), caption "genau eine Lösung". 2) parallel lines y = −2x + 10 and y = −2x + 5, caption "keine Lösung". 3) one line y = −x + 20 labelled "I = II", caption "unendlich viele Lösungen".]

**Practice tasks (book p. 13 and 20–22), verified:**
- **1.22** Give a system with the only solution (5 | 1): e.g. 2x + 5y = 15 and 3x + 2y = 17. For (2 | 3): 7x + 2y = 20 and 9x + 15y = 63. For (0 | 4): 100x + 36y = 144 and −45y = −180. For (−1 | 3): 51x + 24y = 21 and 16x − 42y = −142. (Many answers are possible: choose any coefficients, compute the right side.)
- **1.23** Why no solution? a) I: 2x + 4y = 9/2, II: y = 2 − x/2 → II · 4 and rearranged: 2x + 4y = 8. Same left side, different right side → false statement → parallel. b) I: 2x + 3y = 6, II: −6x − 9y = −18: II is I · (−3) → these are identical lines, so there are infinitely many solutions (the book key says so too).
- **1.24** Complete so there are infinitely many solutions (equations must be equivalent): a) 3x + 5y = 8 (half of 6x + 10y = 16). b) 3x − y = 7 and 12x − 4y = 28. c) 25x + 30y = 15 and 5x + 6y = 3. d) 3,5x + 5,5y = 54 (half of 7x + 11y = 108).
- **1.25** I: 3y + 2ax = 4, II: 3ax − 2y = 3. a) Exactly one solution for every a ≠ 0, e.g. a = 6: solution (17/78 | 6/13). b) No solution for a = 0: then 3y = 4 and −2y = 3 contradict each other.
- **1.26** With 3x − 5y = 32: a) only solution (4 | −4): e.g. 5x + 6y = −4 (check: 20 − 24 = −4 ✓). b) no solution: e.g. 3x − 5y = 48 (same left side, other right side).
- **1.27** I: x − y = −1, II: −3x + 3y = 3. II is I · (−3) → infinitely many solutions on the line y = x + 1. Solutions: (0 | 1), (−1 | 0), (5 | 6), (−8 | −7). Not solutions: (0 | −1), (2 | 2). Two more: (2 | 3), (4 | 5).
- **1.28** I: x + ay = 1, II: bx + 2y = 4 with solution (5 | −5): 5 − 5a = 1 → a = 4/5; 5b − 10 = 4 → b = 14/5.
- **1.30** g: x/2 + y/2 = 1 (that is y = −x + 2), h: ax + 2y = b. g = h: a = 2, b = 4. g ∥ h: a = 2, b ≠ 4 (e.g. b = 2). g and h intersect: a ≠ 2 (e.g. a = 5, b = 6).
- **1.31** a) I: 2y − x = 4, II: 2y − x = 2 → parallel, L = { }. b) I: 2,5x + 2,5y = 5, II: x + y = 2 → identical, L = {(x | y) | y = −x + 2}.
- **1.33** I: y = ax + b, II: y = cx + d. No solution: a = c and b ≠ d. One solution: a ≠ c. Infinitely many: a = c and b = d.
- **1.29** From a list of equations, pairs with one solution: 5x − 2 = y and y = −5x + 2; x − y − 5 = 0 and y = −2x − 5. No solution: 4x − 2y − 10 = 0 and 2x − y = 0; 5y − 2 = x and y = x/5 + 3. Infinitely many: y = x/2 + 5 and 2y = x + 10; 2x + 4y − 20 = 0 and y = −x/2 + 5.

### Modelling with linear systems (Modellierung mit LGS): mixture, rate and motion problems

#### Mixture problems (Mischungsaufgaben)

[DEFINITION] In a mixture the **amount of pure substance (Reinstoff)** adds up: amount₁ · percentage₁ + amount₂ · percentage₂ = total amount · percentage of mixture. For prices: kg₁ · price₁ + kg₂ · price₂ = total kg · price of mixture.

[TIP] Make a table with three columns (substance 1, substance 2, mixture) and the rows "percentage", "amount", "pure substance". The last row gives the equation. Write percentages as decimals (40 % = 0,40 = 40/100).

**Example / Übung – Musterbeispiel 1.34 (fruit juice):** Laura mixes 15 L and 30 L of two juices and gets 40 % fruit content. With 30 L of juice 1 and 15 L of juice 2 she gets 30 %.
- x … fruit percentage of juice 1, y … of juice 2

| | Juice 1 | Juice 2 | Mixture |
|---|---|---|---|
| fruit content | x % | y % | 40 % |
| amount (L) | 15 | 30 | 45 |
| fruit (L) | x/100 · 15 | y/100 · 30 | 40/100 · 45 |

- I: x/100 · 15 + y/100 · 30 = 40/100 · 45 → 15x + 30y = 1800
- II: x/100 · 30 + y/100 · 15 = 30/100 · 45 → 30x + 15y = 1350
- Solve: x = 20, y = 50
- Answer: juice 1 has 20 % fruit, juice 2 has 50 %.

**Practice tasks (book p. 15 and 21):**
- **1.36** Tea mix: linden tea € 6,40/kg, camomile € 5,20/kg; 6 kg mixture at 60 cent per 100 g (so € 36 for 6 kg).
  I: x + y = 6; II: 6,40x + 5,20y = 36
  Substitution: x = 6 − y → 38,4 − 6,40y + 5,20y = 36 → −1,20y = −2,4 → y = 2, x = 4
  Answer: 4 kg linden tea and 2 kg camomile tea.
- **1.37** 80 % vinegar essence + water → 5 % vinegar. For the same amount of 4 % vinegar, 0,025 dm³ less essence is used.
  x … essence (L), y … amount of vinegar (L)
  I: 0,8x = 0,05y; II: 0,8(x − 0,025) = 0,04y
  Result: x = 0,125, y = 2 → a) 0,125 L essence. b) water: 2 − 0,125 = 1,875 L.
- **1.38** 40 dL carrot juice (20 mg vitamin C/100 mL) + 60 dL apple juice (50 mg/100 mL): 800 mg + 3000 mg = 3800 mg in 10 L → 38 mg/100 mL.
- **1.39** Aperol Veneziano: 0,1 L Aperol + 0,15 L Prosecco → 10,7 %; 0,15 L Aperol + 0,1 L Prosecco → 10,8 %.
  I: 0,1x + 0,15y = 0,25 · 10,7; II: 0,15x + 0,1y = 0,25 · 10,8
  Result: Aperol 11 % vol, Prosecco 10,5 % vol.
- **1.40** Rye flour € 0,68/kg, wheat flour € 0,60/kg; mixture € 0,65/kg. With 60 kg more wheat and 60 kg less rye: € 0,62/kg.
  I: 0,68x + 0,60y = 0,65(x + y); II: 0,68(x − 60) + 0,60(y + 60) = 0,62(x + y)
  Result: 100 kg rye flour, 60 kg wheat flour.
- **1.43** Raw milk 3,8 % fat; cream 29 %, skimmed milk 0,5 %; 5,7 t raw milk. Correct systems: **2** (x + y = 5700 in kg; x/200 + 29y/100 = 216,6) and **4** (x + y = 5,7 in t; 0,005x + 0,29y = 0,2166). System 1 mixes tonnes and kg; system 3 uses x − y. (Solution: 5040 kg skimmed milk, 660 kg cream.)
- **1.44** Coffee: 7 kg Arabica + 9 kg Robusta → € 10,25/kg; 9 kg Arabica + 7 kg Robusta → € 9,75/kg.
  I: 7x + 9y = 16 · 10,25 = 164; II: 9x + 7y = 16 · 9,75 = 156
  Result: Arabica € 8/kg, Robusta € 12/kg.
- **1.45** 15 L 95-octane + 5 L 98-octane: € 29,50; 5 L + 15 L: 100 cent more (€ 30,50). Correct system: **4** (15x + 5y = 29,50; 5x + 15y = 30,50). Solution: € 1,45 and € 1,55 per litre.
- **1.75** Salt solutions: 6 dm³ A + 2 dm³ B → 56,25 %; 4 dm³ A + 12 dm³ B → 68,75 %.
  a) Question: what is the salt percentage of solutions A and B?
  b) I: 6x + 2y = 8 · 0,5625; II: 4x + 12y = 16 · 0,6875 (x, y as decimals)
  Solution: x = 0,5, y = 0,75 → A has 50 %, B has 75 % salt.
  c) I: 12x + 4y = 16 · 0,5625, II: 8x + 24y = 32 · 0,6875: "12 dm³ of solution 1 and 4 dm³ of solution 2 give 56,25 %; 8 dm³ and 24 dm³ give 68,75 %." Same solution (0,5 | 0,75).
  d) As lines: y = −3x + 2,25 and y = −x/3 + 0,92 → figure (1), they cross at (0,5 | 0,75).

#### Rate problems (Leistungsaufgaben)

[DEFINITION] Work done = rate · time. Typical: pipes filling or emptying a pool, machines working together. If two pipes work at the same time, their amounts add up: rate₁ · time₁ + rate₂ · time₂ = total amount. If a pipe empties the whole tank in t hours, it does 1/t of the job per hour.

[TIP] Use one time unit (minutes **or** hours) and one volume unit (1 m³ = 1000 L = 10 hL).

**Example / Übung – Musterbeispiel 1.35 (swimming pool):** A pool holds 984 m³. Pipe 1 open 24 min and pipe 2 open 30 min empty it. Pipe 1 open 18 min and pipe 2 open 20 min leave 2960 hL.
- x … rate of pipe 1 (L/min), y … rate of pipe 2 (L/min)
- 984 m³ = 984 000 L; 2960 hL = 296 000 L
- I: 24x + 30y = 984 000, divide by (−3): −8x − 10y = −328 000
- II: 18x + 20y = 984 000 − 296 000 = 688 000, divide by 2: 9x + 10y = 344 000
- Add: x = 16 000, then y = 20 000
- Answer: pipe 1: 16 000 L/min = 160 hL/min; pipe 2: 20 000 L/min = 200 hL/min.

**Practice tasks:**
- **1.41** Silo with two pipes: 4 h pipe 1 + 3 h pipe 2 empty 3/5; the rest needs 3 h pipe 1 + 1,5 h pipe 2.
  x, y … part of the silo per hour
  I: 4x + 3y = 3/5; II: 3x + 1,5y = 2/5
  Result: x = 1/10, y = 1/15 → pipe 1 alone 10 h, pipe 2 alone 15 h; per hour 1/10 and 1/15 of the content.
- **1.42** Bathtub 2,4 hL = 240 L. Warm and cold water 0,2 h = 12 min together fill it. Also: 1/6 h = 10 min both together and then cold water alone for 1/12 h = 5 min.
  I: 12(x + y) = 240; II: 10(x + y) + 5y = 240
  Result: warm 12 L/min, cold 8 L/min. b) Filling time with cold water only: t = 240 L : 8 L/min = 30 min.
- **1.81** Pool 18 m × 5 m × 2 m; A open 2 h and B 90 min → level drops 130 cm (117 m³ = 117 000 L); A 1,5 h and B 2 h → 120 cm (108 000 L).
  I: 120x + 90y = 117 000; II: 90x + 120y = 108 000
  Result: A ≈ 685,71 L/min, B ≈ 385,71 L/min. Whole pool (180 000 L) with A only: 180 000 : 685,71 ≈ 262,5 min ≈ 4 h 22 min.

#### Motion problems (Bewegungsaufgaben)

[DEFINITION] distance = speed · time, **s = v · t** (Weg = Geschwindigkeit · Zeit). Units: s in km, m; t in h, min, s; v in km/h, m/s. 1 m/s = 3,6 km/h.
- **Towards each other (Gegenverkehr):** the two distances add up to the total distance: v₁·t + v₂·t = s.
- **Catching up (Einholen):** both cover the same distance; the one who starts later has less time: v₁·t₁ = v₂·t₂ with t₁ = t₂ + delay.
- **With / against the current or wind:** downstream v + w, upstream v − w (v own speed, w speed of the river or wind).

[TIP] Convert minutes into hours before using km/h: 30 min = 0,5 h, 15 min = 0,25 h, 90 min = 1,5 h. A table "speed | time | distance" per person helps.

**Example / Übung – Musterbeispiel 1.46 (hikers towards each other):** The trail is 13,1 km long. Two hikers start at the same time from both ends. The second walks a quarter faster. They meet after 90 min.
- v₁, v₂ … speeds in km/h
- I: v₂ = 5/4 · v₁
- At the meeting point both are the same distance from Biberg: II: 13,1 − 1,5·v₁ = 1,5·v₂
- Substitute I: 13,1 − 1,5v₁ = 1,875v₁ → 3,375v₁ = 13,1 → v₁ ≈ 3,88, v₂ ≈ 4,85
- a) Hiker 1: 3,88 km/h, hiker 2: 4,85 km/h. b) Meeting point: s = 4,85 · 1,5 ≈ 7,28 km from Biberg.

**Example / Übung – Musterbeispiel 1.47 (catching up):** Dajana leaves at 9:00 by bike at 18 km/h. 30 min later Jenny follows by motorbike at 50 km/h.

| | speed (km/h) | time (h) | distance (km) |
|---|---|---|---|
| Dajana | 18 | t₁ | 18·t₁ |
| Jenny | 50 | t₂ | 50·t₂ |

- I: 18·t₁ = 50·t₂ (same distance)
- II: t₁ = t₂ + 0,5 (Dajana half an hour longer)
- Substitute: 18(t₂ + 0,5) = 50t₂ → 9 = 32t₂ → t₂ = 0,28125 h ≈ 16,9 min
- Answer: Jenny catches Dajana after almost 17 minutes, at about 9:47.

[DIAGRAM SUGGESTION: number line (road) for 1.46: start A (Asitz) at the left, B (Biberg) at the right, 13,1 km. Arrow from the left with "v₁ · 1,5", arrow from the right with "v₂ · 1,5", meeting point S marked 7,28 km from Biberg.]

**Practice tasks (book p. 17 and 21–22), verified:**
- **1.48** 70 km, Fenja 35 km/h, cousin 25 km/h towards each other: 35t + 25t = 70 → t = 7/6 h. Distance from Saalfelden: 25 · 7/6 ≈ 29,167 km.
- **1.49** Bus leaves 8:00 at 80 km/h; brother leaves 1 h later at 110 km/h. 80t = 110(t − 1) → t = 11/3 h. a) He catches the bus 3 h 40 min after 8:00, at 11:40. b) 80 · 11/3 ≈ 293,3 km from Salzburg.
- **1.50** 22,5 km apart. Karoline leaves 9:00, Milan 9:15, they meet 11:38. If they left together, they would meet after 2,5 h.
  I: (158/60)·x + (143/60)·y = 22,5; II: 2,5(x + y) = 22,5
  Result: Karoline 4,2 km/h, Milan 4,8 km/h.
- **1.51** Swimmer against the current 3 km/h, with the current 11,1 km/h. v − w = 3, v + w = 11,1 → w = 4,05 km/h.
- **1.52** Linz–Vienna 300 km: downstream 11 h, upstream 15 h. v + w = 300/11 ≈ 27,27; v − w = 20. a) river 3,64 km/h, b) ship 23,64 km/h, c) downstream ≈ 27,27 km/h (book: 27,28 from rounded values). Sara cannot run along at 27 km/h.
- **1.53** Boat: (130 + x)·5 min = (130 − x)·8 min (same distance y). 650 + 5x = 1040 − 8x → 13x = 390 → x = 30 km/h.
- **1.54** Escalator 10 m: walking down 7 s, walking up 25 s. (p + e)·7 = 10, (p − e)·25 = 10 → e = 18/35 m/s ≈ 1,85 km/h.
- **1.55** Ship downstream 23 km/h, upstream 9 km/h: own speed 16 km/h, current 7 km/h.
- **1.56** Glider 150 km: with tail wind 1 h 15 min (v + w = 120), against 1 h 40 min (v − w = 90) → glider 105 km/h, wind 15 km/h.
- **1.57** A and B 375 km apart. Towards each other they meet after 2,5 h; same direction the car catches the truck after 12,5 h. 2,5(a + l) = 375, 12,5(a − l) = 375 → car 90 km/h, truck 60 km/h. b) They meet 2,5 · 90 = 225 km from A.
- **1.58** A–B 100 km; car from A at 9:00 with 80 km/h, motorbike from B at 9:30 with 120 km/h. 80t + 120(t − 0,5) = 100 → t = 0,8 h → 64 km from A.
- **1.76** Cessna 302 km/h starts 13:30; Concorde 2172 km/h starts 180 min later. 302t = 2172(t − 3) → t ≈ 3,48 h. The Concorde catches up about 29 min after its start, at about 16:59.
- **1.84** You run 0,2 km/min, the horse 0,5 km/min and starts 6 min later. 0,2t = 0,5(t − 6) → t = 10 min. You get 2 km before you are caught, after 10 minutes.

### Matrices (Matrizen): definitions, elements, format, vectors, transposed matrix

[DEFINITION] A **matrix (Matrix, plural Matrizen)** is a rectangular arrangement of numbers.
- **Elements (Elemente / Komponenten):** the single entries. a₁₂ is the element in **row 1, column 2**. Always: first row, then column (zuerst Zeilen, später Spalten).
- **Format (Format / Größe):** a matrix with m rows and n columns is an **m×n matrix**. A 1×1 matrix can be seen as a number.
- **Square matrix (quadratische Matrix):** same number of rows and columns.
- **Vectors (Vektoren):** matrices with only one row (**row vector, Zeilenvektor**) or only one column (**column vector, Spaltenvektor**).
- **Transposed matrix (transponierte Matrix) Aᵀ:** swap rows and columns. Row 1 of A becomes column 1 of Aᵀ. An m×n matrix becomes n×m.
- Matrices are named with bold capital letters (A, B), vectors with bold small letters (a, b) or with an arrow.

**Example / Übung – book p. 30:** A = [2 5 3; 0 6 9] is a 2×3 matrix.
- a₁₂ = 5, a₂₁ = 0
- Row vectors: (2 5 3) and (0 6 9)
- Column vectors: (2, 0)ᵀ, (5, 6)ᵀ, (3, 9)ᵀ
- Aᵀ = [2 0; 5 6; 3 9] (3×2)

[DIAGRAM SUGGESTION: general matrix A with elements a₁₁ … a_mn. Curly braces over the columns ("1. Spalte", "2. Spalte", "n-te Spalte") and next to the rows ("1. Zeile" … "m-te Zeile"). Highlight a₁₂ with the note "Zeile 1, Spalte 2".]

[TIP] Typical question: "Give the format, a₁₂ and a₃₁, all row and column vectors, and Aᵀ." If the row or column does not exist, write "a₃₁ does not exist" (existiert nicht).

**Practice – Aufgabe 2.02 (verified):**
- a) A = [3 5; 7 0; −2 1]: format 3×2; a₁₂ = 5, a₃₁ = −2; rows (3 5), (7 0), (−2 1); columns (3, 7, −2)ᵀ, (5, 0, 1)ᵀ; Aᵀ = [3 7 −2; 5 0 1].
- b) A = [2; 4; 3] (column vector): format 3×1; a₁₂ does not exist, a₃₁ = 3; rows (2), (4), (3); one column (2, 4, 3)ᵀ; Aᵀ = (2 4 3).
- c) A = [1 7 −1 3; 0 0 1 5; 6 0 0 1]: format 3×4; a₁₂ = 7, a₃₁ = 6; rows (1 7 −1 3), (0 0 1 5), (6 0 0 1); columns (1, 0, 6)ᵀ, (7, 0, 0)ᵀ, (−1, 1, 0)ᵀ, (3, 5, 1)ᵀ; Aᵀ = [1 0 6; 7 0 0; −1 1 0; 3 5 1].
- d) A = (0 6 9) (row vector): format 1×3; a₁₂ = 6, a₃₁ does not exist; Aᵀ = [0; 6; 9].

### Addition and subtraction of matrices (Addition und Subtraktion von Matrizen), scalar multiplication

[DEFINITION] Two matrices of the **same format** m×n are added or subtracted **element by element (komponentenweise)**: (A ± B)ᵢⱼ = aᵢⱼ ± bᵢⱼ. The result has the same format.
- **Scalar multiplication (Skalarmultiplikation, Multiplikation mit einer Zahl):** r · A multiplies **every** element by the number r.

[TIP] Before adding, check the formats. A 2×3 matrix and a 3×2 matrix cannot be added. In word problems: 1,4 · A means "40 % more", 0,9 · A means "10 % less".

**Example / Übung – introduction p. 30 (eggs, in boxes of 10):** orders of four branches (Filiale 1–4) by weight class M, L, XL.
- Week 1: W₁ = [10 5 5 0; 25 10 15 10; 5 5 5 10]
- Week 2: W₂ = [10 5 10 15; 15 20 20 5; 10 5 5 5]
- Total of both weeks: W₁ + W₂ = [20 10 15 15; 40 30 35 15; 15 10 10 15]
- Week 3, 40 % more than week 2: 1,4 · W₂ = [14 7 14 21; 21 28 28 7; 14 7 7 7]
- The book also shows this with technology (Musterbeispiel 2.01: TI-8x via MATRX → EDIT, or GeoGebra with A+B and 1.4*B).

**Practice tasks (book p. 31), verified:**
- **2.03** A = [7 3 −3; 1 0 2], B = [1 −1 2; 3 0 −4].
  a) 4A = [28 12 −12; 4 0 8]
  b) ½A = [3,5 1,5 −1,5; 0,5 0 1]
  c) A − B = [6 4 −5; −2 0 6]
  d) 2A + 3B = [17 3 0; 11 0 −8]
  e) 3A − ⅓B = [62/3 28/3 −29/3; 2 0 22/3] ≈ [20,67 9,33 −9,67; 2 0 7,33]
  f) 1,15 · (A + B) = 1,15 · [8 2 −1; 4 0 −2] = [9,2 2,3 −1,15; 4,6 0 −2,3]
- **2.04** p = (p₁, p₂, p₃)ᵀ: prices of trousers, dress, scarf. a) 0,9 · p: prices after a 10 % discount. b) p − (10, 10, 10)ᵀ: prices after € 10 off each. c) p = (p₁, 2p₁, p₃)ᵀ: the dress costs twice as much as the trousers.
- **2.05** Sofas "Heaven" and "Una" in white, black, red. Linz: L = [38 25; 102 47; 77 34]; Steyr: S = [42 33; 36 15; 24 26].
  a) L + S = [80 58; 138 62; 101 60]: sales of each model in both shops together.
  b) L − S = [−4 −8; 66 32; 53 8]. Row 1, column 2: −8 → Linz sold 8 white "Una" sofas fewer than Steyr.
  c) Linz +15 %: 1,15 · L = [43,7 28,75; 117,3 54,05; 88,55 39,1] ≈ [44 29; 117 54; 89 39].
  d) 1,3 · S − S = 0,3 · S: how many more sofas of each model Steyr should sell in quarter 2 than in quarter 1.
- **2.14** Fill in the missing elements: a) [3 □; □ −2] · (1, −8)ᵀ = (3, 21)ᵀ. Row 1: 3 − 8·□ = 3 → □ = 0. Row 2: □ + 16 = 21 → □ = 5. Matrix [3 0; 5 −2]. b) [4 □; □ 4] · [2 6; −3 −6] = [11 □; −6 □]. 8 − 3□ = 11 → □ = −1; 2□ − 12 = −6 → □ = 3. Full result: [4 −1; 3 4] · [2 6; −3 −6] = [11 30; −6 −6].

### Multiplication of two matrices (Multiplikation zweier Matrizen)

[DEFINITION] The product of an **m×n matrix A** and an **n×p matrix B** is an **m×p matrix C = A · B**. Element cᵢⱼ = aᵢ₁·b₁ⱼ + aᵢ₂·b₂ⱼ + … + aᵢₙ·bₙⱼ, so **"row times column" (Zeile mal Spalte)**: row i of A times column j of B, multiply pairwise and add.
- **When is A · B possible?** Only if **number of columns of A = number of rows of B**. The inner numbers must match: (m×**n**) · (**n**×p) = m×p.
- **Not commutative (Kommutativgesetz gilt nicht):** in general A · B ≠ B · A. Sometimes only one of them exists.
- A² = A · A only exists for square matrices.

[TIP] Check first, then calculate. Write the formats under the matrices: (3×2)·(2×3) → inner 2 = 2 ✓ → result 3×3. For word problems: **the column headings of the 1st factor must match the row headings of the 2nd factor; they disappear in the result.**

**Example / Übung – calculation example p. 32:** [5 2 1; 4 −3 6] · [−1 3; 0 9; 8 −2]
- Formats: (2×3) · (3×2) → result 2×2
- c₁₁ = 5·(−1) + 2·0 + 1·8 = 3
- c₁₂ = 5·3 + 2·9 + 1·(−2) = 31
- c₂₁ = 4·(−1) + (−3)·0 + 6·8 = 44
- c₂₂ = 4·3 + (−3)·9 + 6·(−2) = −27
- Result: [3 31; 44 −27]

[DIAGRAM SUGGESTION: "Falk scheme": matrix A at the bottom left, B shifted up to the right, result C at the bottom right. Arrows show row 1 of A and column 2 of B meeting in c₁₂.]

**Example / Übung – Musterbeispiel 2.06 (dried fruit mixtures):** nutrients per 100 g (table 1) and composition of mixtures M₁, M₂, M₃ (table 2, as decimals).

| Table 1 | Cranberries | Apricots | Kiwis | Dates |
|---|---|---|---|---|
| protein (g/100 g) | 0,6 | 5,3 | 4,1 | 2,0 |
| carbohydrates (g/100 g) | 80,5 | 50,5 | 44,3 | 66,1 |
| fat (g/100 g) | 0,5 | 0,6 | 2,6 | 0,5 |
| energy (kcal/100 g) | 339 | 249 | 251 | 285 |

| Table 2 | M₁ | M₂ | M₃ |
|---|---|---|---|
| Cranberries | 10 % | 0 % | 25 % |
| Apricots | 60 % | 40 % | 25 % |
| Kiwis | 10 % | 30 % | 25 % |
| Dates | 20 % | 30 % | 25 % |

- Protein in M₁: 0,6·0,1 + 5,3·0,6 + 4,1·0,1 + 2,0·0,2 = 4,05 g per 100 g.
- All 12 values with one product: (4×4) · (4×3) = 4×3:

| Result | M₁ | M₂ | M₃ |
|---|---|---|---|
| protein (g) | 4,05 | 3,95 | 3 |
| carbohydrates (g) | 56 | 53,32 | 60,35 |
| fat (g) | 0,77 | 1,17 | 1,05 |
| energy (kcal) | 265,4 | 260,4 | 281 |

- The fruits (columns of table 1 = rows of table 2) no longer appear in the result.

**Practice tasks (book p. 33 and 42–44), verified:**
- **2.07** A = [1 3; 0 5], B = [2 −1; 1 1]. A·B = [5 2; 5 5], but B·A = [2 1; 1 8]. So A·B ≠ B·A: matrix multiplication is not commutative.
- **2.08** Addition/subtraction: element by element, only for the same format. Multiplication: row times column, only if columns of the 1st = rows of the 2nd matrix.
- **2.09** (5×3) · (3×4) = a 5×4 matrix with 5 rows and 4 columns.
- **2.10** Compute A·B, B·A, A², B² if possible.
  a) A = [1 1; 1 1], B = [2 4; 1 3]: A·B = [3 7; 3 7], B·A = [6 6; 4 4], A² = [2 2; 2 2], B² = [8 20; 5 13].
  b) A = [2 5; 7 1; 0 8] (3×2), B = [5 3; 4 3] (2×2): A·B = [30 21; 39 24; 32 24]. B·A not possible (2 columns, 3 rows). A² not possible (not square). B² = [37 24; 32 21].
  c) A = [1 0 0; 0 1 0; 0 0 1] (3×3), B = [90 12 33; 45 10 35] (2×3): A·B not possible (3 ≠ 2). B·A = [90 12 33; 45 10 35] (unchanged). A² = A. B² not possible.
  d) A = [1 3; 5 7; 9 11] (3×2), B = [10 8 6; 4 2 0] (2×3): A·B = [22 14 6; 78 54 30; 134 94 54] (3×3), B·A = [104 152; 14 26] (2×2). A², B² not possible.
- **2.11** a) [2 −3; −5 1] · (4, −7)ᵀ = (29, −27)ᵀ. b) [4 1; 0 5; −3 6] · (6, −1)ᵀ = (23, −5, −24)ᵀ. c) (−6 2) · (4, 1)ᵀ = (−22) = −22. d) [1 3 1; 2 −1 5; 0 0 6] · (−2, 1, 3)ᵀ = (4, 10, 18)ᵀ.
- **2.12** a) [2 −6; −1/3 1] · (x, y)ᵀ = (2x − 6y, −x/3 + y)ᵀ. b) [5 0 1; −1 1 3; 6 2 4] · (x₁, x₂, x₃)ᵀ = (5x₁ + x₃, −x₁ + x₂ + 3x₃, 6x₁ + 2x₂ + 4x₃)ᵀ. (A matrix times a variable vector gives the left sides of a system of equations.)
- **2.13** A = [1 x; 2 3], B = [1 1; 1 2], find x so that A·B = B·A.
  A·B = [1 + x, 1 + 2x; 5, 8]
  B·A = [3, x + 3; 5, x + 6]
  Compare: 1 + x = 3 → x = 2; 1 + 2x = x + 3 → x = 2; 8 = x + 6 → x = 2. So x = 2.
- **2.15** C is 4×3, D is 2×3, E is square; A·(B − C) = E·D. E·D needs E with 2 columns → E is 2×2, E·D is 2×3. B − C needs B = 4×3. A·(4×3) = 2×3 → A is 2×4.
- **2.16** Hotel nights (rows January–March; columns Standard, Business, Suite) times price vector (69, 89, 139)ᵀ: [913 1286 52; 663 1403 42; 834 1370 50] · (69, 89, 139)ᵀ = (184 679, 176 452, 186 426)ᵀ. Revenue: January € 184.679, February € 176.452, March € 186.426.
- **2.17** Catering: prices P (rows C₁–C₅; columns rolls, cake, sparkling wine) = [0,99 1,89 2,80; 1,45 1,45 2,79; 1,00 1,50 3,00; 1,19 1,69 2,79; 1,29 1,59 3,10]; amounts Q (rows rolls, cake, wine; columns S₁–S₄) = [120 200 50 120; 80 150 40 0; 200 360 60 80]. P · Q (5×4), costs in €:

| | S₁ | S₂ | S₃ | S₄ | sum |
|---|---|---|---|---|---|
| C₁ | **830** | **1489,50** | 293,10 | **342,80** | **2955,40** |
| C₂ | 848 | 1511,90 | 297,90 | 397,20 | 3055 |
| C₃ | 840 | 1505 | **290** | 360 | 2995 |
| C₄ | 836 | 1495,90 | 294,50 | 366 | 2992,40 |
| C₅ | 902 | 1612,50 | 314,10 | 402,80 | 3231,40 |

  Cheapest per site: C₁ for S₁, S₂, S₄; C₃ for S₃. One supplier for all: C₁ (€ 2.955,40).
- **2.46** [4 −1; −3 0; □ 4; 3 1] (4×2), [4 −9; 8 □] (2×2), [1 2 −3 4; 5 −6 □ 10] (2×4). Only (2×4) · (4×2) = 2×2 fits: [1 2 −3 4; 5 −6 c 10] · [4 −1; −3 0; a 4; 3 1] = [4 −9; 8 b].
  Row 1 · column 1: 4 − 6 − 3a + 12 = 4 → a = 2
  Row 2 · column 1: 20 + 18 + 2c + 30 = 8 → c = −30
  Row 2 · column 2: −5 + 0 + 4c + 10 = 5 − 120 → b = −115
  Check row 1 · column 2: −1 + 0 − 12 + 4 = −9 ✓
- **2.47** a) [1 2 3; 4 5 6; 7 8 9] · [1 5 −3; −2 −10 6; 1 5 −3] = zero matrix. b) e.g. A = [1 1; 1 1], B = [1 −1; −1 1]: A·B = [0 0; 0 0]. c) No: for real numbers a·b = 0 only if a = 0 or b = 0. For matrices this rule does not hold.
- **2.48** a) (x y)·(x, y)ᵀ = x² + y². b) (x y)·[1 1; 1 1]·(x, y)ᵀ = x² + 2xy + y² = (x + y)². c) with [1 3/2; 3/2 2]: x² + 3xy + 2y². d) with [a b; b c]: ax² + 2bxy + cy².
- **2.50** p = (1,29 11,99) (row vector), x = (7, 3)ᵀ (column vector): p · x = 9,03 + 35,97 = 45. Yannick pays € 45 in total.
- **2.55** (2,90 4,80) · [15 18; 17 20] = (125,10 148,20): revenue from banana splits € 125,10, from strawberry sundaes € 148,20.

### Production processes, Gozintographs (Produktionsprozesse, Gozintographen)

[DEFINITION] Products are often made in stages: **raw materials / parts (Rohstoffe / Bestandteile)** → **intermediate products (Zwischenprodukte)** → **end products (Endprodukte)**. Three ways to show this:
- **Gozintograph (Gozintograph = Verflechtungsdiagramm):** boxes for the products, arrows "goes into" with the quantity needed for **one** piece of the target. The name is a pun on English "goes into".
- **Table (Tabelle):** rows "von" (from), columns "zu" (to).
- **Interconnection matrix (Verflechtungsmatrix = Produktionsmatrix) V:** the table without headings. V₁: raw materials → intermediate products, V₂: intermediate products → end products. Rows = inputs, columns = outputs. A missing arrow is a 0.
- **Total interconnection matrix (Verflechtungsmatrix der gesamten Produktion):** V = V₁ · V₂. Element vᵢⱼ = amount of raw material i in **one** end product j.
- **Demand vector (Nachfragevektor) n:** column vector with the ordered number of each end product.
- **Requirement vector (Bedarfsvektor):** V₁ · V₂ · n = amount of every raw material for the whole order. V₂ · n = number of intermediate products needed.
- **Prices:** with a price **row** vector p of the raw materials: p · V₁ = cost of each intermediate product, p · V₁ · V₂ = material cost of each end product.

[TIP] Order of factors: always "from left to right" along the arrows: raw → intermediate → end → demand. V₁ · V₂ · n works; n · V₁ does not. Interpret an element with both headings: "row Dübel, column Set B: 8 → one Set B needs 8 dowels". This interpretation is a typical Schularbeit question.

**Example / Übung – Musterbeispiel 2.18 (shelves, book p. 34):**
Gozintograph arrows (exact quantities):
- Seitenwände → Basisregal: 2
- Bodenbretter → Basisregal: 3; Bodenbretter → CD-Einsatz: 2; Bodenbretter → DVD-Einsatz: 1
- Schrauben → Basisregal: 12
- Dübel → CD-Einsatz: 8; Dübel → DVD-Einsatz: 4
- Basisregal → Set A: 1; Basisregal → Set B: 1
- CD-Einsatz → Set A: 1
- DVD-Einsatz → Set A: 1; DVD-Einsatz → Set B: 2

| from \ to | Basisregal | CD-Einsatz | DVD-Einsatz |
|---|---|---|---|
| Seitenwände | 2 | 0 | 0 |
| Bodenbretter | 3 | 2 | 1 |
| Schrauben | 12 | 0 | 0 |
| Dübel | 0 | 8 | 4 |

| from \ to | Set A | Set B |
|---|---|---|
| Basisregal | 1 | 1 |
| CD-Einsatz | 1 | 0 |
| DVD-Einsatz | 1 | 2 |

- V₁ = [2 0 0; 3 2 1; 12 0 0; 0 8 4] (4×3), V₂ = [1 1; 1 0; 1 2] (3×2)
- a) V = V₁ · V₂ = [2 2; 6 5; 12 12; 12 8] (4×2). Rows: side panels, shelf boards, screws, dowels; columns: Set A, Set B. Example: one Set B needs 5 shelf boards.
- b) Demand vector n = (50, 70)ᵀ (50 Sets A, 70 Sets B). V · n = (240, 650, 1440, 1160)ᵀ: 240 side panels, 650 shelf boards, 1440 screws, 1160 dowels.
- c) (p₁ p₂ p₃) · V₂ = (p₁ + p₂ + p₃, p₁ + 2p₃): the prices of one Set A and one Set B (from the prices of basic shelf, CD insert, DVD insert).
- **2.19** Prices of the sets from the prices of the parts: p · V₁ · V₂ (p = row vector of part prices).

[DIAGRAM SUGGESTION: Gozintograph for 2.18 in three columns. Left (Bestandteile): Seitenwände, Bodenbretter, Schrauben, Dübel. Middle (Zwischenprodukte): Basisregal, CD-Einsatz, DVD-Einsatz. Right (Endprodukte): Set A, Set B. Arrows exactly as in the list above, each labelled with its number.]

**Practice tasks (book p. 35 and 42–44), all verified:**
- **2.20** A confectioner makes 15 kg cherry cake (Kirschkuchen) and 12 kg curd slices (Topfenschnitten). 1 kg cherry cake: 0,5 kg dough + 0,5 kg cherry filling. 1 kg curd slices: 0,45 kg dough + 0,55 kg cream. 1 kg cherry filling: 1,3 kg cherries. 1 kg dough: 0,85 kg baking mix + 0,15 kg eggs. 1 kg cream: 0,5 kg cream mix + 0,3 kg curd + 0,2 kg eggs.
  Gozintograph arrows (in kg): Kirschen → Kirschfüllung 1,3; Backmischung → Teig 0,85; Eier → Teig 0,15; Eier → Creme 0,2; Crememischung → Creme 0,5; Topfen → Creme 0,3; Kirschfüllung → Kirschkuchen 0,5; Teig → Kirschkuchen 0,5; Teig → Topfenschnitten 0,45; Creme → Topfenschnitten 0,55.
  V₁ (rows Kirschen, Backmischung, Crememischung, Eier, Topfen; columns Kirschfüllung, Teig, Creme) = [1,3 0 0; 0 0,85 0; 0 0 0,5; 0 0,15 0,2; 0 0 0,3]
  V₂ (rows Kirschfüllung, Teig, Creme; columns Kirschkuchen, Topfenschnitten) = [0,5 0; 0,5 0,45; 0 0,55]
  V₁ · V₂ = [0,65 0; 0,425 0,3825; 0 0,275; 0,075 0,1775; 0 0,165]
  b) V₁ · V₂ · (15, 12)ᵀ = (9,75; 10,965; 3,3; 3,255; 1,98)ᵀ → cherries 9,75 kg, baking mix 10,965 kg, cream mix 3,3 kg, eggs 3,255 kg, curd 1,98 kg.
- **2.21** Wardrobes: Schrank A has 3 shelves (Regalboden), 1 trouser rail (Hosenaufhängung), 1 drawer (Schublade). Schrank B has 2 shelves, 1 clothes rail (Kleiderstange), 1 drawer. Deliveries: Schrank A → Graz 35, → Salzburg 20, → Klagenfurt 15; Schrank B → Graz 30, → Salzburg 40, → Klagenfurt 35.
  a) Arrows to add: Regalboden → A 3, Regalboden → B 2; Schublade → A 1, Schublade → B 1; Hosenaufhängung → A 1; Kleiderstange → B 1.
  V₁ (rows Regalboden, Schublade, Hosenaufhängung, Kleiderstange; columns A, B) = [3 2; 1 1; 1 0; 0 1]
  V₂ (rows A, B; columns Graz, Salzburg, Klagenfurt) = [35 20 15; 30 40 35]
  V₁ · V₂ = [165 140 115; 65 60 50; 35 20 15; 30 40 35]
  b) Row sums (· (1, 1, 1)ᵀ): 420 shelves, 175 drawers, 70 trouser rails, 105 clothes rails.
  c) Prices (10 30 30 5) for (shelf, drawer, trouser rail, clothes rail): (10 30 30 5) · V₁ = (90 55) → Schrank A € 90, Schrank B € 55. Times V₂: (4800 4000 3275) → Graz € 4.800, Salzburg € 4.000, Klagenfurt € 3.275.
- **2.22** Match term, meaning, format: V₁ · V₂ → D (total interconnection matrix), general matrix (3). p · V₁ · V₂ → E (prices of the end products), row vector (2). p · V₁ → C (prices of the intermediate products), row vector (2). V₁ · V₂ · n → B (demand for raw materials), column vector (1). V₂ · n → A (demand for intermediate products), column vector (1). Short: D3, E2, C2, B1, A1.
- **2.23 a)** Gozintograph arrows: T₁ → Z₁ 2; T₂ → Z₁ 3; T₂ → Z₂ 2; T₃ → Z₁ 4; T₃ → Z₂ 1; Z₁ → E₁ 3; Z₁ → E₂ 2; Z₁ → E₃ 1; Z₂ → E₁ 5; Z₂ → E₂ 2; Z₂ → E₃ 4.
  i. V₁ = [2 0; 3 2; 4 1] (rows T₁–T₃, columns Z₁, Z₂), V₂ = [3 2 1; 5 2 4] (rows Z₁, Z₂, columns E₁–E₃)
  ii. V = V₁ · V₂ = [6 4 2; 19 10 11; 17 10 8]. Last row, 2nd column: 10 → one piece of E₂ needs 10 pieces of T₃.
  iii. n = (700, 300, 500)ᵀ: V · n = (6400, 21 800, 18 900)ᵀ → 6400 T₁, 21 800 T₂, 18 900 T₃.
- **2.23 b)** Gozintograph arrows: T₁ → Z₁ 3; T₁ → Z₂ 2; T₁ → Z₃ 1; T₂ → Z₁ 2; T₂ → Z₂ 2; T₂ → Z₃ 2; Z₁ → E₁ 1; Z₁ → E₂ 5; Z₂ → E₁ 3; Z₂ → E₂ 1; Z₂ → E₃ 3; Z₃ → E₂ 2; Z₃ → E₃ 4.
  i. V₁ = [3 2 1; 2 2 2] (rows T₁, T₂; columns Z₁–Z₃), V₂ = [1 5 0; 3 1 3; 0 2 4] (rows Z₁–Z₃; columns E₁–E₃)
  ii. V = V₁ · V₂ = [9 19 10; 8 16 14]. Last row, 2nd column: 16 → one E₂ needs 16 pieces of T₂.
  iii. V · (700, 300, 500)ᵀ = (17 000, 17 400)ᵀ → 17 000 T₁, 17 400 T₂.
- **2.49** Gugelhupf (three steps). Arrows: Eier → Basisteig 1 Stück; Butter → Basisteig 65 g; Zucker → Basisteig 100 g; Mehl → Basisteig 125 g; Milch → Basisteig 25 mL; Kakao → Kakao 5 g; Glasur → Glasur 85 g; Basisteig → Teig hell 1; Basisteig → Teig dunkel 1; Kakao → Teig dunkel 1; Glasur → Glasur 1; Teig hell → Marmorgugelhupf 1; Teig dunkel → Marmorgugelhupf 1; Teig dunkel → Schokogugelhupf 2; Glasur → Schokogugelhupf 1.
  a) One chocolate Gugelhupf: 2 eggs, 130 g butter, 200 g sugar, 250 g flour, 50 mL milk, 10 g cocoa, 85 g icing.
  b) V₁ (rows Eier, Butter, Zucker, Mehl, Milch, Kakao, Glasur; columns Basisteig, Kakao, Glasur) = [1 0 0; 65 0 0; 100 0 0; 125 0 0; 25 0 0; 0 5 0; 0 0 85]. V₂ (rows Basisteig, Kakao, Glasur; columns Teig hell, Teig dunkel, Glasur) = [1 1 0; 0 1 0; 0 0 1]. V₃ (rows Teig hell, Teig dunkel, Glasur; columns Marmor, Schoko) = [1 0; 1 2; 0 1].
  c) (7×3)·(3×3)·(3×2) → 7 rows (raw materials), 2 columns (cakes).
  d) V₁·V₂·V₃ = [2 2; 130 130; 200 200; 250 250; 50 50; 5 10; 0 85]. Row 4, column 2: 250 → one chocolate Gugelhupf needs 250 g flour.
  e) V · (35, 20)ᵀ = (110; 7150; 11 000; 13 750; 2750; 375; 1700)ᵀ → 110 eggs, 7,15 kg butter, 11 kg sugar, 13,75 kg flour, 2,75 L milk, 375 g cocoa, 1,7 kg icing.
- **2.51** Tables T → Z = [3 1 4; 5 5 0; 0 1 7], Z → E = [a 8 0; b 0 3; c 2 1], T → E = [23 32 7; 15 40 15; 29 14 10]. First column: 3a + b + 4c = 23, 5a + 5b = 15, b + 7c = 29 → a = 2, b = 1, c = 4. (Check: the other columns of the product give 32, 40, 14 and 7, 15, 10 ✓.)
- **2.52** Chocolate: V₁ (rows dark chocolate, white chocolate, nuts; columns Dunkle, Weiße, dunkle Nuss, helle Nuss, Kuhfleck, Kuhfleck Nuss) = [100 0 70 0 85 60; 0 100 0 70 15 10; 0 0 30 30 0 30] (in g). V₂ (rows the 6 bars; columns boxes Helle Freude, Dunkle Versuchung, GeNuss, Pures Vergnügen, Süße Flecken, Paradies) = [0 2 0 2 0 1; 2 0 0 2 0 1; 0 1 1 0 0 1; 1 0 1 0 0 1; 0 0 0 0 2 1; 0 0 1 0 1 1].
  V = V₁ · V₂ = [0 270 130 200 230 315; 270 0 80 200 40 195; 30 30 90 0 30 90].
  a) "Helle Freude" = 2 Weiße + 1 helle Nuss → 270 g white chocolate and 30 g nuts.
  c) Last column (Paradies): 315 g dark chocolate, 195 g white chocolate, 90 g nuts per box. Row 2, column 5: one box "Süße Flecken" contains 40 g white chocolate.
  d) One "GeNuss" needs 130 g dark, 80 g white, 90 g nuts. 4000 : 90 ≈ 44,4; 50 000 : 130 ≈ 384; 50 000 : 80 = 625 → at most 44 boxes (nuts are the limit).
- **2.53** Bags: K = (k₁ k₂ k₃) · (7, 5, 20)ᵀ + F = 7k₁ + 5k₂ + 20k₃ + F. b) Same structure as K(x) = k·x + F: variable costs plus fixed costs. c) Average cost per piece: K divided by 7 + 5 + 20 = 32 pieces.
- **2.54** Engines: parts B → engines M = [75 120 68; 31 40 36; 8 15 5], part costs (0,1 0,2 0,3) GE, production costs (90 120 100) GE. a) Total cost = ((0,1 0,2 0,3) · [75 120 68; 31 40 36; 8 15 5] + (90 120 100)) · (x₁, x₂, x₃)ᵀ. Cost per engine: (106,1 144,5 115,5). b) For (300, 100, 900): 106,1·300 + 144,5·100 + 115,5·900 = 150 230 GE.
- **2.56** Concrete: materials per ton of component [0,5 0,55 0,7; 0,2 0,2 0,1; 0,2 0,15 0,1; 0,1 0,1 0,1] · components per building [80 180 200; 80 120 280; 240 300 320] · (3, 15, 9)ᵀ = (10 548, 2670, 2442, 1740)ᵀ → gravel 10 548 t, cement 2670 t, steel 2442 t, water 1740 t.

## [Deutsch]

Schreibweise in diesem Text: Ein Punkt bzw. Lösungspaar wird (x | y) geschrieben. Eine Matrix wird zeilenweise in eckigen Klammern geschrieben, Zeilen werden durch Strichpunkt getrennt: [2 5 3; 0 6 9] hat die Zeilen (2 5 3) und (0 6 9). Ein Spaltenvektor wird (a, b, c)ᵀ oder [a; b; c] geschrieben.

### Lineare Gleichungssysteme mit 2 Variablen: Definitionen, Lösungen, Textaufgaben

#### Lineare Gleichung in zwei Variablen

[DEFINITION] Eine Gleichung der Form a·x + b·y = c (a, b, c ∈ ℝ, a, b ≠ 0) heißt **lineare Gleichung in den Variablen x und y**. Ein Zahlenpaar (x | y), das die Gleichung erfüllt, heißt **Lösung der Gleichung**.

- **Lösungsmenge:** Eine lineare Gleichung in zwei Variablen hat unendlich viele Lösungen. Im Koordinatensystem bilden sie eine **Gerade**.
- Zum Zeichnen formt man nach y um: y = k·x + d. k ist die Steigung, d der y-Achsenabschnitt.

**Beispiel / Übung – Musterbeispiel 1.01 (Sachertorte):** Ein Stück Sachertorte und 2 Tassen Kaffee kosten 8,50 €.
- Variablen: x … Preis einer Sachertorte, y … Preis einer Tasse Kaffee
- Gleichung: x + 2y = 8,50
- Nach y umformen: y = −½x + 4,25
- Einige Lösungen: (1,00 | 3,75), (2,00 | 3,25), (3,00 | 2,75), (3,50 | 2,50)
- Eine mögliche Antwort: Torte 3,50 €, Kaffee 2,50 €. Alle Lösungen liegen auf der Geraden y = −½x + 4,25.

[DIAGRAM SUGGESTION: Koordinatensystem, x und y in Euro (0 bis 9 bzw. 0 bis 4,5). Vier Punkte (1 | 3,75), (2 | 3,25), (3 | 2,75), (3,5 | 2,5), danach die ganze Gerade y = −0,5x + 4,25 von (0 | 4,25) bis (8,5 | 0).]

#### Lineares Gleichungssystem (LGS)

[DEFINITION] Ein **lineares Gleichungssystem mit zwei Gleichungen in zwei Variablen** hat die Form
I: a·x + b·y = c
II: d·x + e·y = f
Ein Zahlenpaar (x | y), das **beide** Gleichungen erfüllt, heißt **Lösung des Gleichungssystems**. Die Zahlen a, b, c, d, e, f heißen **Koeffizienten**.

- Beispiel: I: 2x − y = 5 → x hat den Koeffizienten 2, y den Koeffizienten −1. II: x + 6y = 3 → x hat den Koeffizienten 1, y den Koeffizienten 6.
- **Grafische Bedeutung:** Jede Gleichung ist eine Gerade. Die Lösung ist der **Schnittpunkt S** der beiden Geraden.

[INFO] Mach immer die **Probe**: Lösung in **beide** ursprünglichen Gleichungen einsetzen. Beide Seiten müssen gleich sein.

#### Textaufgaben: die 4 Schritte

[DEFINITION] Vorgehen bei Textaufgaben:
1. **Variablendefinition:** „x … Preis für 1 kg Äpfel" (mit Einheit!).
2. **Zwei Gleichungen aufstellen** aus den beiden Informationen im Text.
3. **Gleichungssystem lösen** mit einem Verfahren (siehe nächster Abschnitt).
4. **Antwortsatz** mit Einheiten, dazu die Probe.

[TIP] Typische Schularbeitsfalle: zwei verschiedene Einheiten in einer Aufgabe (Liter und Flaschen, kg und g, Minuten und Stunden). Zuerst umrechnen. Zweite Falle: Antwortsatz vergessen. Das kostet Punkte.

**Beispiel / Übung – Musterbeispiel 1.02 (Äpfel und Birnen, grafisch gelöst):** Chefkoch Toni kauft 3 kg Äpfel und 1 kg Birnen um 7,20 €. Eine Woche später zahlt er für 2 kg Äpfel und 5 kg Birnen 15,20 €.
- x … Preis für 1 kg Äpfel, y … Preis für 1 kg Birnen
- I: 3x + y = 7,20 → y = −3x + 7,20
- II: 2x + 5y = 15,20 → y = −0,4x + 3,04
- Beide Geraden einzeichnen. Sie schneiden einander in S(1,6 | 2,4).
- Antwort: 1 kg Äpfel kostet 1,60 €, 1 kg Birnen kostet 2,40 €.

[DIAGRAM SUGGESTION: Koordinatensystem 0–8 (x in Euro) und 0–7,5 (y in Euro). Gerade I von (0 | 7,2) bis (2,4 | 0), Gerade II von (0 | 3,04) bis (7,6 | 0). S(1,6 | 2,4) orange markieren.]

**Beispiel / Übung – Aufgabe 1.03 (Cheeseburger, so wie in der Stunde gelöst, Lesson 1):** Ein Cheeseburger und drei Portionen Pommes kosten 6,00 €. Drei Cheeseburger und zwei Portionen Pommes kosten 6,80 €.
- x … Preis für 1 Cheeseburger, y … Preis für 1 Portion Pommes
- I: x + 3y = 6,00
- II: 3x + 2y = 6,80
- Eliminationsverfahren: I · 3 → 3x + 9y = 18,00
- II abziehen: 7y = 11,20
- y = 11,20 : 7 = 1,60
- In I einsetzen: x + 3 · 1,60 = 6,00 → x + 4,80 = 6,00 → x = 1,20
- Ergebnis: 1 Cheeseburger kostet 1,20 €, 1 Portion Pommes 1,60 €. Grafisch: Schnittpunkt S(1,20 | 1,60).

**Übungsaufgaben (Buch S. 9 und 11) mit überprüften Lösungen:**
- **1.04** Ein Wirt bestellt 180 Liter Wein in 0,75-L- und 1-L-Flaschen und bekommt 200 Flaschen.
  x … Anzahl der 0,75-L-Flaschen, y … Anzahl der 1-L-Flaschen
  I: x + y = 200
  II: 0,75x + y = 180
  I − II: 0,25x = 20 → x = 80, y = 120
  Antwort: 80 Flaschen zu 0,75 L und 120 Flaschen zu 1 L.
- **1.05** Bierdeckel: 3 Getränke X und 5 Getränke Y kosten 18,90 €; 2 X und 3 Y kosten 11,90 €.
  I: 3x + 5y = 18,90; II: 2x + 3y = 11,90
  Ergebnis: x = 2,80, y = 2,10 → Getränk X 2,80 €, Getränk Y 2,10 €.
- **1.06** 7 Kälber und 4 Fohlen bringen 14.200 €; 5 Kälber und 8 Fohlen bringen 23.000 €.
  I: 7x + 4y = 14 200; II: 5x + 8y = 23 000
  Ergebnis: Ein Kalb kostet 600 €, ein Fohlen 2.500 €.
- **1.07** Textaufgaben zu einem gegebenen System erfinden. a) I: 2x + y = 8, II: 3x + 4y = 20 (Buch: Karla kauft 2 Bio-Birnensäfte und 1 Himbeersaft um 8 €, Konstantin 3 Birnensäfte und 4 Himbeersäfte um 20 €; Lösung x = 2,40, y = 3,20). b) I: 2x + 2y = 26, II: x − y = 7 (Murmeln: doppelte Anzahl rote plus doppelte Anzahl grüne = 26, 7 rote mehr als grüne; Lösung 10 rote, 3 grüne).
- **1.08** Eine Pension hat 3-Bett- und 5-Bett-Zimmer mit 59 Betten. Es gibt um 1 Dreibettzimmer mehr als Fünfbettzimmer.
  I: 3x + 5y = 59; II: x = y + 1
  Einsetzen: 3(y + 1) + 5y = 59 → 8y = 56 → y = 7, x = 8
  Antwort: 8 Dreibettzimmer und 7 Fünfbettzimmer.
- **1.09** Fahrräder und Pkws: 72 Fahrzeuge, 232 Räder.
  I: x + y = 72; II: 2x + 4y = 232
  Ergebnis: 28 Fahrräder, 44 Pkws.
- **1.13** Ein Bibliothekar bestellt 60 Romane und 40 Chroniken um 780 €. Jeder Roman wird um 1 € billiger, jede Chronik um 2 €; jetzt bekommt er 70 Romane und 50 Chroniken um denselben Betrag.
  I: 60x + 40y = 780
  II: 70(x − 1) + 50(y − 2) = 780 → 70x + 50y = 950
  Ergebnis: x = 5, y = 12 → verbilligte Chronik: 12 − 2 = 10 €.
- **1.15** Für eine Bowle braucht man halb so viel Sekt wie Fruchtsaft. Zusammen sind sie ¾ der Bowle (z Liter).
  I: x = y/2; II: x + y = ¾·z
  Ergebnis: x = z/4 Liter Sekt, y = z/2 Liter Fruchtsaft.
- **1.16** (Cartoon) Ein Radler und zwei Sackerl Erdnüsse kosten 12 €; 6 Radler und 7 Sackerl kosten 52,50 €.
  I: x + 2y = 12; II: 6x + 7y = 52,50
  Ergebnis: Radler 4,20 €, Erdnüsse 3,90 €.
- **1.17** Jugendunterkunft mit 184 Betten in Zwei- und Dreibettzimmern, halb so viele Zweibettzimmer wie Dreibettzimmer.
  I: x = y/2; II: 2x + 3y = 184
  Ergebnis: 23 Zweibettzimmer, 46 Dreibettzimmer.
- **1.18** 60 Schafe und Lämmer. Ein Lamm frisst 1 kg Gras am Tag, ein Schaf doppelt so viel; insgesamt 75 kg.
  I: x + y = 60; II: 2x + y = 75
  Ergebnis: 15 Schafe, 45 Lämmer. b) Schafe fressen 30 kg, Lämmer 45 kg.
- **1.83** (Theater in den USA) 2 Erwachsene + 2 Kinder: 18 Dollar; 1 Erwachsener + 3 Kinder: 16,50 Dollar.
  I: 2a + 2c = 18; II: a + 3c = 16,50
  Ergebnis: Erwachsener 5,25, Kind 3,75 → 3 Erwachsene + 3 Kinder kosten 27 Dollar („27 dollars, please").
- **1.82** (lineare Kostenfunktion K(x) = k·x + F) 20 Stück kosten 70.000 €, 80 Stück kosten 130.000 €.
  I: 70 000 = 20k + F; II: 130 000 = 80k + F
  II − I: 60 000 = 60k → k = 1 000, F = 50 000
  Antwort: Fixkosten 50.000 €, Kosten pro Stück 1.000 €.
- **1.74** Ali nimmt zwei Kredite über insgesamt 20.000 € zu 3,5 % und 4 % auf; Zinsen im 1. Jahr: 725 €.
  I: x + y = 20 000; II: 0,035x + 0,04y = 725
  Ergebnis: Kredit 1: 15.000 €, Kredit 2: 5.000 €.

### Lösungsverfahren: Gleichsetzungsverfahren, Einsetzungsverfahren, Additionsverfahren

[DEFINITION] Es gibt drei Rechenverfahren und ein grafisches Verfahren. Alle liefern dieselbe Lösung.
- **Gleichsetzungsverfahren (Komparationsverfahren):** Dieselbe Variable wird aus beiden Gleichungen explizit ausgedrückt. Die beiden Ausdrücke werden gleichgesetzt.
- **Einsetzungsverfahren (Substitutionsverfahren):** Eine Variable wird aus einer Gleichung ausgedrückt und in die zweite Gleichung eingesetzt.
- **Additionsverfahren (Gaußsches Eliminationsverfahren):** Die Gleichungen werden mit geeigneten Faktoren multipliziert und dann addiert bzw. subtrahiert, sodass eine Variable wegfällt.
- **Grafisches Lösen:** Beide Gleichungen in die Form y = k·x + d bringen, beide Geraden zeichnen, Schnittpunkt S(x | y) ablesen.

[TIP] Welches Verfahren ist am schnellsten? (Hinweise im Buch, Aufgabe 1.80)
- Gleichsetzungsverfahren: wenn beide Gleichungen schon „y = …" (oder „x = …") lauten.
- Einsetzungsverfahren: wenn eine Variable den Koeffizienten 1 hat.
- Additionsverfahren: wenn eine Variable in beiden Gleichungen denselben (oder den entgegengesetzten) Koeffizienten hat oder man ihn leicht durch Multiplizieren erreicht.

**Beispiel / Übung – Musterbeispiel 1.10 (Schafe und Hühner), alle drei Verfahren:** Am Bauernhof gibt es Schafe und Hühner: 40 Augen und 64 Beine.
- x … Anzahl der Schafe, y … Anzahl der Hühner
- I: 2x + 2y = 40 (jedes Tier hat 2 Augen)
- II: 4x + 2y = 64 (Schafe 4 Beine, Hühner 2)

Gleichsetzungsverfahren:
- I: y = 20 − x
- II: y = (64 − 4x) : 2 = 32 − 2x
- Gleichsetzen: 20 − x = 32 − 2x → x = 12
- y = 20 − 12 = 8

Einsetzungsverfahren:
- Aus I: y = 20 − x
- In II: 4x + 2·(20 − x) = 64
- 4x + 40 − 2x = 64 → 2x = 24 → x = 12, dann y = 8

Additionsverfahren:
- I · (−1): −2x − 2y = −40
- II: 4x + 2y = 64
- Addieren: 2x = 24 → x = 12, dann y = 8

Antwort: Am Bauernhof leben 12 Schafe und 8 Hühner.

**Beispiel / Übung – Lesson 4, Aufgabe 1 (Mitschrift): 3x + 2y = 16, x − y = 2**
- Rechnen (Einsetzungsverfahren): aus II folgt x = y + 2
- 3(y + 2) + 2y = 16 → 5y + 6 = 16 → y = 2, x = 4
- Probe: 3·4 + 2·2 = 16 ✓ und 4 − 2 = 2 ✓
- Zeichnen: I: y = 8 − 1,5x, Punkte (0 | 8) und (2 | 5). II: y = x − 2, Punkte (0 | −2) und (2 | 0).
- Die Geraden schneiden einander in S(4 | 2).

**Beispiel / Übung – Lesson 4, Aufgabe 4 (Mitschrift): 3x + 4y = 18, 5x − 2y = 4**
- Rechnen (Eliminationsverfahren): II · 2 → 10x − 4y = 8
- I dazu addieren: 13x = 26 → x = 2
- In II: 10 − 2y = 4 → y = 3
- Probe: 3·2 + 4·3 = 18 ✓ und 5·2 − 2·3 = 4 ✓
- Zeichnen: I: y = 4,5 − 0,75x, Punkte (0 | 4,5) und (6 | 0). II: y = 2,5x − 2, Punkte (0 | −2) und (2 | 3).
- Die Geraden schneiden einander in S(2 | 3).

[DIAGRAM SUGGESTION: zwei kleine Koordinatensysteme nebeneinander. Links: Geraden y = 8 − 1,5x und y = x − 2 mit Schnittpunkt S(4 | 2). Rechts: Geraden y = 4,5 − 0,75x und y = 2,5x − 2 mit Schnittpunkt S(2 | 3). Auf jeder Geraden die zwei verwendeten Punkte markieren.]

[TIP] Für die Zeichnung reichen zwei Punkte pro Gerade. Nimm x = 0 und ein x, bei dem y ganzzahlig wird. Lineal verwenden. Geraden mit I und II beschriften, Schnittpunkt S eintragen.

**Übungsaufgaben – Aufgabe 1.11 (rechnen und zeichnen), überprüft:**
- a) I: 2x + y = 12, II: 5x + y = 18. I − II: −3x = −6 → x = 2, y = 8. Lösung (2 | 8). (In der Stunde gelöst, Lesson 1.)
- b) I: 6x − 12y = 24, II: 4x + 8y = 4. I − 1,5·II: −24y = 18 → y = −0,75, x = 2,5. Lösung (2,5 | −0,75).
- c) I: 9y − 7x + 5 = 0, II: 10x − 18y = −10. Umformen: I: −7x + 9y = −5, II : 2: 5x − 9y = −5. Addieren: −2x = −10 → x = 5, y = 10/3 ≈ 3,33. Lösung (5 | 3,3̄).
- d) I: −6x + 5y = −6, II: 14x − 10y = 34. II : 2: 7x − 5y = 17. Addieren: x = 11, y = 12. Lösung (11 | 12).
- e) I: x − 3y − 7/2 = 0, II: x − 18y = 20. I: x − 3y = 3,5. I − II: 15y = −16,5 → y = −1,1, x = 0,2. Lösung (0,2 | −1,1).
- f) I: 8x/6 + 5y = 2/3, II: 2x + 20y/3 = 4. Lösung (14 | −3,6).
- g) I: x = 1 + y, II: x = 5y/3 − 2. Gleichsetzen: 1 + y = 5y/3 − 2 → y = 4,5, x = 5,5. Lösung (5,5 | 4,5).
- h) I: −x/5 − y/4 = −6/40, II: x/5 − 2y/4 = −3/10. Addieren: −3y/4 = −9/20 → y = 0,6, x = 0. Lösung (0 | 0,6).
- i) I: 8x + 14y = 40, II: x + 9y = 39/2. Lösung (1,5 | 2).
- j) I: −0,7x = 5 − 3y, II: y = 5 − 0,6x. Einsetzen: −0,7x = 5 − 3(5 − 0,6x) = −10 + 1,8x → −2,5x = −10 → x = 4, y = 2,6. Lösung (4 | 2,6).
- k) I: −2x − 3y = −86, II: −x = −y − 13. Lösung (25 | 12).
- l) I: (14x + 8y)/5 = (10x + 2)/2, II: (5x + 1)/3 = (3y + 10)/8. Lösung (1 | 2).

**Aufgabe 1.12 (zuerst Brüche/Klammern auflösen), überprüft:**
- a) I: (x − 3)/2 = y + 1, II: (2x − 5)/3 − 10y = 6 → (4 | −0,5)
- b) I: (−3 + y)(2 + x) = (4 + y)(−3 + x), II: (x + 9)(−6 + y) = (y − 5)(x + 4) → (20/3 | 122/15) ≈ (6,67 | 8,13)
- c) → (3 | −2)
- d) I: 3/2 + (4x − 6)/12 = −(3y − 3x − 5)/4 + y, II: −2/12 = y/3 + x/2 → (−3 | 4)

**Aufgabe 1.14 (Parameter a):** a) I: 2x − 4y = 4a, II: −2x + 5y = 5a. I + II: y = 9a, dann x = 20a. Lösung (20a | 9a). c) I: ax + y = 0, II: x − ay = 0. I − a·II: y(1 + a²) = 0 → y = 0, x = 0. Lösung (0 | 0).

**Aufgabe 1.32 (Fehler finden):**
- a) Verfahren: Einsetzungsverfahren. Aus II: 4x + 2y = 40 folgt x = 10 − 0,5y ✓. Fehler: 5·(10 − 0,5y) ergibt 50 − 2,5y, nicht 50 − 0,5y. Richtig: 50 − 2,5y + y = 13 → y = 74/3, x = −7/3.
- b) Verfahren: Additionsverfahren. Fehler: Es wurde subtrahiert statt addiert. Richtig: I + II ergibt 8x = 48 → x = 6, y = −2.
- c) Verfahren: Additionsverfahren. 67y = 201 → y = 3 stimmt. Fehler: x = −2. Richtig: 6x + 15 = 27 → x = 2.

**Aufgabe 1.78 (Umformung überprüfen):** I: (3x + 2)/5 = (5y + 4)/6, II: (5y − 2x)/4 = (5x − 2y)/11.
- I · 30: 18x − 25y = 8 stimmt. Danach · 5 ergibt 90x − 125y = **40** (nicht 8).
- II · 44: 11(5y − 2x) = 4(5x − 2y) → 55y − 22x = 20x − 8y → **−42x + 63y = 0** (nicht −20x + 55y = 14).
- Richtige Lösung: (6 | 4). Probe: (18 + 2)/5 = 4 = (20 + 4)/6 ✓.

**Aufgabe 1.70 (gemischt, überprüft):** a) (5 | −3) b) (2 | 7) c) (1 | 2) d) (−1 | 0) e) (2 | −3) f) (3 | −2) g) (2/3 | 3/4) h) (2,5 | −0,75) i) (1 | 2) j) (26 | 4) k) falsche Aussage → parallele Geraden, keine Lösung l) (2,5 | 0,6).

**Aufgabe 1.72:** Gerade durch A(2 | 1) und B(6 | 7): 1 = 2k + d, 7 = 6k + d → k = 1,5, d = −2 → f(x) = 1,5x − 2. Durch C(2 | 0), D(6 | −6): f(x) = −1,5x + 3.

**Aufgabe 1.69:** I: −3x − 2y = −4 → y = −1,5x + 2. II: −y + 2x = 1 → y = 2x − 1. Abbildung 1 passt: eine Gerade fällt von (0 | 2), eine steigt von (0 | −1); Schnittpunkt etwa (0,86 | 0,71).

**Aufgabe 1.80 (Verfahren wählen):** a) I: 8x + 13y = 31, II: −2x − 7y = 12 → Additionsverfahren (II · 4, dann addieren: x fällt weg). b) y = −5 + 4x, y = 5x + 20 → Gleichsetzungsverfahren (beide schon „y = …"). c) 2x − 4,5y = 1,5, −4x − 4y = 12 → Additionsverfahren (I · 2, addieren). d) 9x − 8y = 16, −9x − 7y = 14 → Additionsverfahren (direkt addieren).

### Lösungsfälle: genau eine Lösung, keine Lösung, unendlich viele Lösungen

[DEFINITION] Ein lineares Gleichungssystem in zwei Variablen hat entweder
- **genau eine Lösung:** Die Geraden schneiden einander in einem Punkt S. Verschiedene Steigungen.
- **keine Lösung:** Die Geraden sind **parallel**. Gleiche Steigung, verschiedener y-Achsenabschnitt d. Beim Rechnen entsteht eine **falsche Aussage** wie 0 = −10. Lösungsmenge L = { }.
- **unendlich viele Lösungen:** Die Geraden sind **identisch**. Gleiche Steigung und gleiches d. Beim Rechnen entsteht eine **wahre Aussage** wie 0 = 0. Jeder Punkt der Geraden ist eine Lösung.

[TIP] Schnell prüfen ohne zu lösen: beide Gleichungen in y = k·x + d umformen. Verschiedenes k → eine Lösung. Gleiches k, verschiedenes d → keine. Gleiches k und gleiches d → unendlich viele. Oder: Ist nur die linke Seite ein Vielfaches der anderen Gleichung → keine Lösung; sind beide Seiten Vielfache → unendlich viele.

**Beispiel / Übung – Musterbeispiel 1.19 (genau eine Lösung):** I: x + y = 20, II: 2x + y = 32.
- I · (−2): −2x − 2y = −40
- II addieren: −y = −8 → y = 8, x = 12
- Grafisch: I: y = −x + 20, II: y = −2x + 32 → Schnittpunkt S(12 | 8).

**Beispiel / Übung – Musterbeispiel 1.20 (keine Lösung):** I: 2x + y = 10, II: 4x + 2y = 10.
- I · (−2): −4x − 2y = −20
- II addieren: 0 = −10 → falsche Aussage
- Grafisch: I: y = −2x + 10, II: y = −2x + 5 → gleiche Steigung, verschiedenes d → parallel.

**Beispiel / Übung – Musterbeispiel 1.21 (unendlich viele Lösungen):** I: x + y = 20, II: 2x + 2y = 40.
- I · (−2): −2x − 2y = −40
- II addieren: 0 = 0 → wahre Aussage
- Grafisch: beide sind y = −x + 20 → identische Geraden.

[DIAGRAM SUGGESTION: drei Koordinatensysteme nebeneinander. 1) Geraden y = −x + 20 und y = −2x + 32 mit Schnittpunkt S(12 | 8), Beschriftung „genau eine Lösung". 2) parallele Geraden y = −2x + 10 und y = −2x + 5, Beschriftung „keine Lösung". 3) eine Gerade y = −x + 20 mit „I = II", Beschriftung „unendlich viele Lösungen".]

**Übungsaufgaben (Buch S. 13 und 20–22), überprüft:**
- **1.22** System mit der einzigen Lösung (5 | 1): z. B. 2x + 5y = 15 und 3x + 2y = 17. Für (2 | 3): 7x + 2y = 20 und 9x + 15y = 63. Für (0 | 4): 100x + 36y = 144 und −45y = −180. Für (−1 | 3): 51x + 24y = 21 und 16x − 42y = −142. (Viele Antworten möglich: Koeffizienten frei wählen, rechte Seite ausrechnen.)
- **1.23** Warum keine Lösung? a) I: 2x + 4y = 9/2, II: y = 2 − x/2 → II · 4 und umgeformt: 2x + 4y = 8. Gleiche linke Seite, andere rechte Seite → falsche Aussage → parallel. b) I: 2x + 3y = 6, II: −6x − 9y = −18: II ist I · (−3) → die Geraden sind identisch, es gibt also unendlich viele Lösungen (so steht es auch im Lösungsteil).
- **1.24** So ergänzen, dass es unendlich viele Lösungen gibt (Gleichungen müssen äquivalent sein): a) 3x + 5y = 8 (Hälfte von 6x + 10y = 16). b) 3x − y = 7 und 12x − 4y = 28. c) 25x + 30y = 15 und 5x + 6y = 3. d) 3,5x + 5,5y = 54 (Hälfte von 7x + 11y = 108).
- **1.25** I: 3y + 2ax = 4, II: 3ax − 2y = 3. a) Genau eine Lösung für jedes a ≠ 0, z. B. a = 6: Lösung (17/78 | 6/13). b) Keine Lösung für a = 0: dann widersprechen 3y = 4 und −2y = 3 einander.
- **1.26** Zu 3x − 5y = 32: a) einzige Lösung (4 | −4): z. B. 5x + 6y = −4 (Probe: 20 − 24 = −4 ✓). b) keine Lösung: z. B. 3x − 5y = 48 (gleiche linke Seite, andere rechte Seite).
- **1.27** I: x − y = −1, II: −3x + 3y = 3. II ist I · (−3) → unendlich viele Lösungen auf der Geraden y = x + 1. Lösungen: (0 | 1), (−1 | 0), (5 | 6), (−8 | −7). Keine Lösungen: (0 | −1), (2 | 2). Zwei weitere: (2 | 3), (4 | 5).
- **1.28** I: x + ay = 1, II: bx + 2y = 4 mit Lösung (5 | −5): 5 − 5a = 1 → a = 4/5; 5b − 10 = 4 → b = 14/5.
- **1.30** g: x/2 + y/2 = 1 (also y = −x + 2), h: ax + 2y = b. g = h: a = 2, b = 4. g ∥ h: a = 2, b ≠ 4 (z. B. b = 2). g und h schneiden einander: a ≠ 2 (z. B. a = 5, b = 6).
- **1.31** a) I: 2y − x = 4, II: 2y − x = 2 → parallel, L = { }. b) I: 2,5x + 2,5y = 5, II: x + y = 2 → identisch, L = {(x | y) | y = −x + 2}.
- **1.33** I: y = ax + b, II: y = cx + d. Keine Lösung: a = c und b ≠ d. Eine Lösung: a ≠ c. Unendlich viele: a = c und b = d.
- **1.29** Aus vorgegebenen Gleichungen Paare bilden. Eine Lösung: 5x − 2 = y und y = −5x + 2; x − y − 5 = 0 und y = −2x − 5. Keine Lösung: 4x − 2y − 10 = 0 und 2x − y = 0; 5y − 2 = x und y = x/5 + 3. Unendlich viele: y = x/2 + 5 und 2y = x + 10; 2x + 4y − 20 = 0 und y = −x/2 + 5.

### Modellierung mit linearen Gleichungssystemen: Mischungsaufgaben, Leistungsaufgaben, Bewegungsaufgaben

#### Mischungsaufgaben

[DEFINITION] Bei einer Mischung addiert sich die **Menge des Reinstoffs**: Menge₁ · Prozentsatz₁ + Menge₂ · Prozentsatz₂ = Gesamtmenge · Prozentsatz der Mischung. Bei Preisen: kg₁ · Preis₁ + kg₂ · Preis₂ = Gesamt-kg · Mischungspreis.

[TIP] Mach eine Tabelle mit drei Spalten (Stoff 1, Stoff 2, Mischung) und den Zeilen „Prozentgehalt", „Menge", „Reinstoff". Die letzte Zeile liefert die Gleichung. Prozente als Dezimalzahl schreiben (40 % = 0,40 = 40/100).

**Beispiel / Übung – Musterbeispiel 1.34 (Fruchtsaft):** Laura mischt 15 L und 30 L zweier Säfte und erhält 40 % Fruchtgehalt. Mit 30 L von Saft 1 und 15 L von Saft 2 erhält sie 30 %.
- x … Prozentgehalt von Fruchtsaft 1, y … von Fruchtsaft 2

| | Fruchtsaft 1 | Fruchtsaft 2 | Mischung |
|---|---|---|---|
| Fruchtgehalt | x % | y % | 40 % |
| Saftmenge (L) | 15 | 30 | 45 |
| Fruchtmenge (L) | x/100 · 15 | y/100 · 30 | 40/100 · 45 |

- I: x/100 · 15 + y/100 · 30 = 40/100 · 45 → 15x + 30y = 1800
- II: x/100 · 30 + y/100 · 15 = 30/100 · 45 → 30x + 15y = 1350
- Lösen: x = 20, y = 50
- Antwort: Fruchtsaft 1 enthält 20 % Frucht, Fruchtsaft 2 50 %.

**Übungsaufgaben (Buch S. 15 und 21):**
- **1.36** Teemischung: Lindenblütentee 6,40 €/kg, Kamillentee 5,20 €/kg; 6 kg Mischung zu 60 Cent pro 100 g (also 36 € für 6 kg).
  I: x + y = 6; II: 6,40x + 5,20y = 36
  Einsetzungsverfahren: x = 6 − y → 38,4 − 6,40y + 5,20y = 36 → −1,20y = −2,4 → y = 2, x = 4
  Antwort: 4 kg Lindenblütentee und 2 kg Kamillentee.
- **1.37** 80%ige Essigessenz + Wasser → 5%iger Essig. Für die gleiche Menge 4%igen Essig nimmt man 0,025 dm³ weniger Essenz.
  x … Essenz (L), y … Essigmenge (L)
  I: 0,8x = 0,05y; II: 0,8(x − 0,025) = 0,04y
  Ergebnis: x = 0,125, y = 2 → a) 0,125 L Essenz. b) Wasser: 2 − 0,125 = 1,875 L.
- **1.38** 40 dL Karottensaft (20 mg Vitamin C/100 mL) + 60 dL Apfelsaft (50 mg/100 mL): 800 mg + 3000 mg = 3800 mg in 10 L → 38 mg/100 mL.
- **1.39** Aperol Veneziano: 0,1 L Aperol + 0,15 L Prosecco → 10,7 %; 0,15 L Aperol + 0,1 L Prosecco → 10,8 %.
  I: 0,1x + 0,15y = 0,25 · 10,7; II: 0,15x + 0,1y = 0,25 · 10,8
  Ergebnis: Aperol 11 Vol.-%, Prosecco 10,5 Vol.-%.
- **1.40** Roggenmehl 0,68 €/kg, Weizenmehl 0,60 €/kg; Mischung 0,65 €/kg. Mit 60 kg mehr Weizen und 60 kg weniger Roggen: 0,62 €/kg.
  I: 0,68x + 0,60y = 0,65(x + y); II: 0,68(x − 60) + 0,60(y + 60) = 0,62(x + y)
  Ergebnis: 100 kg Roggenmehl, 60 kg Weizenmehl.
- **1.43** Rohmilch 3,8 % Fett; Süßrahm 29 %, Magermilch 0,5 %; 5,7 t Rohmilch. Richtig sind die Systeme **2** (x + y = 5700 in kg; x/200 + 29y/100 = 216,6) und **4** (x + y = 5,7 in t; 0,005x + 0,29y = 0,2166). System 1 mischt Tonnen und kg; System 3 verwendet x − y. (Lösung: 5040 kg Magermilch, 660 kg Süßrahm.)
- **1.44** Kaffee: 7 kg Arabica + 9 kg Robusta → 10,25 €/kg; 9 kg Arabica + 7 kg Robusta → 9,75 €/kg.
  I: 7x + 9y = 16 · 10,25 = 164; II: 9x + 7y = 16 · 9,75 = 156
  Ergebnis: Arabica 8 €/kg, Robusta 12 €/kg.
- **1.45** 15 L 95-Oktan + 5 L 98-Oktan: 29,50 €; 5 L + 15 L: um 100 Cent mehr (30,50 €). Richtig ist System **4** (15x + 5y = 29,50; 5x + 15y = 30,50). Lösung: 1,45 € bzw. 1,55 € pro Liter.
- **1.75** Salzlösungen: 6 dm³ A + 2 dm³ B → 56,25 %; 4 dm³ A + 12 dm³ B → 68,75 %.
  a) Fragestellung: Welchen Salzgehalt haben die Lösungen A und B?
  b) I: 6x + 2y = 8 · 0,5625; II: 4x + 12y = 16 · 0,6875 (x, y als Dezimalzahlen)
  Lösung: x = 0,5, y = 0,75 → A hat 50 %, B hat 75 % Salz.
  c) I: 12x + 4y = 16 · 0,5625, II: 8x + 24y = 32 · 0,6875: „Mischt man 12 dm³ von Lösung 1 und 4 dm³ von Lösung 2, erhält man 56,25 %; mit 8 dm³ und 24 dm³ erhält man 68,75 %." Gleiche Lösung (0,5 | 0,75).
  d) Als Geraden: y = −3x + 2,25 und y = −x/3 + 0,92 → Grafik (1), Schnittpunkt (0,5 | 0,75).

#### Leistungsaufgaben

[DEFINITION] Arbeit = Leistung · Zeit. Typisch: Rohre füllen oder leeren ein Becken, Maschinen arbeiten zusammen. Laufen zwei Rohre, addieren sich die Mengen: Leistung₁ · Zeit₁ + Leistung₂ · Zeit₂ = Gesamtmenge. Leert ein Rohr den ganzen Behälter in t Stunden, schafft es pro Stunde 1/t.

[TIP] Eine Zeiteinheit (Minuten **oder** Stunden) und eine Volumseinheit verwenden (1 m³ = 1000 L = 10 hL).

**Beispiel / Übung – Musterbeispiel 1.35 (Schwimmbecken):** Ein Becken fasst 984 m³. Rohr 1 offen 24 min und Rohr 2 offen 30 min → leer. Rohr 1 offen 18 min und Rohr 2 offen 20 min → es bleiben 2960 hL.
- x … Durchflussrate von Rohr 1 (L/min), y … von Rohr 2 (L/min)
- 984 m³ = 984 000 L; 2960 hL = 296 000 L
- I: 24x + 30y = 984 000, durch (−3): −8x − 10y = −328 000
- II: 18x + 20y = 984 000 − 296 000 = 688 000, durch 2: 9x + 10y = 344 000
- Addieren: x = 16 000, dann y = 20 000
- Antwort: Rohr 1: 16 000 L/min = 160 hL/min; Rohr 2: 20 000 L/min = 200 hL/min.

**Übungsaufgaben:**
- **1.41** Silo mit zwei Rohren: 4 h Rohr 1 + 3 h Rohr 2 leeren 3/5; für den Rest braucht man noch 3 h Rohr 1 + 1,5 h Rohr 2.
  x, y … Anteil des Silos pro Stunde
  I: 4x + 3y = 3/5; II: 3x + 1,5y = 2/5
  Ergebnis: x = 1/10, y = 1/15 → Rohr 1 allein 10 h, Rohr 2 allein 15 h; pro Stunde 1/10 bzw. 1/15 des Inhalts.
- **1.42** Badewanne 2,4 hL = 240 L. Warm- und Kaltwasser zusammen 0,2 h = 12 min füllen sie. Ebenso: 1/6 h = 10 min beide zusammen und dann Kaltwasser allein 1/12 h = 5 min.
  I: 12(x + y) = 240; II: 10(x + y) + 5y = 240
  Ergebnis: Warmwasser 12 L/min, Kaltwasser 8 L/min. b) Füllzeit nur mit Kaltwasser: t = 240 L : 8 L/min = 30 min.
- **1.81** Pool 18 m × 5 m × 2 m; A 2 h und B 90 min offen → Wasserspiegel sinkt 130 cm (117 m³ = 117 000 L); A 1,5 h und B 2 h → 120 cm (108 000 L).
  I: 120x + 90y = 117 000; II: 90x + 120y = 108 000
  Ergebnis: A ≈ 685,71 L/min, B ≈ 385,71 L/min. Ganzer Pool (180 000 L) nur mit A: 180 000 : 685,71 ≈ 262,5 min ≈ 4 h 22 min.

#### Bewegungsaufgaben

[DEFINITION] Weg = Geschwindigkeit · Zeit, **s = v · t**. Einheiten: s in km, m; t in h, min, s; v in km/h, m/s. 1 m/s = 3,6 km/h.
- **Gegenverkehr (aufeinander zu):** Die beiden Wege ergeben zusammen die Gesamtstrecke: v₁·t + v₂·t = s.
- **Einholen:** Beide legen denselben Weg zurück; wer später startet, hat weniger Zeit: v₁·t₁ = v₂·t₂ mit t₁ = t₂ + Verspätung.
- **Mit / gegen Strömung oder Wind:** stromabwärts v + w, stromaufwärts v − w (v Eigengeschwindigkeit, w Fließ- bzw. Windgeschwindigkeit).

[TIP] Minuten vor dem Rechnen mit km/h in Stunden umrechnen: 30 min = 0,5 h, 15 min = 0,25 h, 90 min = 1,5 h. Eine Tabelle „Geschwindigkeit | Zeit | Weg" pro Person hilft.

**Beispiel / Übung – Musterbeispiel 1.46 (Wanderer im Gegenverkehr):** Der Saalachtaler Höhenweg ist 13,1 km lang. Zwei Wanderer starten gleichzeitig an beiden Enden. Der zweite ist um ein Viertel schneller. Sie treffen einander nach 90 Minuten.
- v₁, v₂ … Geschwindigkeiten in km/h
- I: v₂ = 5/4 · v₁
- Beim Treffpunkt sind beide gleich weit vom Biberg entfernt: II: 13,1 − 1,5·v₁ = 1,5·v₂
- I einsetzen: 13,1 − 1,5v₁ = 1,875v₁ → 3,375v₁ = 13,1 → v₁ ≈ 3,88, v₂ ≈ 4,85
- a) Wanderer 1: 3,88 km/h, Wanderer 2: 4,85 km/h. b) Treffpunkt: s = 4,85 · 1,5 ≈ 7,28 km von der Bergstation Biberg entfernt.

**Beispiel / Übung – Musterbeispiel 1.47 (Einholen):** Dajana fährt um 9 Uhr mit dem Fahrrad mit 18 km/h los. 30 Minuten später folgt Jenny mit dem Motorrad mit 50 km/h.

| | Geschw. (km/h) | Zeit (h) | Weg (km) |
|---|---|---|---|
| Dajana | 18 | t₁ | 18·t₁ |
| Jenny | 50 | t₂ | 50·t₂ |

- I: 18·t₁ = 50·t₂ (gleicher Weg)
- II: t₁ = t₂ + 0,5 (Dajana ist eine halbe Stunde länger unterwegs)
- Einsetzen: 18(t₂ + 0,5) = 50t₂ → 9 = 32t₂ → t₂ = 0,28125 h ≈ 16,9 min
- Antwort: Jenny holt Dajana nach knapp 17 Minuten ein, also etwa um 9:47 Uhr.

[DIAGRAM SUGGESTION: Zahlenstrahl (Weg) zu 1.46: Start Asitz links, Biberg rechts, 13,1 km. Pfeil von links mit „v₁ · 1,5", Pfeil von rechts mit „v₂ · 1,5", Treffpunkt S 7,28 km vom Biberg entfernt markiert.]

**Übungsaufgaben (Buch S. 17 und 21–22), überprüft:**
- **1.48** 70 km, Fenja 35 km/h, Cousin 25 km/h im Gegenverkehr: 35t + 25t = 70 → t = 7/6 h. Entfernung von Saalfelden: 25 · 7/6 ≈ 29,167 km.
- **1.49** Bus fährt um 8:00 mit 80 km/h; Bruder startet 1 h später mit 110 km/h. 80t = 110(t − 1) → t = 11/3 h. a) Er holt den Bus 3 h 40 min nach 8:00 ein, um 11:40 Uhr. b) 80 · 11/3 ≈ 293,3 km von Salzburg entfernt.
- **1.50** 22,5 km Abstand. Karoline startet 9:00, Milan 9:15, Treffen um 11:38. Bei gleichzeitigem Start Treffen nach 2,5 h.
  I: (158/60)·x + (143/60)·y = 22,5; II: 2,5(x + y) = 22,5
  Ergebnis: Karoline 4,2 km/h, Milan 4,8 km/h.
- **1.51** Schwimmer gegen den Strom 3 km/h, mit dem Strom 11,1 km/h. v − w = 3, v + w = 11,1 → Strömung w = 4,05 km/h.
- **1.52** Linz–Wien 300 km: stromabwärts 11 h, stromaufwärts 15 h. v + w = 300/11 ≈ 27,27; v − w = 20. a) Donau 3,64 km/h, b) Dampfer 23,64 km/h, c) stromabwärts ≈ 27,27 km/h (im Buch 27,28 aus gerundeten Werten). Sara kann nicht mit 27 km/h mitlaufen.
- **1.53** Boot: (130 + x)·5 min = (130 − x)·8 min (gleicher Weg y). 650 + 5x = 1040 − 8x → 13x = 390 → x = 30 km/h.
- **1.54** Rolltreppe 10 m: abwärts gehend 7 s, aufwärts 25 s. (p + e)·7 = 10, (p − e)·25 = 10 → e = 18/35 m/s ≈ 1,85 km/h.
- **1.55** Schiff stromabwärts 23 km/h, stromaufwärts 9 km/h: Eigengeschwindigkeit 16 km/h, Fließgeschwindigkeit 7 km/h.
- **1.56** Motorsegler 150 km: Rückenwind 1 h 15 min (v + w = 120), Gegenwind 1 h 40 min (v − w = 90) → Segler 105 km/h, Wind 15 km/h.
- **1.57** A und B 375 km entfernt. Im Gegenverkehr Treffen nach 2,5 h; in gleicher Richtung holt das Auto den Lkw nach 12,5 h ein. 2,5(a + l) = 375, 12,5(a − l) = 375 → Auto 90 km/h, Lkw 60 km/h. b) Treffpunkt 2,5 · 90 = 225 km von A.
- **1.58** A–B 100 km; Pkw ab A um 9:00 mit 80 km/h, Motorrad ab B um 9:30 mit 120 km/h. 80t + 120(t − 0,5) = 100 → t = 0,8 h → 64 km von A.
- **1.76** Cessna 302 km/h startet 13:30; Concorde 2172 km/h startet 180 min später. 302t = 2172(t − 3) → t ≈ 3,48 h. Die Concorde holt die Cessna etwa 29 min nach ihrem Start ein, um ca. 16:59 Uhr.
- **1.84** Du läufst 0,2 km/min, das Pferd 0,5 km/min und startet 6 min später. 0,2t = 0,5(t − 6) → t = 10 min. Du kommst 2 km weit und wirst nach 10 Minuten eingeholt.

### Matrizen: Definitionen, Elemente, Format/Größe, Vektoren, transponierte Matrix

[DEFINITION] Eine **Matrix** (Mehrzahl **Matrizen**) ist eine rechteckige Anordnung von Zahlen.
- **Elemente (Komponenten):** die einzelnen Einträge. a₁₂ ist das Element in **Zeile 1, Spalte 2**. Immer: zuerst Zeilen, später Spalten.
- **Format (Größe):** Eine Matrix mit m Zeilen und n Spalten heißt **m×n-Matrix**. Eine 1×1-Matrix kann man als Zahl auffassen.
- **Quadratische Matrix:** gleich viele Zeilen und Spalten.
- **Vektoren:** Matrizen mit nur einer Zeile (**Zeilenvektor**) oder nur einer Spalte (**Spaltenvektor**).
- **Transponierte Matrix Aᵀ:** Zeilen und Spalten vertauschen. Zeile 1 von A wird Spalte 1 von Aᵀ. Aus einer m×n-Matrix wird eine n×m-Matrix.
- Matrizen bezeichnet man mit fetten Großbuchstaben (A, B), Vektoren mit fetten Kleinbuchstaben (a, b) oder mit Pfeil.

**Beispiel / Übung – Buch S. 30:** A = [2 5 3; 0 6 9] ist eine 2×3-Matrix.
- a₁₂ = 5, a₂₁ = 0
- Zeilenvektoren: (2 5 3) und (0 6 9)
- Spaltenvektoren: (2, 0)ᵀ, (5, 6)ᵀ, (3, 9)ᵀ
- Aᵀ = [2 0; 5 6; 3 9] (3×2)

[DIAGRAM SUGGESTION: allgemeine Matrix A mit den Elementen a₁₁ … a_mn. Geschwungene Klammern über den Spalten („1. Spalte", „2. Spalte", „n-te Spalte") und neben den Zeilen („1. Zeile" … „m-te Zeile"). a₁₂ hervorheben mit dem Hinweis „Zeile 1, Spalte 2".]

[TIP] Typische Frage: „Gib das Format, a₁₂ und a₃₁, alle Zeilen- und Spaltenvektoren und Aᵀ an." Gibt es die Zeile oder Spalte nicht, schreib „a₃₁ existiert nicht".

**Übung – Aufgabe 2.02 (überprüft):**
- a) A = [3 5; 7 0; −2 1]: Format 3×2; a₁₂ = 5, a₃₁ = −2; Zeilen (3 5), (7 0), (−2 1); Spalten (3, 7, −2)ᵀ, (5, 0, 1)ᵀ; Aᵀ = [3 7 −2; 5 0 1].
- b) A = [2; 4; 3] (Spaltenvektor): Format 3×1; a₁₂ existiert nicht, a₃₁ = 3; Zeilen (2), (4), (3); eine Spalte (2, 4, 3)ᵀ; Aᵀ = (2 4 3).
- c) A = [1 7 −1 3; 0 0 1 5; 6 0 0 1]: Format 3×4; a₁₂ = 7, a₃₁ = 6; Zeilen (1 7 −1 3), (0 0 1 5), (6 0 0 1); Spalten (1, 0, 6)ᵀ, (7, 0, 0)ᵀ, (−1, 1, 0)ᵀ, (3, 5, 1)ᵀ; Aᵀ = [1 0 6; 7 0 0; −1 1 0; 3 5 1].
- d) A = (0 6 9) (Zeilenvektor): Format 1×3; a₁₂ = 6, a₃₁ existiert nicht; Aᵀ = [0; 6; 9].

### Addition und Subtraktion von Matrizen (mit Skalarmultiplikation)

[DEFINITION] Zwei Matrizen **gleichen Formats** m×n werden **komponentenweise** (Element für Element) addiert bzw. subtrahiert: (A ± B)ᵢⱼ = aᵢⱼ ± bᵢⱼ. Das Ergebnis hat dasselbe Format.
- **Skalarmultiplikation (Multiplikation einer Matrix mit einer Zahl):** r · A multipliziert **jedes** Element mit der Zahl r.

[TIP] Vor dem Addieren das Format prüfen. Eine 2×3- und eine 3×2-Matrix kann man nicht addieren. In Textaufgaben: 1,4 · A heißt „um 40 % mehr", 0,9 · A heißt „um 10 % weniger".

**Beispiel / Übung – Einführung S. 30 (Eier, in 10er-Kartons):** Bestellungen von vier Filialen (Filiale 1–4) nach Gewichtsklassen M, L, XL.
- Woche 1: W₁ = [10 5 5 0; 25 10 15 10; 5 5 5 10]
- Woche 2: W₂ = [10 5 10 15; 15 20 20 5; 10 5 5 5]
- Gesamtbestellung beider Wochen: W₁ + W₂ = [20 10 15 15; 40 30 35 15; 15 10 10 15]
- Woche 3, um 40 % mehr als Woche 2: 1,4 · W₂ = [14 7 14 21; 21 28 28 7; 14 7 7 7]
- Das Buch zeigt das auch mit Technologie (Musterbeispiel 2.01: TI-8x über MATRX → EDIT, oder GeoGebra mit A+B und 1.4*B).

**Übungsaufgaben (Buch S. 31), überprüft:**
- **2.03** A = [7 3 −3; 1 0 2], B = [1 −1 2; 3 0 −4].
  a) 4A = [28 12 −12; 4 0 8]
  b) ½A = [3,5 1,5 −1,5; 0,5 0 1]
  c) A − B = [6 4 −5; −2 0 6]
  d) 2A + 3B = [17 3 0; 11 0 −8]
  e) 3A − ⅓B = [62/3 28/3 −29/3; 2 0 22/3] ≈ [20,67 9,33 −9,67; 2 0 7,33]
  f) 1,15 · (A + B) = 1,15 · [8 2 −1; 4 0 −2] = [9,2 2,3 −1,15; 4,6 0 −2,3]
- **2.04** p = (p₁, p₂, p₃)ᵀ: Preise von Hose, Kleid, Schal. a) 0,9 · p: Preise nach 10%iger Verbilligung. b) p − (10, 10, 10)ᵀ: Preise nach je 10 € Rabatt. c) p = (p₁, 2p₁, p₃)ᵀ: Das Kleid kostet doppelt so viel wie die Hose.
- **2.05** Sofas „Heaven" und „Una" in weiß, schwarz, rot. Linz: L = [38 25; 102 47; 77 34]; Steyr: S = [42 33; 36 15; 24 26].
  a) L + S = [80 58; 138 62; 101 60]: Verkaufszahlen jedes Modells in beiden Filialen zusammen.
  b) L − S = [−4 −8; 66 32; 53 8]. 1. Zeile, 2. Spalte: −8 → In Linz wurden um 8 Sofas „Una weiß" weniger verkauft als in Steyr.
  c) Linz +15 %: 1,15 · L = [43,7 28,75; 117,3 54,05; 88,55 39,1] ≈ [44 29; 117 54; 89 39].
  d) 1,3 · S − S = 0,3 · S: wie viele Sofas jedes Modells Steyr im 2. Quartal mehr verkaufen soll als im 1. Quartal.
- **2.14** Fehlende Komponenten ergänzen: a) [3 □; □ −2] · (1, −8)ᵀ = (3, 21)ᵀ. Zeile 1: 3 − 8·□ = 3 → □ = 0. Zeile 2: □ + 16 = 21 → □ = 5. Matrix [3 0; 5 −2]. b) [4 □; □ 4] · [2 6; −3 −6] = [11 □; −6 □]. 8 − 3□ = 11 → □ = −1; 2□ − 12 = −6 → □ = 3. Ganz: [4 −1; 3 4] · [2 6; −3 −6] = [11 30; −6 −6].

### Multiplikation zweier Matrizen: Überprüfung, ob Multiplikation möglich ist; Multiplikation durchführen

[DEFINITION] Das Produkt einer **m×n-Matrix A** und einer **n×p-Matrix B** ist eine **m×p-Matrix C = A · B**. Element cᵢⱼ = aᵢ₁·b₁ⱼ + aᵢ₂·b₂ⱼ + … + aᵢₙ·bₙⱼ, also **„Zeile mal Spalte"**: Zeile i von A mal Spalte j von B, paarweise multiplizieren und addieren.
- **Wann existiert A · B?** Nur wenn **Spaltenanzahl von A = Zeilenanzahl von B**. Die inneren Zahlen müssen übereinstimmen: (m×**n**) · (**n**×p) = m×p.
- **Kommutativgesetz gilt nicht:** Im Allgemeinen ist A · B ≠ B · A. Manchmal existiert nur eines der beiden Produkte.
- A² = A · A existiert nur für quadratische Matrizen.

[TIP] Zuerst prüfen, dann rechnen. Schreib die Formate unter die Matrizen: (3×2)·(2×3) → innen 2 = 2 ✓ → Ergebnis 3×3. Für Textaufgaben: **Die Spaltenüberschriften des 1. Faktors stimmen mit den Zeilenüberschriften des 2. Faktors überein; beide kommen im Ergebnis nicht mehr vor.**

**Beispiel / Übung – Rechenbeispiel S. 32:** [5 2 1; 4 −3 6] · [−1 3; 0 9; 8 −2]
- Formate: (2×3) · (3×2) → Ergebnis 2×2
- c₁₁ = 5·(−1) + 2·0 + 1·8 = 3
- c₁₂ = 5·3 + 2·9 + 1·(−2) = 31
- c₂₁ = 4·(−1) + (−3)·0 + 6·8 = 44
- c₂₂ = 4·3 + (−3)·9 + 6·(−2) = −27
- Ergebnis: [3 31; 44 −27]

[DIAGRAM SUGGESTION: Falk-Schema: Matrix A links unten, B höhenversetzt rechts oben, Ergebnis C rechts unten. Pfeile zeigen, wie Zeile 1 von A und Spalte 2 von B sich in c₁₂ treffen.]

**Beispiel / Übung – Musterbeispiel 2.06 (Trockenfrüchte-Mischungen):** Nährwerte pro 100 g (Tabelle 1) und Zusammensetzung der Mischungen M₁, M₂, M₃ (Tabelle 2, als Dezimalzahlen).

| Tabelle 1 | Cranberries | Marillen | Kiwis | Datteln |
|---|---|---|---|---|
| Eiweiß (g/100 g) | 0,6 | 5,3 | 4,1 | 2,0 |
| Kohlenhydrate (g/100 g) | 80,5 | 50,5 | 44,3 | 66,1 |
| Fett (g/100 g) | 0,5 | 0,6 | 2,6 | 0,5 |
| Energie (kcal/100 g) | 339 | 249 | 251 | 285 |

| Tabelle 2 | M₁ | M₂ | M₃ |
|---|---|---|---|
| Cranberries | 10 % | 0 % | 25 % |
| Marillen | 60 % | 40 % | 25 % |
| Kiwis | 10 % | 30 % | 25 % |
| Datteln | 20 % | 30 % | 25 % |

- Eiweiß in M₁: 0,6·0,1 + 5,3·0,6 + 4,1·0,1 + 2,0·0,2 = 4,05 g pro 100 g.
- Alle 12 Werte mit einem Produkt: (4×4) · (4×3) = 4×3:

| Ergebnis | M₁ | M₂ | M₃ |
|---|---|---|---|
| Eiweiß (g) | 4,05 | 3,95 | 3 |
| Kohlenhydrate (g) | 56 | 53,32 | 60,35 |
| Fett (g) | 0,77 | 1,17 | 1,05 |
| Energie (kcal) | 265,4 | 260,4 | 281 |

- Die einzelnen Zutaten (Spalten der 1. Matrix = Zeilen der 2. Matrix) tauchen im Ergebnis nicht mehr auf.

**Übungsaufgaben (Buch S. 33 und 42–44), überprüft:**
- **2.07** A = [1 3; 0 5], B = [2 −1; 1 1]. A·B = [5 2; 5 5], aber B·A = [2 1; 1 8]. Also A·B ≠ B·A: Das Kommutativgesetz gilt für Matrizen nicht.
- **2.08** Addition/Subtraktion: komponentenweise, nur bei gleichem Format. Multiplikation: Zeile mal Spalte, nur wenn Spaltenanzahl der 1. = Zeilenanzahl der 2. Matrix.
- **2.09** (5×3) · (3×4) = eine 5×4-Matrix mit 5 Zeilen und 4 Spalten.
- **2.10** A·B, B·A, A², B² berechnen, falls möglich.
  a) A = [1 1; 1 1], B = [2 4; 1 3]: A·B = [3 7; 3 7], B·A = [6 6; 4 4], A² = [2 2; 2 2], B² = [8 20; 5 13].
  b) A = [2 5; 7 1; 0 8] (3×2), B = [5 3; 4 3] (2×2): A·B = [30 21; 39 24; 32 24]. B·A existiert nicht (2 Spalten, 3 Zeilen). A² existiert nicht (nicht quadratisch). B² = [37 24; 32 21].
  c) A = [1 0 0; 0 1 0; 0 0 1] (3×3), B = [90 12 33; 45 10 35] (2×3): A·B existiert nicht (3 ≠ 2). B·A = [90 12 33; 45 10 35] (bleibt gleich). A² = A. B² existiert nicht.
  d) A = [1 3; 5 7; 9 11] (3×2), B = [10 8 6; 4 2 0] (2×3): A·B = [22 14 6; 78 54 30; 134 94 54] (3×3), B·A = [104 152; 14 26] (2×2). A², B² existieren nicht.
- **2.11** a) [2 −3; −5 1] · (4, −7)ᵀ = (29, −27)ᵀ. b) [4 1; 0 5; −3 6] · (6, −1)ᵀ = (23, −5, −24)ᵀ. c) (−6 2) · (4, 1)ᵀ = (−22) bzw. −22. d) [1 3 1; 2 −1 5; 0 0 6] · (−2, 1, 3)ᵀ = (4, 10, 18)ᵀ.
- **2.12** a) [2 −6; −1/3 1] · (x, y)ᵀ = (2x − 6y, −x/3 + y)ᵀ. b) [5 0 1; −1 1 3; 6 2 4] · (x₁, x₂, x₃)ᵀ = (5x₁ + x₃, −x₁ + x₂ + 3x₃, 6x₁ + 2x₂ + 4x₃)ᵀ. (Matrix mal Variablenvektor ergibt die linken Seiten eines Gleichungssystems.)
- **2.13** A = [1 x; 2 3], B = [1 1; 1 2], x so bestimmen, dass A·B = B·A.
  A·B = [1 + x, 1 + 2x; 5, 8]
  B·A = [3, x + 3; 5, x + 6]
  Vergleichen: 1 + x = 3 → x = 2; 1 + 2x = x + 3 → x = 2; 8 = x + 6 → x = 2. Also x = 2.
- **2.15** C ist 4×3, D ist 2×3, E quadratisch; A·(B − C) = E·D. E·D braucht E mit 2 Spalten → E ist 2×2, E·D ist 2×3. B − C braucht B = 4×3. A·(4×3) = 2×3 → A ist 2×4.
- **2.16** Nächtigungen (Zeilen Jänner–März; Spalten Standard, Business, Suite) mal Preisvektor (69, 89, 139)ᵀ: [913 1286 52; 663 1403 42; 834 1370 50] · (69, 89, 139)ᵀ = (184 679, 176 452, 186 426)ᵀ. Umsatz: Jänner 184.679 €, Februar 176.452 €, März 186.426 €.
- **2.17** Catering: Preise P (Zeilen C₁–C₅; Spalten Brötchen, Kuchen, Sekt) = [0,99 1,89 2,80; 1,45 1,45 2,79; 1,00 1,50 3,00; 1,19 1,69 2,79; 1,29 1,59 3,10]; Mengen Q (Zeilen Brötchen, Kuchen, Sekt; Spalten S₁–S₄) = [120 200 50 120; 80 150 40 0; 200 360 60 80]. P · Q (5×4), Kosten in €:

| | S₁ | S₂ | S₃ | S₄ | Summe |
|---|---|---|---|---|---|
| C₁ | **830** | **1489,50** | 293,10 | **342,80** | **2955,40** |
| C₂ | 848 | 1511,90 | 297,90 | 397,20 | 3055 |
| C₃ | 840 | 1505 | **290** | 360 | 2995 |
| C₄ | 836 | 1495,90 | 294,50 | 366 | 2992,40 |
| C₅ | 902 | 1612,50 | 314,10 | 402,80 | 3231,40 |

  Günstigster pro Standort: C₁ für S₁, S₂, S₄; C₃ für S₃. Ein Anbieter für alle: C₁ (2.955,40 €).
- **2.46** [4 −1; −3 0; □ 4; 3 1] (4×2), [4 −9; 8 □] (2×2), [1 2 −3 4; 5 −6 □ 10] (2×4). Nur (2×4) · (4×2) = 2×2 passt: [1 2 −3 4; 5 −6 c 10] · [4 −1; −3 0; a 4; 3 1] = [4 −9; 8 b].
  Zeile 1 · Spalte 1: 4 − 6 − 3a + 12 = 4 → a = 2
  Zeile 2 · Spalte 1: 20 + 18 + 2c + 30 = 8 → c = −30
  Zeile 2 · Spalte 2: −5 + 0 + 4c + 10 = 5 − 120 → b = −115
  Probe Zeile 1 · Spalte 2: −1 + 0 − 12 + 4 = −9 ✓
- **2.47** a) [1 2 3; 4 5 6; 7 8 9] · [1 5 −3; −2 −10 6; 1 5 −3] = Nullmatrix. b) z. B. A = [1 1; 1 1], B = [1 −1; −1 1]: A·B = [0 0; 0 0]. c) Nein: Bei reellen Zahlen ist a·b = 0 nur, wenn a = 0 oder b = 0. Bei Matrizen gilt diese Regel nicht.
- **2.48** a) (x y)·(x, y)ᵀ = x² + y². b) (x y)·[1 1; 1 1]·(x, y)ᵀ = x² + 2xy + y² = (x + y)². c) mit [1 3/2; 3/2 2]: x² + 3xy + 2y². d) mit [a b; b c]: ax² + 2bxy + cy².
- **2.50** p = (1,29 11,99) (Zeilenvektor), x = (7, 3)ᵀ (Spaltenvektor): p · x = 9,03 + 35,97 = 45. Yannick zahlt insgesamt 45 €.
- **2.55** (2,90 4,80) · [15 18; 17 20] = (125,10 148,20): Einnahmen aus Bananensplits 125,10 €, aus Erdbeerbechern 148,20 €.

### Produktionsprozesse, Gozintographen: Gozintograph, Tabelle, Verflechtungsmatrizen, Gesamtverflechtung, Nachfragevektor

[DEFINITION] Produkte entstehen oft in Stufen: **Rohstoffe / Bestandteile** → **Zwischenprodukte** → **Endprodukte**. Drei Darstellungen:
- **Gozintograph (= Verflechtungsdiagramm):** Kästchen für die Produkte, Pfeile „geht in" mit der Stückzahl bzw. Menge für **ein** Stück des Zielprodukts. Der Name ist ein Wortspiel aus dem englischen „goes into".
- **Tabelle:** Zeilen „von", Spalten „zu".
- **Verflechtungsmatrix (= Produktionsmatrix) V:** die Tabelle ohne Überschriften. V₁: Rohstoffe → Zwischenprodukte, V₂: Zwischenprodukte → Endprodukte. Zeilen = Eingänge, Spalten = Ausgänge. Fehlt ein Pfeil, steht 0.
- **Verflechtungsmatrix der gesamten Produktion:** V = V₁ · V₂. Element vᵢⱼ = Menge von Rohstoff i in **einem** Endprodukt j.
- **Nachfragevektor n:** Spaltenvektor mit den bestellten Stückzahlen der Endprodukte.
- **Bedarfsvektor:** V₁ · V₂ · n = benötigte Menge jedes Rohstoffs für den ganzen Auftrag. V₂ · n = benötigte Zwischenprodukte.
- **Preise:** Mit einem Preis-**Zeilen**vektor p der Rohstoffe gilt: p · V₁ = Kosten jedes Zwischenprodukts, p · V₁ · V₂ = Materialkosten jedes Endprodukts.

[TIP] Reihenfolge der Faktoren: immer „von links nach rechts" entlang der Pfeile: Rohstoff → Zwischenprodukt → Endprodukt → Nachfrage. V₁ · V₂ · n geht; n · V₁ geht nicht. Ein Element immer mit beiden Überschriften interpretieren: „Zeile Dübel, Spalte Set B: 8 → für ein Set B braucht man 8 Dübel". Diese Interpretation ist eine typische Schularbeitsfrage.

**Beispiel / Übung – Musterbeispiel 2.18 (Regal-Produktion, Buch S. 34):**
Pfeile im Gozintographen (genaue Mengen):
- Seitenwände → Basisregal: 2
- Bodenbretter → Basisregal: 3; Bodenbretter → CD-Einsatz: 2; Bodenbretter → DVD-Einsatz: 1
- Schrauben → Basisregal: 12
- Dübel → CD-Einsatz: 8; Dübel → DVD-Einsatz: 4
- Basisregal → Set A: 1; Basisregal → Set B: 1
- CD-Einsatz → Set A: 1
- DVD-Einsatz → Set A: 1; DVD-Einsatz → Set B: 2

| von \ zu | Basisregal | CD-Einsatz | DVD-Einsatz |
|---|---|---|---|
| Seitenwände | 2 | 0 | 0 |
| Bodenbretter | 3 | 2 | 1 |
| Schrauben | 12 | 0 | 0 |
| Dübel | 0 | 8 | 4 |

| von \ zu | Set A | Set B |
|---|---|---|
| Basisregal | 1 | 1 |
| CD-Einsatz | 1 | 0 |
| DVD-Einsatz | 1 | 2 |

- V₁ = [2 0 0; 3 2 1; 12 0 0; 0 8 4] (4×3), V₂ = [1 1; 1 0; 1 2] (3×2)
- a) V = V₁ · V₂ = [2 2; 6 5; 12 12; 12 8] (4×2). Zeilen: Seitenwände, Böden, Schrauben, Dübel; Spalten: Set A, Set B. Beispiel: Ein Set B braucht 5 Bodenbretter.
- b) Nachfragevektor n = (50, 70)ᵀ (50 Sets A, 70 Sets B). V · n = (240, 650, 1440, 1160)ᵀ: 240 Seitenwände, 650 Bodenbretter, 1440 Schrauben, 1160 Dübel.
- c) (p₁ p₂ p₃) · V₂ = (p₁ + p₂ + p₃, p₁ + 2p₃): Stückpreise für ein Set A bzw. ein Set B (aus den Preisen von Basisregal, CD-Einsatz, DVD-Einsatz).
- **2.19** Stückpreise der Sets aus den Preisen der Bestandteile: p · V₁ · V₂ (p = Zeilenvektor der Bestandteilpreise).

[DIAGRAM SUGGESTION: Gozintograph zu 2.18 in drei Spalten. Links (Bestandteile): Seitenwände, Bodenbretter, Schrauben, Dübel. Mitte (Zwischenprodukte): Basisregal, CD-Einsatz, DVD-Einsatz. Rechts (Endprodukte): Set A, Set B. Pfeile genau wie in der Liste oben, jeder mit seiner Zahl beschriftet.]

**Übungsaufgaben (Buch S. 35 und 42–44), alle überprüft:**
- **2.20** Ein Konditor produziert 15 kg Kirschkuchen und 12 kg Topfenschnitten. 1 kg Kirschkuchen: 0,5 kg Teig + 0,5 kg Kirschfüllung. 1 kg Topfenschnitten: 0,45 kg Teig + 0,55 kg Creme. 1 kg Kirschfüllung: 1,3 kg Kirschen. 1 kg Teig: 0,85 kg Backmischung + 0,15 kg Eier. 1 kg Creme: 0,5 kg Crememischung + 0,3 kg Topfen + 0,2 kg Eier.
  Pfeile im Gozintographen (in kg): Kirschen → Kirschfüllung 1,3; Backmischung → Teig 0,85; Eier → Teig 0,15; Eier → Creme 0,2; Crememischung → Creme 0,5; Topfen → Creme 0,3; Kirschfüllung → Kirschkuchen 0,5; Teig → Kirschkuchen 0,5; Teig → Topfenschnitten 0,45; Creme → Topfenschnitten 0,55.
  V₁ (Zeilen Kirschen, Backmischung, Crememischung, Eier, Topfen; Spalten Kirschfüllung, Teig, Creme) = [1,3 0 0; 0 0,85 0; 0 0 0,5; 0 0,15 0,2; 0 0 0,3]
  V₂ (Zeilen Kirschfüllung, Teig, Creme; Spalten Kirschkuchen, Topfenschnitten) = [0,5 0; 0,5 0,45; 0 0,55]
  V₁ · V₂ = [0,65 0; 0,425 0,3825; 0 0,275; 0,075 0,1775; 0 0,165]
  b) V₁ · V₂ · (15, 12)ᵀ = (9,75; 10,965; 3,3; 3,255; 1,98)ᵀ → Kirschen 9,75 kg, Backmischung 10,965 kg, Crememischung 3,3 kg, Eier 3,255 kg, Topfen 1,98 kg.
- **2.21** Kleiderschränke: Schrank A hat 3 Regalböden, 1 Hosenaufhängung, 1 Schublade. Schrank B hat 2 Regalböden, 1 Kleiderstange, 1 Schublade. Lieferungen: Schrank A → Graz 35, → Salzburg 20, → Klagenfurt 15; Schrank B → Graz 30, → Salzburg 40, → Klagenfurt 35.
  a) Zu ergänzende Pfeile: Regalboden → A 3, Regalboden → B 2; Schublade → A 1, Schublade → B 1; Hosenaufhängung → A 1; Kleiderstange → B 1.
  V₁ (Zeilen Regalboden, Schublade, Hosenaufhängung, Kleiderstange; Spalten A, B) = [3 2; 1 1; 1 0; 0 1]
  V₂ (Zeilen A, B; Spalten Graz, Salzburg, Klagenfurt) = [35 20 15; 30 40 35]
  V₁ · V₂ = [165 140 115; 65 60 50; 35 20 15; 30 40 35]
  b) Zeilensummen (· (1, 1, 1)ᵀ): 420 Regalböden, 175 Schubladen, 70 Hosenaufhängungen, 105 Kleiderstangen.
  c) Preise (10 30 30 5) für (Regalboden, Schublade, Hosenaufhängung, Kleiderstange): (10 30 30 5) · V₁ = (90 55) → Schrank A 90 €, Schrank B 55 €. Mal V₂: (4800 4000 3275) → Graz 4.800 €, Salzburg 4.000 €, Klagenfurt 3.275 €.
- **2.22** Term, Bedeutung, Format zuordnen: V₁ · V₂ → D (Verflechtungsmatrix der gesamten Produktion), allgemeine Matrix (3). p · V₁ · V₂ → E (Preise der Endprodukte), Zeilenvektor (2). p · V₁ → C (Preise der Zwischenprodukte), Zeilenvektor (2). V₁ · V₂ · n → B (Bedarf an Rohstoffen), Spaltenvektor (1). V₂ · n → A (Bedarf an Zwischenprodukten), Spaltenvektor (1). Kurz: D3, E2, C2, B1, A1.
- **2.23 a)** Pfeile im Gozintographen: T₁ → Z₁ 2; T₂ → Z₁ 3; T₂ → Z₂ 2; T₃ → Z₁ 4; T₃ → Z₂ 1; Z₁ → E₁ 3; Z₁ → E₂ 2; Z₁ → E₃ 1; Z₂ → E₁ 5; Z₂ → E₂ 2; Z₂ → E₃ 4.
  i. V₁ = [2 0; 3 2; 4 1] (Zeilen T₁–T₃, Spalten Z₁, Z₂), V₂ = [3 2 1; 5 2 4] (Zeilen Z₁, Z₂, Spalten E₁–E₃)
  ii. V = V₁ · V₂ = [6 4 2; 19 10 11; 17 10 8]. Letzte Zeile, 2. Spalte: 10 → Für ein Stück E₂ braucht man 10 Stück T₃.
  iii. n = (700, 300, 500)ᵀ: V · n = (6400, 21 800, 18 900)ᵀ → 6400 T₁, 21 800 T₂, 18 900 T₃.
- **2.23 b)** Pfeile im Gozintographen: T₁ → Z₁ 3; T₁ → Z₂ 2; T₁ → Z₃ 1; T₂ → Z₁ 2; T₂ → Z₂ 2; T₂ → Z₃ 2; Z₁ → E₁ 1; Z₁ → E₂ 5; Z₂ → E₁ 3; Z₂ → E₂ 1; Z₂ → E₃ 3; Z₃ → E₂ 2; Z₃ → E₃ 4.
  i. V₁ = [3 2 1; 2 2 2] (Zeilen T₁, T₂; Spalten Z₁–Z₃), V₂ = [1 5 0; 3 1 3; 0 2 4] (Zeilen Z₁–Z₃; Spalten E₁–E₃)
  ii. V = V₁ · V₂ = [9 19 10; 8 16 14]. Letzte Zeile, 2. Spalte: 16 → Für ein E₂ braucht man 16 Stück T₂.
  iii. V · (700, 300, 500)ᵀ = (17 000, 17 400)ᵀ → 17 000 T₁, 17 400 T₂.
- **2.49** Gugelhupf (drei Stufen). Pfeile: Eier → Basisteig 1 Stück; Butter → Basisteig 65 g; Zucker → Basisteig 100 g; Mehl → Basisteig 125 g; Milch → Basisteig 25 mL; Kakao → Kakao 5 g; Glasur → Glasur 85 g; Basisteig → Teig hell 1; Basisteig → Teig dunkel 1; Kakao → Teig dunkel 1; Glasur → Glasur 1; Teig hell → Marmorgugelhupf 1; Teig dunkel → Marmorgugelhupf 1; Teig dunkel → Schokogugelhupf 2; Glasur → Schokogugelhupf 1.
  a) Ein Schokogugelhupf: 2 Eier, 130 g Butter, 200 g Zucker, 250 g Mehl, 50 mL Milch, 10 g Kakao, 85 g Glasur.
  b) V₁ (Zeilen Eier, Butter, Zucker, Mehl, Milch, Kakao, Glasur; Spalten Basisteig, Kakao, Glasur) = [1 0 0; 65 0 0; 100 0 0; 125 0 0; 25 0 0; 0 5 0; 0 0 85]. V₂ (Zeilen Basisteig, Kakao, Glasur; Spalten Teig hell, Teig dunkel, Glasur) = [1 1 0; 0 1 0; 0 0 1]. V₃ (Zeilen Teig hell, Teig dunkel, Glasur; Spalten Marmor, Schoko) = [1 0; 1 2; 0 1].
  c) (7×3)·(3×3)·(3×2) → 7 Zeilen (Rohstoffe), 2 Spalten (Kuchen).
  d) V₁·V₂·V₃ = [2 2; 130 130; 200 200; 250 250; 50 50; 5 10; 0 85]. 4. Zeile, 2. Spalte: 250 → Für einen Schokogugelhupf braucht man 250 g Mehl.
  e) V · (35, 20)ᵀ = (110; 7150; 11 000; 13 750; 2750; 375; 1700)ᵀ → 110 Eier, 7,15 kg Butter, 11 kg Zucker, 13,75 kg Mehl, 2,75 L Milch, 375 g Kakao, 1,7 kg Glasur.
- **2.51** Tabellen T → Z = [3 1 4; 5 5 0; 0 1 7], Z → E = [a 8 0; b 0 3; c 2 1], T → E = [23 32 7; 15 40 15; 29 14 10]. Erste Spalte: 3a + b + 4c = 23, 5a + 5b = 15, b + 7c = 29 → a = 2, b = 1, c = 4. (Probe: die anderen Spalten des Produkts ergeben 32, 40, 14 und 7, 15, 10 ✓.)
- **2.52** Schokolade: V₁ (Zeilen dunkle Schokolade, weiße Schokolade, Nüsse; Spalten Dunkle, Weiße, dunkle Nuss, helle Nuss, Kuhfleck, Kuhfleck Nuss) = [100 0 70 0 85 60; 0 100 0 70 15 10; 0 0 30 30 0 30] (in g). V₂ (Zeilen die 6 Tafeln; Spalten Boxen Helle Freude, Dunkle Versuchung, GeNuss, Pures Vergnügen, Süße Flecken, Paradies) = [0 2 0 2 0 1; 2 0 0 2 0 1; 0 1 1 0 0 1; 1 0 1 0 0 1; 0 0 0 0 2 1; 0 0 1 0 1 1].
  V = V₁ · V₂ = [0 270 130 200 230 315; 270 0 80 200 40 195; 30 30 90 0 30 90].
  a) „Helle Freude" = 2 Weiße + 1 helle Nuss → 270 g weiße Schokolade und 30 g Nüsse.
  c) Letzte Spalte (Paradies): 315 g dunkle Schokolade, 195 g weiße Schokolade, 90 g Nüsse pro Box. 2. Zeile, 5. Spalte: Eine Box „Süße Flecken" enthält 40 g weiße Schokolade.
  d) Eine „GeNuss" braucht 130 g dunkle, 80 g weiße Schokolade, 90 g Nüsse. 4000 : 90 ≈ 44,4; 50 000 : 130 ≈ 384; 50 000 : 80 = 625 → höchstens 44 Boxen (die Nüsse begrenzen).
- **2.53** Taschen: K = (k₁ k₂ k₃) · (7, 5, 20)ᵀ + F = 7k₁ + 5k₂ + 20k₃ + F. b) Gleicher Aufbau wie K(x) = k·x + F: variable Kosten plus Fixkosten. c) Durchschnittliche Stückkosten: K durch 7 + 5 + 20 = 32 Stück.
- **2.54** Motoren: Bauteile B → Motoren M = [75 120 68; 31 40 36; 8 15 5], Bauteilkosten (0,1 0,2 0,3) GE, Fertigungskosten (90 120 100) GE. a) Gesamtkosten = ((0,1 0,2 0,3) · [75 120 68; 31 40 36; 8 15 5] + (90 120 100)) · (x₁, x₂, x₃)ᵀ. Kosten pro Motor: (106,1 144,5 115,5). b) Für (300, 100, 900): 106,1·300 + 144,5·100 + 115,5·900 = 150 230 GE.
- **2.56** Stahlbeton: Baustoffe pro Tonne Bauteil [0,5 0,55 0,7; 0,2 0,2 0,1; 0,2 0,15 0,1; 0,1 0,1 0,1] · Bauteile pro Gebäude [80 180 200; 80 120 280; 240 300 320] · (3, 15, 9)ᵀ = (10 548, 2670, 2442, 1740)ᵀ → Kies 10 548 t, Zement 2670 t, Stahl 2442 t, Wasser 1740 t.
