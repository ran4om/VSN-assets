**Navigation:**
- ← Previous: Open file `05_Matrices_Basics.md`
- → Next: Continue to file `07_Matrix_Multiplication.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 06 Matrix Addition and Subtraction

# 06 Addition und Subtraktion von Matrizen

## 📑 Contents / Inhalt

- [💡 Concept / Konzept: Matrix Addition and Subtraction / Addition und Subtraktion von Matrizen](#-concept--konzept-matrix-addition-and-subtraction--addition-und-subtraktion-von-matrizen)
- [✅ Self-check / Selbsttest](#-self-check--selbsttest)

💡 **KEY POINT:** Add and subtract only matrices of the same format, element by element. r · A multiplies every element. 1,4 · A means 40 % more, 0,9 · A means 10 % less.

💡 **KEY POINT (Deutsch):** Addiere und subtrahiere nur Matrizen gleichen Formats, komponentenweise. r · A multipliziert jedes Element. 1,4 · A bedeutet 40 % mehr, 0,9 · A bedeutet 10 % weniger.

## 💡 Concept / Konzept: Matrix Addition and Subtraction / Addition und Subtraktion von Matrizen

> **DEFINITION:** Two matrices of the **same format** m×n are added or subtracted **element by element (komponentenweise)**: (A ± B)ᵢⱼ = aᵢⱼ ± bᵢⱼ. The result has the same format.
> - **Scalar multiplication (Skalarmultiplikation, Multiplikation mit einer Zahl):** r · A multiplies **every** element by the number r.

> **DEFINITION:** Zwei Matrizen **gleichen Formats** m×n werden **komponentenweise** (Element für Element) addiert bzw. subtrahiert: (A ± B)ᵢⱼ = aᵢⱼ ± bᵢⱼ. Das Ergebnis hat dasselbe Format.
> - **Skalarmultiplikation (Multiplikation einer Matrix mit einer Zahl):** r · A multipliziert **jedes** Element mit der Zahl r.

⚡ **EXAM TIP:** Before adding, check the formats. A 2×3 matrix and a 3×2 matrix cannot be added. In word problems: 1,4 · A means "40 % more", 0,9 · A means "10 % less".

⚡ **PRÜFUNGSTIPP:** Vor dem Addieren das Format prüfen. Eine 2×3- und eine 3×2-Matrix kann man nicht addieren. In Textaufgaben: 1,4 · A heißt „um 40 % mehr", 0,9 · A heißt „um 10 % weniger".

### 🧮 Worked examples / Musterbeispiele

**Example / Übung – introduction p. 30 (eggs, in boxes of 10):** orders of four branches (Filiale 1–4) by weight class M, L, XL.
- Week 1: W₁ = `[10 5 5 0; 25 10 15 10; 5 5 5 10]`
  ```
  W₁ = [10  5  5  0]
       [25 10 15 10]
       [ 5  5  5 10]
  ```
- Week 2: W₂ = `[10 5 10 15; 15 20 20 5; 10 5 5 5]`
  ```
  W₂ = [10  5 10 15]
       [15 20 20  5]
       [10  5  5  5]
  ```
- Total of both weeks: W₁ + W₂ = `[20 10 15 15; 40 30 35 15; 15 10 10 15]`
  ```
  W₁ + W₂ = [20 10 15 15]
            [40 30 35 15]
            [15 10 10 15]
  ```
- Week 3, 40 % more than week 2: 1,4 · W₂ = `[14 7 14 21; 21 28 28 7; 14 7 7 7]`
  ```
  1,4 · W₂ = [14  7 14 21]
             [21 28 28  7]
             [14  7  7  7]
  ```
- The book also shows this with technology (Musterbeispiel 2.01: TI-8x via MATRX → EDIT, or GeoGebra with A+B and 1.4*B).

**Beispiel / Übung – Einführung S. 30 (Eier, in 10er-Kartons):** Bestellungen von vier Filialen (Filiale 1–4) nach Gewichtsklassen M, L, XL.
- Woche 1: W₁ = `[10 5 5 0; 25 10 15 10; 5 5 5 10]`
  ```
  W₁ = [10  5  5  0]
       [25 10 15 10]
       [ 5  5  5 10]
  ```
- Woche 2: W₂ = `[10 5 10 15; 15 20 20 5; 10 5 5 5]`
  ```
  W₂ = [10  5 10 15]
       [15 20 20  5]
       [10  5  5  5]
  ```
- Gesamtbestellung beider Wochen: W₁ + W₂ = `[20 10 15 15; 40 30 35 15; 15 10 10 15]`
  ```
  W₁ + W₂ = [20 10 15 15]
            [40 30 35 15]
            [15 10 10 15]
  ```
- Woche 3, um 40 % mehr als Woche 2: 1,4 · W₂ = `[14 7 14 21; 21 28 28 7; 14 7 7 7]`
  ```
  1,4 · W₂ = [14  7 14 21]
             [21 28 28  7]
             [14  7  7  7]
  ```
- Das Buch zeigt das auch mit Technologie (Musterbeispiel 2.01: TI-8x über MATRX → EDIT, oder GeoGebra mit A+B und 1.4*B).

### 📝 Exercises with full solutions / Übungen mit Lösungen

**Practice tasks (book p. 31), verified:**
- **2.03** A = `[7 3 −3; 1 0 2]`, B = `[1 −1 2; 3 0 −4]`.
  ```
  A = [7 3 −3]
      [1 0  2]

  B = [1 −1  2]
      [3  0 −4]
  ```
  a) 4A = `[28 12 −12; 4 0 8]`
  ```
  4A = [28 12 −12]
       [ 4  0   8]
  ```
  b) ½A = `[3,5 1,5 −1,5; 0,5 0 1]`
  ```
  ½A = [3,5 1,5 −1,5]
       [0,5   0    1]
  ```
  c) A − B = `[6 4 −5; −2 0 6]`
  ```
  A − B = [ 6 4 −5]
          [−2 0  6]
  ```
  d) 2A + 3B = `[17 3 0; 11 0 −8]`
  ```
  2A + 3B = [17 3  0]
            [11 0 −8]
  ```
  e) 3A − ⅓B = `[62/3 28/3 −29/3; 2 0 22/3]` ≈ `[20,67 9,33 −9,67; 2 0 7,33]`
  ```
  3A − ⅓B = [62/3 28/3 −29/3]
            [   2    0  22/3]

  ≈ [20,67 9,33 −9,67]
    [    2    0  7,33]
  ```
  f) 1,15 · (A + B) = 1,15 · `[8 2 −1; 4 0 −2]` = `[9,2 2,3 −1,15; 4,6 0 −2,3]`
  ```
  [8 2 −1]
  [4 0 −2]

  = [9,2 2,3 −1,15]
    [4,6   0  −2,3]
  ```
- **2.04** p = (p₁, p₂, p₃)ᵀ: prices of trousers, dress, scarf. a) 0,9 · p: prices after a 10 % discount. b) p − (10, 10, 10)ᵀ: prices after € 10 off each. c) p = (p₁, 2p₁, p₃)ᵀ: the dress costs twice as much as the trousers.
- **2.05** Sofas "Heaven" and "Una" in white, black, red. Linz: L = `[38 25; 102 47; 77 34]`; Steyr: S = `[42 33; 36 15; 24 26]`.
  ```
  L = [ 38 25]
      [102 47]
      [ 77 34]

  S = [42 33]
      [36 15]
      [24 26]
  ```
  a) L + S = `[80 58; 138 62; 101 60]`: sales of each model in both shops together.
  ```
  L + S = [ 80 58]
          [138 62]
          [101 60]
  ```
  b) L − S = `[−4 −8; 66 32; 53 8]`. Row 1, column 2: −8 → Linz sold 8 white "Una" sofas fewer than Steyr.
  ```
  L − S = [−4 −8]
          [66 32]
          [53  8]
  ```
  c) Linz +15 %: 1,15 · L = `[43,7 28,75; 117,3 54,05; 88,55 39,1]` ≈ `[44 29; 117 54; 89 39]`.
  ```
  1,15 · L = [ 43,7 28,75]
             [117,3 54,05]
             [88,55  39,1]

  ≈ [ 44 29]
    [117 54]
    [ 89 39]
  ```
  d) 1,3 · S − S = 0,3 · S: how many more sofas of each model Steyr should sell in quarter 2 than in quarter 1.
- **2.14** Fill in the missing elements: a) `[3 □; □ −2]` · (1, −8)ᵀ = (3, 21)ᵀ. Row 1: 3 − 8·□ = 3 → □ = 0. Row 2: □ + 16 = 21 → □ = 5. Matrix `[3 0; 5 −2]`. b) `[4 □; □ 4]` · `[2 6; −3 −6]` = `[11 □; −6 □]`. 8 − 3□ = 11 → □ = −1; 2□ − 12 = −6 → □ = 3. Full result: `[4 −1; 3 4]` · `[2 6; −3 −6]` = `[11 30; −6 −6]`.

**Übungsaufgaben (Buch S. 31), überprüft:**
- **2.03** A = `[7 3 −3; 1 0 2]`, B = `[1 −1 2; 3 0 −4]`.
  ```
  A = [7 3 −3]
      [1 0  2]

  B = [1 −1  2]
      [3  0 −4]
  ```
  a) 4A = `[28 12 −12; 4 0 8]`
  ```
  4A = [28 12 −12]
       [ 4  0   8]
  ```
  b) ½A = `[3,5 1,5 −1,5; 0,5 0 1]`
  ```
  ½A = [3,5 1,5 −1,5]
       [0,5   0    1]
  ```
  c) A − B = `[6 4 −5; −2 0 6]`
  ```
  A − B = [ 6 4 −5]
          [−2 0  6]
  ```
  d) 2A + 3B = `[17 3 0; 11 0 −8]`
  ```
  2A + 3B = [17 3  0]
            [11 0 −8]
  ```
  e) 3A − ⅓B = `[62/3 28/3 −29/3; 2 0 22/3]` ≈ `[20,67 9,33 −9,67; 2 0 7,33]`
  ```
  3A − ⅓B = [62/3 28/3 −29/3]
            [   2    0  22/3]

  ≈ [20,67 9,33 −9,67]
    [    2    0  7,33]
  ```
  f) 1,15 · (A + B) = 1,15 · `[8 2 −1; 4 0 −2]` = `[9,2 2,3 −1,15; 4,6 0 −2,3]`
  ```
  [8 2 −1]
  [4 0 −2]

  = [9,2 2,3 −1,15]
    [4,6   0  −2,3]
  ```
- **2.04** p = (p₁, p₂, p₃)ᵀ: Preise von Hose, Kleid, Schal. a) 0,9 · p: Preise nach 10%iger Verbilligung. b) p − (10, 10, 10)ᵀ: Preise nach je 10 € Rabatt. c) p = (p₁, 2p₁, p₃)ᵀ: Das Kleid kostet doppelt so viel wie die Hose.
- **2.05** Sofas „Heaven" und „Una" in weiß, schwarz, rot. Linz: L = `[38 25; 102 47; 77 34]`; Steyr: S = `[42 33; 36 15; 24 26]`.
  ```
  L = [ 38 25]
      [102 47]
      [ 77 34]

  S = [42 33]
      [36 15]
      [24 26]
  ```
  a) L + S = `[80 58; 138 62; 101 60]`: Verkaufszahlen jedes Modells in beiden Filialen zusammen.
  ```
  L + S = [ 80 58]
          [138 62]
          [101 60]
  ```
  b) L − S = `[−4 −8; 66 32; 53 8]`. 1. Zeile, 2. Spalte: −8 → In Linz wurden um 8 Sofas „Una weiß" weniger verkauft als in Steyr.
  ```
  L − S = [−4 −8]
          [66 32]
          [53  8]
  ```
  c) Linz +15 %: 1,15 · L = `[43,7 28,75; 117,3 54,05; 88,55 39,1]` ≈ `[44 29; 117 54; 89 39]`.
  ```
  1,15 · L = [ 43,7 28,75]
             [117,3 54,05]
             [88,55  39,1]

  ≈ [ 44 29]
    [117 54]
    [ 89 39]
  ```
  d) 1,3 · S − S = 0,3 · S: wie viele Sofas jedes Modells Steyr im 2. Quartal mehr verkaufen soll als im 1. Quartal.
- **2.14** Fehlende Komponenten ergänzen: a) `[3 □; □ −2]` · (1, −8)ᵀ = (3, 21)ᵀ. Zeile 1: 3 − 8·□ = 3 → □ = 0. Zeile 2: □ + 16 = 21 → □ = 5. Matrix `[3 0; 5 −2]`. b) `[4 □; □ 4]` · `[2 6; −3 −6]` = `[11 □; −6 □]`. 8 − 3□ = 11 → □ = −1; 2□ − 12 = −6 → □ = 3. Ganz: `[4 −1; 3 4]` · `[2 6; −3 −6]` = `[11 30; −6 −6]`.

## ✅ Self-check / Selbsttest

**English:** Can you do these without looking?

- ☐ I check the formats before I add or subtract.
- ☐ I can calculate A + B, A − B and r · A, also combined like 2A + 3B.
- ☐ I can turn a percent change into a factor (1,15 · L, 0,9 · p).
- ☐ I can read a result element in context (e.g. −8 means Linz sold 8 fewer).

**Deutsch:** Kannst du das ohne Nachschauen?

- ☐ Ich prüfe vor dem Addieren oder Subtrahieren die Formate.
- ☐ Ich kann A + B, A − B und r · A berechnen, auch kombiniert wie 2A + 3B.
- ☐ Ich kann eine prozentuelle Änderung in einen Faktor übersetzen (1,15 · L, 0,9 · p).
- ☐ Ich kann ein Ergebnis im Kontext deuten (z. B. −8 heißt: Linz hat 8 weniger verkauft).

---

**Navigation:**
- ← Previous: Open file `05_Matrices_Basics.md`
- → Next: Continue to file `07_Matrix_Multiplication.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
