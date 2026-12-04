**Navigation:**
- ← Previous: Open file `06_Matrix_Addition_Subtraction.md`
- → Next: Continue to file `08_Gozintographs_Production.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 07 Matrix Multiplication

# 07 Multiplikation von Matrizen

## 📑 Contents / Inhalt

- [💡 Concept / Konzept: Matrix Multiplication / Multiplikation von Matrizen](#-concept--konzept-matrix-multiplication--multiplikation-von-matrizen)
- [✅ Self-check / Selbsttest](#-self-check--selbsttest)

💡 **KEY POINT:** A·B exists only if the number of columns of A equals the number of rows of B. Each element is row of A times column of B. In general A·B is not B·A.

💡 **KEY POINT (Deutsch):** A·B existiert nur, wenn die Spaltenzahl von A gleich der Zeilenzahl von B ist. Jedes Element ist Zeile von A mal Spalte von B. Im Allgemeinen ist A·B nicht B·A.

## 💡 Concept / Konzept: Matrix Multiplication / Multiplikation von Matrizen

> **DEFINITION:** The product of an **m×n matrix A** and an **n×p matrix B** is an **m×p matrix C = A · B**. Element cᵢⱼ = aᵢ₁·b₁ⱼ + aᵢ₂·b₂ⱼ + … + aᵢₙ·bₙⱼ, so **"row times column" (Zeile mal Spalte)**: row i of A times column j of B, multiply pairwise and add.
> - **When is A · B possible?** Only if **number of columns of A = number of rows of B**. The inner numbers must match: (m×**n**) · (**n**×p) = m×p.
> - **Not commutative (Kommutativgesetz gilt nicht):** in general A · B ≠ B · A. Sometimes only one of them exists.
> - A² = A · A only exists for square matrices.

> **DEFINITION:** Das Produkt einer **m×n-Matrix A** und einer **n×p-Matrix B** ist eine **m×p-Matrix C = A · B**. Element cᵢⱼ = aᵢ₁·b₁ⱼ + aᵢ₂·b₂ⱼ + … + aᵢₙ·bₙⱼ, also **„Zeile mal Spalte"**: Zeile i von A mal Spalte j von B, paarweise multiplizieren und addieren.
> - **Wann existiert A · B?** Nur wenn **Spaltenanzahl von A = Zeilenanzahl von B**. Die inneren Zahlen müssen übereinstimmen: (m×**n**) · (**n**×p) = m×p.
> - **Kommutativgesetz gilt nicht:** Im Allgemeinen ist A · B ≠ B · A. Manchmal existiert nur eines der beiden Produkte.
> - A² = A · A existiert nur für quadratische Matrizen.

⚡ **EXAM TIP:** Check first, then calculate. Write the formats under the matrices: (3×2)·(2×3) → inner 2 = 2 ✓ → result 3×3. For word problems: **the column headings of the 1st factor must match the row headings of the 2nd factor; they disappear in the result.**

⚡ **PRÜFUNGSTIPP:** Zuerst prüfen, dann rechnen. Schreib die Formate unter die Matrizen: (3×2)·(2×3) → innen 2 = 2 ✓ → Ergebnis 3×3. Für Textaufgaben: **Die Spaltenüberschriften des 1. Faktors stimmen mit den Zeilenüberschriften des 2. Faktors überein; beide kommen im Ergebnis nicht mehr vor.**

### 🧮 Worked examples / Musterbeispiele

**Example / Übung – calculation example p. 32:** `[5 2 1; 4 −3 6]` · `[−1 3; 0 9; 8 −2]`
```
[5  2 1]
[4 −3 6]

[−1  3]
[ 0  9]
[ 8 −2]
```
- Formats: (2×3) · (3×2) → result 2×2
- c₁₁ = 5·(−1) + 2·0 + 1·8 = 3
- c₁₂ = 5·3 + 2·9 + 1·(−2) = 31
- c₂₁ = 4·(−1) + (−3)·0 + 6·8 = 44
- c₂₂ = 4·3 + (−3)·9 + 6·(−2) = −27
- Result: `[3 31; 44 −27]`
  ```
  [ 3  31]
  [44 −27]
  ```

**Beispiel / Übung – Rechenbeispiel S. 32:** `[5 2 1; 4 −3 6]` · `[−1 3; 0 9; 8 −2]`
```
[5  2 1]
[4 −3 6]

[−1  3]
[ 0  9]
[ 8 −2]
```
- Formate: (2×3) · (3×2) → Ergebnis 2×2
- c₁₁ = 5·(−1) + 2·0 + 1·8 = 3
- c₁₂ = 5·3 + 2·9 + 1·(−2) = 31
- c₂₁ = 4·(−1) + (−3)·0 + 6·8 = 44
- c₂₂ = 4·3 + (−3)·9 + 6·(−2) = −27
- Ergebnis: `[3 31; 44 −27]`
  ```
  [ 3  31]
  [44 −27]
  ```

📊 **Diagram (described):**

- "Falk scheme": matrix A at the bottom left, B shifted up to the right, result C at the bottom right.
- Arrows show row 1 of A and column 2 of B meeting in c₁₂.

📊 **Diagramm (Beschreibung):**

- Falk-Schema: Matrix A links unten, B höhenversetzt rechts oben, Ergebnis C rechts unten.
- Pfeile zeigen, wie Zeile 1 von A und Spalte 2 von B sich in c₁₂ treffen.

**Example / Übung – Musterbeispiel 2.06 (dried fruit mixtures):** nutrients per 100 g (table 1) and composition of mixtures M₁, M₂, M₃ (table 2, as decimals).

**Beispiel / Übung – Musterbeispiel 2.06 (Trockenfrüchte-Mischungen):** Nährwerte pro 100 g (Tabelle 1) und Zusammensetzung der Mischungen M₁, M₂, M₃ (Tabelle 2, als Dezimalzahlen).

| Table 1 | Cranberries | Apricots | Kiwis | Dates |
|---|---|---|---|---|
| protein (g/100 g) | 0,6 | 5,3 | 4,1 | 2,0 |
| carbohydrates (g/100 g) | 80,5 | 50,5 | 44,3 | 66,1 |
| fat (g/100 g) | 0,5 | 0,6 | 2,6 | 0,5 |
| energy (kcal/100 g) | 339 | 249 | 251 | 285 |

| Tabelle 1 | Cranberries | Marillen | Kiwis | Datteln |
|---|---|---|---|---|
| Eiweiß (g/100 g) | 0,6 | 5,3 | 4,1 | 2,0 |
| Kohlenhydrate (g/100 g) | 80,5 | 50,5 | 44,3 | 66,1 |
| Fett (g/100 g) | 0,5 | 0,6 | 2,6 | 0,5 |
| Energie (kcal/100 g) | 339 | 249 | 251 | 285 |

| Table 2 | M₁ | M₂ | M₃ |
|---|---|---|---|
| Cranberries | 10 % | 0 % | 25 % |
| Apricots | 60 % | 40 % | 25 % |
| Kiwis | 10 % | 30 % | 25 % |
| Dates | 20 % | 30 % | 25 % |

| Tabelle 2 | M₁ | M₂ | M₃ |
|---|---|---|---|
| Cranberries | 10 % | 0 % | 25 % |
| Marillen | 60 % | 40 % | 25 % |
| Kiwis | 10 % | 30 % | 25 % |
| Datteln | 20 % | 30 % | 25 % |

- Protein in M₁: 0,6·0,1 + 5,3·0,6 + 4,1·0,1 + 2,0·0,2 = 4,05 g per 100 g.
- All 12 values with one product: (4×4) · (4×3) = 4×3:

- Eiweiß in M₁: 0,6·0,1 + 5,3·0,6 + 4,1·0,1 + 2,0·0,2 = 4,05 g pro 100 g.
- Alle 12 Werte mit einem Produkt: (4×4) · (4×3) = 4×3:

| Result | M₁ | M₂ | M₃ |
|---|---|---|---|
| protein (g) | 4,05 | 3,95 | 3 |
| carbohydrates (g) | 56 | 53,32 | 60,35 |
| fat (g) | 0,77 | 1,17 | 1,05 |
| energy (kcal) | 265,4 | 260,4 | 281 |

| Ergebnis | M₁ | M₂ | M₃ |
|---|---|---|---|
| Eiweiß (g) | 4,05 | 3,95 | 3 |
| Kohlenhydrate (g) | 56 | 53,32 | 60,35 |
| Fett (g) | 0,77 | 1,17 | 1,05 |
| Energie (kcal) | 265,4 | 260,4 | 281 |

- The fruits (columns of table 1 = rows of table 2) no longer appear in the result.

- Die einzelnen Zutaten (Spalten der 1. Matrix = Zeilen der 2. Matrix) tauchen im Ergebnis nicht mehr auf.

### 📝 Exercises with full solutions / Übungen mit Lösungen

**Practice tasks (book p. 33 and 42–44), verified:**
- **2.07** A = `[1 3; 0 5]`, B = `[2 −1; 1 1]`. A·B = `[5 2; 5 5]`, but B·A = `[2 1; 1 8]`. So A·B ≠ B·A: matrix multiplication is not commutative.
- **2.08** Addition/subtraction: element by element, only for the same format. Multiplication: row times column, only if columns of the 1st = rows of the 2nd matrix.
- **2.09** (5×3) · (3×4) = a 5×4 matrix with 5 rows and 4 columns.
- **2.10** Compute A·B, B·A, A², B² if possible.  
  a) A = `[1 1; 1 1]`, B = `[2 4; 1 3]`: A·B = `[3 7; 3 7]`, B·A = `[6 6; 4 4]`, A² = `[2 2; 2 2]`, B² = `[8 20; 5 13]`.  
  b) A = `[2 5; 7 1; 0 8]` (3×2), B = `[5 3; 4 3]` (2×2): A·B = `[30 21; 39 24; 32 24]`. B·A not possible (2 columns, 3 rows). A² not possible (not square). B² = `[37 24; 32 21]`.  
  c) A = `[1 0 0; 0 1 0; 0 0 1]` (3×3), B = `[90 12 33; 45 10 35]` (2×3): A·B not possible (3 ≠ 2). B·A = `[90 12 33; 45 10 35]` (unchanged). A² = A. B² not possible.
  ```
  A = [1 0 0]
      [0 1 0]
      [0 0 1]

  (3×3), B = [90 12 33]
             [45 10 35]

  = [90 12 33]
    [45 10 35]
  ```
  d) A = `[1 3; 5 7; 9 11]` (3×2), B = `[10 8 6; 4 2 0]` (2×3): A·B = `[22 14 6; 78 54 30; 134 94 54]` (3×3), B·A = `[104 152; 14 26]` (2×2). A², B² not possible.
- **2.11** a) `[2 −3; −5 1]` · (4, −7)ᵀ = (29, −27)ᵀ. b) `[4 1; 0 5; −3 6]` · (6, −1)ᵀ = (23, −5, −24)ᵀ. c) (−6 2) · (4, 1)ᵀ = (−22) = −22. d) `[1 3 1; 2 −1 5; 0 0 6]` · (−2, 1, 3)ᵀ = (4, 10, 18)ᵀ.
  ```
  [ 2 −3]
  [−5  1]

  [ 4 1]
  [ 0 5]
  [−3 6]

  [1  3 1]
  [2 −1 5]
  [0  0 6]
  ```
- **2.12** a) `[2 −6; −1/3 1]` · (x, y)ᵀ = (2x − 6y, −x/3 + y)ᵀ. b) `[5 0 1; −1 1 3; 6 2 4]` · (x₁, x₂, x₃)ᵀ = (5x₁ + x₃, −x₁ + x₂ + 3x₃, 6x₁ + 2x₂ + 4x₃)ᵀ. (A matrix times a variable vector gives the left sides of a system of equations.)
  ```
  [   2 −6]
  [−1/3  1]

  [ 5 0 1]
  [−1 1 3]
  [ 6 2 4]
  ```
- **2.13** A = `[1 x; 2 3]`, B = `[1 1; 1 2]`, find x so that A·B = B·A.
  ```
  A = [1 x]
      [2 3]

  B = [1 1]
      [1 2]
  ```
  A·B = `[1 + x, 1 + 2x; 5, 8]`
  ```
  A·B = [ 1 + x, 1 + 2x]
        [5, 8          ]
  ```
  B·A = `[3, x + 3; 5, x + 6]`
  ```
  B·A = [3, x + 3]
        [5, x + 6]
  ```
  Compare: 1 + x = 3 → x = 2; 1 + 2x = x + 3 → x = 2; 8 = x + 6 → x = 2. So x = 2.
- **2.15** C is 4×3, D is 2×3, E is square; A·(B − C) = E·D. E·D needs E with 2 columns → E is 2×2, E·D is 2×3. B − C needs B = 4×3. A·(4×3) = 2×3 → A is 2×4.
- **2.16** Hotel nights (rows January–March; columns Standard, Business, Suite) times price vector (69, 89, 139)ᵀ: `[913 1286 52; 663 1403 42; 834 1370 50]` · (69, 89, 139)ᵀ = (184 679, 176 452, 186 426)ᵀ. Revenue: January € 184.679, February € 176.452, March € 186.426.
  ```
  [913 1286 52]
  [663 1403 42]
  [834 1370 50]
  ```
- **2.17** Catering: prices P (rows C₁–C₅; columns rolls, cake, sparkling wine) = `[0,99 1,89 2,80; 1,45 1,45 2,79; 1,00 1,50 3,00; 1,19 1,69 2,79; 1,29 1,59 3,10]`; amounts Q (rows rolls, cake, wine; columns S₁–S₄) = `[120 200 50 120; 80 150 40 0; 200 360 60 80]`. P · Q (5×4), costs in €:
  ```
  = [0,99 1,89 2,80]
    [1,45 1,45 2,79]
    [1,00 1,50 3,00]
    [1,19 1,69 2,79]
    [1,29 1,59 3,10]

  = [120 200 50 120]
    [ 80 150 40   0]
    [200 360 60  80]
  ```

**Übungsaufgaben (Buch S. 33 und 42–44), überprüft:**
- **2.07** A = `[1 3; 0 5]`, B = `[2 −1; 1 1]`. A·B = `[5 2; 5 5]`, aber B·A = `[2 1; 1 8]`. Also A·B ≠ B·A: Das Kommutativgesetz gilt für Matrizen nicht.
- **2.08** Addition/Subtraktion: komponentenweise, nur bei gleichem Format. Multiplikation: Zeile mal Spalte, nur wenn Spaltenanzahl der 1. = Zeilenanzahl der 2. Matrix.
- **2.09** (5×3) · (3×4) = eine 5×4-Matrix mit 5 Zeilen und 4 Spalten.
- **2.10** A·B, B·A, A², B² berechnen, falls möglich.  
  a) A = `[1 1; 1 1]`, B = `[2 4; 1 3]`: A·B = `[3 7; 3 7]`, B·A = `[6 6; 4 4]`, A² = `[2 2; 2 2]`, B² = `[8 20; 5 13]`.  
  b) A = `[2 5; 7 1; 0 8]` (3×2), B = `[5 3; 4 3]` (2×2): A·B = `[30 21; 39 24; 32 24]`. B·A existiert nicht (2 Spalten, 3 Zeilen). A² existiert nicht (nicht quadratisch). B² = `[37 24; 32 21]`.  
  c) A = `[1 0 0; 0 1 0; 0 0 1]` (3×3), B = `[90 12 33; 45 10 35]` (2×3): A·B existiert nicht (3 ≠ 2). B·A = `[90 12 33; 45 10 35]` (bleibt gleich). A² = A. B² existiert nicht.
  ```
  A = [1 0 0]
      [0 1 0]
      [0 0 1]

  (3×3), B = [90 12 33]
             [45 10 35]

  = [90 12 33]
    [45 10 35]
  ```
  d) A = `[1 3; 5 7; 9 11]` (3×2), B = `[10 8 6; 4 2 0]` (2×3): A·B = `[22 14 6; 78 54 30; 134 94 54]` (3×3), B·A = `[104 152; 14 26]` (2×2). A², B² existieren nicht.
- **2.11** a) `[2 −3; −5 1]` · (4, −7)ᵀ = (29, −27)ᵀ. b) `[4 1; 0 5; −3 6]` · (6, −1)ᵀ = (23, −5, −24)ᵀ. c) (−6 2) · (4, 1)ᵀ = (−22) bzw. −22. d) `[1 3 1; 2 −1 5; 0 0 6]` · (−2, 1, 3)ᵀ = (4, 10, 18)ᵀ.
  ```
  [ 2 −3]
  [−5  1]

  [ 4 1]
  [ 0 5]
  [−3 6]

  [1  3 1]
  [2 −1 5]
  [0  0 6]
  ```
- **2.12** a) `[2 −6; −1/3 1]` · (x, y)ᵀ = (2x − 6y, −x/3 + y)ᵀ. b) `[5 0 1; −1 1 3; 6 2 4]` · (x₁, x₂, x₃)ᵀ = (5x₁ + x₃, −x₁ + x₂ + 3x₃, 6x₁ + 2x₂ + 4x₃)ᵀ. (Matrix mal Variablenvektor ergibt die linken Seiten eines Gleichungssystems.)
  ```
  [   2 −6]
  [−1/3  1]

  [ 5 0 1]
  [−1 1 3]
  [ 6 2 4]
  ```
- **2.13** A = `[1 x; 2 3]`, B = `[1 1; 1 2]`, x so bestimmen, dass A·B = B·A.
  ```
  A = [1 x]
      [2 3]

  B = [1 1]
      [1 2]
  ```
  A·B = `[1 + x, 1 + 2x; 5, 8]`
  ```
  A·B = [ 1 + x, 1 + 2x]
        [5, 8          ]
  ```
  B·A = `[3, x + 3; 5, x + 6]`
  ```
  B·A = [3, x + 3]
        [5, x + 6]
  ```
  Vergleichen: 1 + x = 3 → x = 2; 1 + 2x = x + 3 → x = 2; 8 = x + 6 → x = 2. Also x = 2.
- **2.15** C ist 4×3, D ist 2×3, E quadratisch; A·(B − C) = E·D. E·D braucht E mit 2 Spalten → E ist 2×2, E·D ist 2×3. B − C braucht B = 4×3. A·(4×3) = 2×3 → A ist 2×4.
- **2.16** Nächtigungen (Zeilen Jänner–März; Spalten Standard, Business, Suite) mal Preisvektor (69, 89, 139)ᵀ: `[913 1286 52; 663 1403 42; 834 1370 50]` · (69, 89, 139)ᵀ = (184 679, 176 452, 186 426)ᵀ. Umsatz: Jänner 184.679 €, Februar 176.452 €, März 186.426 €.
  ```
  [913 1286 52]
  [663 1403 42]
  [834 1370 50]
  ```
- **2.17** Catering: Preise P (Zeilen C₁–C₅; Spalten Brötchen, Kuchen, Sekt) = `[0,99 1,89 2,80; 1,45 1,45 2,79; 1,00 1,50 3,00; 1,19 1,69 2,79; 1,29 1,59 3,10]`; Mengen Q (Zeilen Brötchen, Kuchen, Sekt; Spalten S₁–S₄) = `[120 200 50 120; 80 150 40 0; 200 360 60 80]`. P · Q (5×4), Kosten in €:
  ```
  = [0,99 1,89 2,80]
    [1,45 1,45 2,79]
    [1,00 1,50 3,00]
    [1,19 1,69 2,79]
    [1,29 1,59 3,10]

  = [120 200 50 120]
    [ 80 150 40   0]
    [200 360 60  80]
  ```

| | S₁ | S₂ | S₃ | S₄ | sum |
|---|---|---|---|---|---|
| C₁ | **830** | **1489,50** | 293,10 | **342,80** | **2955,40** |
| C₂ | 848 | 1511,90 | 297,90 | 397,20 | 3055 |
| C₃ | 840 | 1505 | **290** | 360 | 2995 |
| C₄ | 836 | 1495,90 | 294,50 | 366 | 2992,40 |
| C₅ | 902 | 1612,50 | 314,10 | 402,80 | 3231,40 |

| | S₁ | S₂ | S₃ | S₄ | Summe |
|---|---|---|---|---|---|
| C₁ | **830** | **1489,50** | 293,10 | **342,80** | **2955,40** |
| C₂ | 848 | 1511,90 | 297,90 | 397,20 | 3055 |
| C₃ | 840 | 1505 | **290** | 360 | 2995 |
| C₄ | 836 | 1495,90 | 294,50 | 366 | 2992,40 |
| C₅ | 902 | 1612,50 | 314,10 | 402,80 | 3231,40 |

  Cheapest per site: C₁ for S₁, S₂, S₄; C₃ for S₃. One supplier for all: C₁ (€ 2.955,40).
- **2.46** `[4 −1; −3 0; □ 4; 3 1]` (4×2), `[4 −9; 8 □]` (2×2), `[1 2 −3 4; 5 −6 □ 10]` (2×4). Only (2×4) · (4×2) = 2×2 fits: `[1 2 −3 4; 5 −6 c 10]` · `[4 −1; −3 0; a 4; 3 1]` = `[4 −9; 8 b]`.  
  Row 1 · column 1: 4 − 6 − 3a + 12 = 4 → a = 2  
  Row 2 · column 1: 20 + 18 + 2c + 30 = 8 → c = −30  
  Row 2 · column 2: −5 + 0 + 4c + 10 = 5 − 120 → b = −115  
  Check row 1 · column 2: −1 + 0 − 12 + 4 = −9 ✓
- **2.47** a) `[1 2 3; 4 5 6; 7 8 9]` · `[1 5 −3; −2 −10 6; 1 5 −3]` = zero matrix. b) e.g. A = `[1 1; 1 1]`, B = `[1 −1; −1 1]`: A·B = `[0 0; 0 0]`. c) No: for real numbers a·b = 0 only if a = 0 or b = 0. For matrices this rule does not hold.
- **2.48** a) (x y)·(x, y)ᵀ = x² + y². b) (x y)·`[1 1; 1 1]`·(x, y)ᵀ = x² + 2xy + y² = (x + y)². c) with `[1 3/2; 3/2 2]`: x² + 3xy + 2y². d) with `[a b; b c]`: ax² + 2bxy + cy².
  ```
  [1 1]
  [1 1]

  [  1 3/2]
  [3/2   2]

  [a b]
  [b c]
  ```
- **2.50** p = (1,29 11,99) (row vector), x = (7, 3)ᵀ (column vector): p · x = 9,03 + 35,97 = 45. Yannick pays € 45 in total.
- **2.55** (2,90 4,80) · `[15 18; 17 20]` = (125,10 148,20): revenue from banana splits € 125,10, from strawberry sundaes € 148,20.
  ```
  [15 18]
  [17 20]
  ```

  Günstigster pro Standort: C₁ für S₁, S₂, S₄; C₃ für S₃. Ein Anbieter für alle: C₁ (2.955,40 €).
- **2.46** `[4 −1; −3 0; □ 4; 3 1]` (4×2), `[4 −9; 8 □]` (2×2), `[1 2 −3 4; 5 −6 □ 10]` (2×4). Nur (2×4) · (4×2) = 2×2 passt: `[1 2 −3 4; 5 −6 c 10]` · `[4 −1; −3 0; a 4; 3 1]` = `[4 −9; 8 b]`.  
  Zeile 1 · Spalte 1: 4 − 6 − 3a + 12 = 4 → a = 2  
  Zeile 2 · Spalte 1: 20 + 18 + 2c + 30 = 8 → c = −30  
  Zeile 2 · Spalte 2: −5 + 0 + 4c + 10 = 5 − 120 → b = −115  
  Probe Zeile 1 · Spalte 2: −1 + 0 − 12 + 4 = −9 ✓
- **2.47** a) `[1 2 3; 4 5 6; 7 8 9]` · `[1 5 −3; −2 −10 6; 1 5 −3]` = Nullmatrix. b) z. B. A = `[1 1; 1 1]`, B = `[1 −1; −1 1]`: A·B = `[0 0; 0 0]`. c) Nein: Bei reellen Zahlen ist a·b = 0 nur, wenn a = 0 oder b = 0. Bei Matrizen gilt diese Regel nicht.
- **2.48** a) (x y)·(x, y)ᵀ = x² + y². b) (x y)·`[1 1; 1 1]`·(x, y)ᵀ = x² + 2xy + y² = (x + y)². c) mit `[1 3/2; 3/2 2]`: x² + 3xy + 2y². d) mit `[a b; b c]`: ax² + 2bxy + cy².
  ```
  [1 1]
  [1 1]

  [  1 3/2]
  [3/2   2]

  [a b]
  [b c]
  ```
- **2.50** p = (1,29 11,99) (Zeilenvektor), x = (7, 3)ᵀ (Spaltenvektor): p · x = 9,03 + 35,97 = 45. Yannick zahlt insgesamt 45 €.
- **2.55** (2,90 4,80) · `[15 18; 17 20]` = (125,10 148,20): Einnahmen aus Bananensplits 125,10 €, aus Erdbeerbechern 148,20 €.
  ```
  [15 18]
  [17 20]
  ```

## ✅ Self-check / Selbsttest

**English:** Can you do these without looking?

- ☐ I can check formats (m×n)·(n×p) and name the format of the result.
- ☐ I can multiply two matrices with the Falk scheme.
- ☐ I can multiply a matrix with a column vector or a row vector with a matrix.
- ☐ I can read a result element in context (protein in mix M₁, cost at a site).

**Deutsch:** Kannst du das ohne Nachschauen?

- ☐ Ich kann Formate (m×n)·(n×p) prüfen und das Format des Ergebnisses nennen.
- ☐ Ich kann zwei Matrizen mit dem Falk-Schema multiplizieren.
- ☐ Ich kann eine Matrix mit einem Spaltenvektor oder einen Zeilenvektor mit einer Matrix multiplizieren.
- ☐ Ich kann ein Ergebnis im Kontext deuten (Eiweiß in Mischung M₁, Kosten an einem Standort).

---

**Navigation:**
- ← Previous: Open file `06_Matrix_Addition_Subtraction.md`
- → Next: Continue to file `08_Gozintographs_Production.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
