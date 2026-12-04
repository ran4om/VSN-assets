**Navigation:**
- ← Previous: Open file `01_Linear_Systems_Basics.md`
- → Next: Continue to file `03_Types_of_Solutions.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 02 Solving Methods

# 02 Lösungsverfahren

## 📑 Contents / Inhalt

- [💡 Concept / Konzept: Solving Methods / Lösungsverfahren](#-concept--konzept-solving-methods--lösungsverfahren)
- [✅ Self-check / Selbsttest](#-self-check--selbsttest)

💡 **KEY POINT:** Pick the method by the shape of the system: equating if both read "y = ...", substitution if a variable has coefficient 1, elimination if coefficients match or are easy to match. All three give the same solution.

💡 **KEY POINT (Deutsch):** Wähle das Verfahren nach der Form des LGS: Gleichsetzen, wenn beide „y = ...“ lauten, Einsetzen bei Koeffizient 1, Addieren, wenn Koeffizienten gleich oder leicht gleich zu machen sind. Alle drei liefern dieselbe Lösung.

## 💡 Concept / Konzept: Solving Methods / Lösungsverfahren

> **DEFINITION:** There are three calculation methods and one graphical method. All give the same solution.
> - **Equating method (Gleichsetzungsverfahren / Komparationsverfahren):** solve both equations for the same variable and set the two expressions equal.
> - **Substitution method (Einsetzungsverfahren / Substitutionsverfahren):** solve one equation for one variable and substitute (insert) it into the other equation.
> - **Elimination / addition method (Additionsverfahren / Gaußsches Eliminationsverfahren):** multiply the equations by suitable numbers, then add or subtract them so that one variable disappears.
> - **Graphical method (grafisches Lösen):** write both equations as y = k·x + d, draw both lines, read off the intersection point S(x | y).

> **DEFINITION:** Es gibt drei Rechenverfahren und ein grafisches Verfahren. Alle liefern dieselbe Lösung.
> - **Gleichsetzungsverfahren (Komparationsverfahren):** Dieselbe Variable wird aus beiden Gleichungen explizit ausgedrückt. Die beiden Ausdrücke werden gleichgesetzt.
> - **Einsetzungsverfahren (Substitutionsverfahren):** Eine Variable wird aus einer Gleichung ausgedrückt und in die zweite Gleichung eingesetzt.
> - **Additionsverfahren (Gaußsches Eliminationsverfahren):** Die Gleichungen werden mit geeigneten Faktoren multipliziert und dann addiert bzw. subtrahiert, sodass eine Variable wegfällt.
> - **Grafisches Lösen:** Beide Gleichungen in die Form y = k·x + d bringen, beide Geraden zeichnen, Schnittpunkt S(x | y) ablesen.

⚡ **EXAM TIP:** Which method is fastest? (book hints, Aufgabe 1.80)
- Gleichsetzungsverfahren: when both equations already read "y = …" (or "x = …").
- Einsetzungsverfahren: when one variable has the coefficient 1.
- Additionsverfahren: when one variable has the same (or opposite) coefficient in both equations, or one equation is easy to multiply to get that.

⚡ **PRÜFUNGSTIPP:** Welches Verfahren ist am schnellsten? (Hinweise im Buch, Aufgabe 1.80)
- Gleichsetzungsverfahren: wenn beide Gleichungen schon „y = …" (oder „x = …") lauten.
- Einsetzungsverfahren: wenn eine Variable den Koeffizienten 1 hat.
- Additionsverfahren: wenn eine Variable in beiden Gleichungen denselben (oder den entgegengesetzten) Koeffizienten hat oder man ihn leicht durch Multiplizieren erreicht.

### 🧮 Worked examples / Musterbeispiele

**Example / Übung – Musterbeispiel 1.10 (sheep and hens), all three methods:** On the farm there are sheep and hens: 40 eyes and 64 legs.
- x … number of sheep, y … number of hens
- I: 2x + 2y = 40 (every animal has 2 eyes)
- II: 4x + 2y = 64 (sheep 4 legs, hens 2)

**Beispiel / Übung – Musterbeispiel 1.10 (Schafe und Hühner), alle drei Verfahren:** Am Bauernhof gibt es Schafe und Hühner: 40 Augen und 64 Beine.
- x … Anzahl der Schafe, y … Anzahl der Hühner
- I: 2x + 2y = 40 (jedes Tier hat 2 Augen)
- II: 4x + 2y = 64 (Schafe 4 Beine, Hühner 2)

Gleichsetzungsverfahren:
- I: y = 20 − x
- II: y = (64 − 4x) : 2 = 32 − 2x
- Set equal: 20 − x = 32 − 2x → x = 12
- y = 20 − 12 = 8

Gleichsetzungsverfahren:
- I: y = 20 − x
- II: y = (64 − 4x) : 2 = 32 − 2x
- Gleichsetzen: 20 − x = 32 − 2x → x = 12
- y = 20 − 12 = 8

Einsetzungsverfahren:
- From I: y = 20 − x
- Into II: 4x + 2·(20 − x) = 64
- 4x + 40 − 2x = 64 → 2x = 24 → x = 12, then y = 8

Einsetzungsverfahren:
- Aus I: y = 20 − x
- In II: 4x + 2·(20 − x) = 64
- 4x + 40 − 2x = 64 → 2x = 24 → x = 12, dann y = 8

Additionsverfahren:
- I · (−1): −2x − 2y = −40
- II: 4x + 2y = 64
- Add: 2x = 24 → x = 12, then y = 8

Additionsverfahren:
- I · (−1): −2x − 2y = −40
- II: 4x + 2y = 64
- Addieren: 2x = 24 → x = 12, dann y = 8

Answer: 12 sheep and 8 hens live on the farm.

Antwort: Am Bauernhof leben 12 Schafe und 8 Hühner.

**Example / Übung – Lesson 4, task 1 (class notes): 3x + 2y = 16, x − y = 2**
- Calculate (substitution): from II, x = y + 2
- 3(y + 2) + 2y = 16 → 5y + 6 = 16 → y = 2, x = 4
- Check: 3·4 + 2·2 = 16 ✓ and 4 − 2 = 2 ✓
- Draw: I: y = 8 − 1,5x, plot (0 | 8) and (2 | 5). II: y = x − 2, plot (0 | −2) and (2 | 0).
- The lines meet at S(4 | 2).

**Beispiel / Übung – Lesson 4, Aufgabe 1 (Mitschrift): 3x + 2y = 16, x − y = 2**
- Rechnen (Einsetzungsverfahren): aus II folgt x = y + 2
- 3(y + 2) + 2y = 16 → 5y + 6 = 16 → y = 2, x = 4
- Probe: 3·4 + 2·2 = 16 ✓ und 4 − 2 = 2 ✓
- Zeichnen: I: y = 8 − 1,5x, Punkte (0 | 8) und (2 | 5). II: y = x − 2, Punkte (0 | −2) und (2 | 0).
- Die Geraden schneiden einander in S(4 | 2).

**Example / Übung – Lesson 4, task 4 (class notes): 3x + 4y = 18, 5x − 2y = 4**
- Calculate (elimination): II · 2 → 10x − 4y = 8
- Add I: 13x = 26 → x = 2
- Into II: 10 − 2y = 4 → y = 3
- Check: 3·2 + 4·3 = 18 ✓ and 5·2 − 2·3 = 4 ✓
- Draw: I: y = 4,5 − 0,75x, plot (0 | 4,5) and (6 | 0). II: y = 2,5x − 2, plot (0 | −2) and (2 | 3).
- The lines meet at S(2 | 3).

**Beispiel / Übung – Lesson 4, Aufgabe 4 (Mitschrift): 3x + 4y = 18, 5x − 2y = 4**
- Rechnen (Eliminationsverfahren): II · 2 → 10x − 4y = 8
- I dazu addieren: 13x = 26 → x = 2
- In II: 10 − 2y = 4 → y = 3
- Probe: 3·2 + 4·3 = 18 ✓ und 5·2 − 2·3 = 4 ✓
- Zeichnen: I: y = 4,5 − 0,75x, Punkte (0 | 4,5) und (6 | 0). II: y = 2,5x − 2, Punkte (0 | −2) und (2 | 3).
- Die Geraden schneiden einander in S(2 | 3).

📊 **Diagram (described):**

- two small coordinate systems side by side.
- Left: lines y = 8 − 1,5x and y = x − 2 meeting at S(4 | 2).
- Right: lines y = 4,5 − 0,75x and y = 2,5x − 2 meeting at S(2 | 3).
- Mark the two plotted points on each line.

📊 **Diagramm (Beschreibung):**

- zwei kleine Koordinatensysteme nebeneinander.
- Links: Geraden y = 8 − 1,5x und y = x − 2 mit Schnittpunkt S(4 | 2).
- Rechts: Geraden y = 4,5 − 0,75x und y = 2,5x − 2 mit Schnittpunkt S(2 | 3).
- Auf jeder Geraden die zwei verwendeten Punkte markieren.

⚡ **EXAM TIP:** For a graph: two points per line are enough. Use x = 0 and an x where y is a whole number. Use a ruler. Label lines I and II and the point S.

⚡ **PRÜFUNGSTIPP:** Für die Zeichnung reichen zwei Punkte pro Gerade. Nimm x = 0 und ein x, bei dem y ganzzahlig wird. Lineal verwenden. Geraden mit I und II beschriften, Schnittpunkt S eintragen.

### 📝 Exercises with full solutions / Übungen mit Lösungen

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

**Aufgabe 1.12 (first remove fractions/brackets), verified:**
- a) I: (x − 3)/2 = y + 1, II: (2x − 5)/3 − 10y = 6 → (4 | −0,5)
- b) I: (−3 + y)(2 + x) = (4 + y)(−3 + x), II: (x + 9)(−6 + y) = (y − 5)(x + 4) → (20/3 | 122/15) ≈ (6,67 | 8,13)
- c) → (3 | −2)
- d) I: 3/2 + (4x − 6)/12 = −(3y − 3x − 5)/4 + y, II: −2/12 = y/3 + x/2 → (−3 | 4)

**Aufgabe 1.12 (zuerst Brüche/Klammern auflösen), überprüft:**
- a) I: (x − 3)/2 = y + 1, II: (2x − 5)/3 − 10y = 6 → (4 | −0,5)
- b) I: (−3 + y)(2 + x) = (4 + y)(−3 + x), II: (x + 9)(−6 + y) = (y − 5)(x + 4) → (20/3 | 122/15) ≈ (6,67 | 8,13)
- c) → (3 | −2)
- d) I: 3/2 + (4x − 6)/12 = −(3y − 3x − 5)/4 + y, II: −2/12 = y/3 + x/2 → (−3 | 4)

**Aufgabe 1.14 (parameter a):** a) I: 2x − 4y = 4a, II: −2x + 5y = 5a. I + II: y = 9a, then x = 20a. Solution (20a | 9a). c) I: ax + y = 0, II: x − ay = 0. I − a·II: y(1 + a²) = 0 → y = 0, x = 0. Solution (0 | 0).

**Aufgabe 1.14 (Parameter a):** a) I: 2x − 4y = 4a, II: −2x + 5y = 5a. I + II: y = 9a, dann x = 20a. Lösung (20a | 9a). c) I: ax + y = 0, II: x − ay = 0. I − a·II: y(1 + a²) = 0 → y = 0, x = 0. Lösung (0 | 0).

**Aufgabe 1.32 (find the mistake):**
- a) Method: Einsetzungsverfahren. II: 4x + 2y = 40 gives x = 10 − 0,5y ✓. Mistake: 5·(10 − 0,5y) is 50 − 2,5y, not 50 − 0,5y. Correct: 50 − 2,5y + y = 13 → y = 74/3, x = −7/3.
- b) Method: Additionsverfahren. Mistake: they subtracted instead of adding. Correct: I + II gives 8x = 48 → x = 6, y = −2.
- c) Method: Additionsverfahren. 67y = 201 → y = 3 is right. Mistake: x = −2. Correct: 6x + 15 = 27 → x = 2.

**Aufgabe 1.32 (Fehler finden):**
- a) Verfahren: Einsetzungsverfahren. Aus II: 4x + 2y = 40 folgt x = 10 − 0,5y ✓. Fehler: 5·(10 − 0,5y) ergibt 50 − 2,5y, nicht 50 − 0,5y. Richtig: 50 − 2,5y + y = 13 → y = 74/3, x = −7/3.
- b) Verfahren: Additionsverfahren. Fehler: Es wurde subtrahiert statt addiert. Richtig: I + II ergibt 8x = 48 → x = 6, y = −2.
- c) Verfahren: Additionsverfahren. 67y = 201 → y = 3 stimmt. Fehler: x = −2. Richtig: 6x + 15 = 27 → x = 2.

**Aufgabe 1.78 (check the transformation):** I: (3x + 2)/5 = (5y + 4)/6, II: (5y − 2x)/4 = (5x − 2y)/11.
- I · 30: 18x − 25y = 8 is correct. Then · 5 gives 90x − 125y = **40** (not 8).
- II · 44: 11(5y − 2x) = 4(5x − 2y) → 55y − 22x = 20x − 8y → **−42x + 63y = 0** (not −20x + 55y = 14).
- Correct solution: (6 | 4). Check: (18 + 2)/5 = 4 = (20 + 4)/6 ✓.

**Aufgabe 1.78 (Umformung überprüfen):** I: (3x + 2)/5 = (5y + 4)/6, II: (5y − 2x)/4 = (5x − 2y)/11.
- I · 30: 18x − 25y = 8 stimmt. Danach · 5 ergibt 90x − 125y = **40** (nicht 8).
- II · 44: 11(5y − 2x) = 4(5x − 2y) → 55y − 22x = 20x − 8y → **−42x + 63y = 0** (nicht −20x + 55y = 14).
- Richtige Lösung: (6 | 4). Probe: (18 + 2)/5 = 4 = (20 + 4)/6 ✓.

**Aufgabe 1.70 (mixed, verified):** a) (5 | −3) b) (2 | 7) c) (1 | 2) d) (−1 | 0) e) (2 | −3) f) (3 | −2) g) (2/3 | 3/4) h) (2,5 | −0,75) i) (1 | 2) j) (26 | 4) k) false statement → parallel lines, no solution l) (2,5 | 0,6).

**Aufgabe 1.70 (gemischt, überprüft):** a) (5 | −3) b) (2 | 7) c) (1 | 2) d) (−1 | 0) e) (2 | −3) f) (3 | −2) g) (2/3 | 3/4) h) (2,5 | −0,75) i) (1 | 2) j) (26 | 4) k) falsche Aussage → parallele Geraden, keine Lösung l) (2,5 | 0,6).

**Aufgabe 1.72:** line through A(2 | 1) and B(6 | 7): 1 = 2k + d, 7 = 6k + d → k = 1,5, d = −2 → f(x) = 1,5x − 2. Through C(2 | 0), D(6 | −6): f(x) = −1,5x + 3.

**Aufgabe 1.72:** Gerade durch A(2 | 1) und B(6 | 7): 1 = 2k + d, 7 = 6k + d → k = 1,5, d = −2 → f(x) = 1,5x − 2. Durch C(2 | 0), D(6 | −6): f(x) = −1,5x + 3.

**Aufgabe 1.69:** I: −3x − 2y = −4 → y = −1,5x + 2. II: −y + 2x = 1 → y = 2x − 1. Figure 1 is right: one line falls from (0 | 2), one rises from (0 | −1); they cross at about (0,86 | 0,71).

**Aufgabe 1.69:** I: −3x − 2y = −4 → y = −1,5x + 2. II: −y + 2x = 1 → y = 2x − 1. Abbildung 1 passt: eine Gerade fällt von (0 | 2), eine steigt von (0 | −1); Schnittpunkt etwa (0,86 | 0,71).

**Aufgabe 1.80 (choose a method):** a) I: 8x + 13y = 31, II: −2x − 7y = 12 → Additionsverfahren (II · 4, then add: x drops out). b) y = −5 + 4x, y = 5x + 20 → Gleichsetzungsverfahren (both already "y = …"). c) 2x − 4,5y = 1,5, −4x − 4y = 12 → Additionsverfahren (I · 2, add). d) 9x − 8y = 16, −9x − 7y = 14 → Additionsverfahren (add directly).

**Aufgabe 1.80 (Verfahren wählen):** a) I: 8x + 13y = 31, II: −2x − 7y = 12 → Additionsverfahren (II · 4, dann addieren: x fällt weg). b) y = −5 + 4x, y = 5x + 20 → Gleichsetzungsverfahren (beide schon „y = …"). c) 2x − 4,5y = 1,5, −4x − 4y = 12 → Additionsverfahren (I · 2, addieren). d) 9x − 8y = 16, −9x − 7y = 14 → Additionsverfahren (direkt addieren).

## ✅ Self-check / Selbsttest

**English:** Can you do these without looking?

- ☐ I can solve a system with the equating method, the substitution method and the elimination method.
- ☐ I can choose the fastest method for a given system and say why.
- ☐ I can draw two lines with two points each and read off S.
- ☐ I can remove fractions and brackets before solving, and I can find mistakes in a given solution.

**Deutsch:** Kannst du das ohne Nachschauen?

- ☐ Ich kann ein LGS mit dem Gleichsetzungs-, Einsetzungs- und Additionsverfahren lösen.
- ☐ Ich kann für ein LGS das schnellste Verfahren wählen und begründen.
- ☐ Ich kann zwei Geraden mit je zwei Punkten zeichnen und S ablesen.
- ☐ Ich kann Brüche und Klammern vor dem Lösen auflösen und Fehler in einer Rechnung finden.

---

**Navigation:**
- ← Previous: Open file `01_Linear_Systems_Basics.md`
- → Next: Continue to file `03_Types_of_Solutions.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
