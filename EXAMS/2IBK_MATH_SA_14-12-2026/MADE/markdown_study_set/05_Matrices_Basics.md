**Navigation:**
- ← Previous: Open file `04_Modelling_Mixture_Rate_Motion.md`
- → Next: Continue to file `06_Matrix_Addition_Subtraction.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 05 Matrices Basics

# 05 Matrizen: Grundlagen

## 📑 Contents / Inhalt

- [💡 Concept / Konzept: Matrices Basics / Matrizen: Grundlagen](#-concept--konzept-matrices-basics--matrizen-grundlagen)
- [✅ Self-check / Selbsttest](#-self-check--selbsttest)

💡 **KEY POINT:** A matrix is a rectangle of numbers. Rows first, columns second: a₁₂ is row 1, column 2. An m×n matrix has m rows and n columns. The transposed matrix Aᵀ swaps rows and columns.

💡 **KEY POINT (Deutsch):** Eine Matrix ist ein Zahlenrechteck. Zuerst Zeile, dann Spalte: a₁₂ steht in Zeile 1, Spalte 2. Eine m×n-Matrix hat m Zeilen und n Spalten. Die transponierte Matrix Aᵀ vertauscht Zeilen und Spalten.

## 💡 Concept / Konzept: Matrices Basics / Matrizen: Grundlagen

> **DEFINITION:** A **matrix (Matrix, plural Matrizen)** is a rectangular arrangement of numbers.
> - **Elements (Elemente / Komponenten):** the single entries. a₁₂ is the element in **row 1, column 2**. Always: first row, then column (zuerst Zeilen, später Spalten).
> - **Format (Format / Größe):** a matrix with m rows and n columns is an **m×n matrix**. A 1×1 matrix can be seen as a number.
> - **Square matrix (quadratische Matrix):** same number of rows and columns.
> - **Vectors (Vektoren):** matrices with only one row (**row vector, Zeilenvektor**) or only one column (**column vector, Spaltenvektor**).
> - **Transposed matrix (transponierte Matrix) Aᵀ:** swap rows and columns. Row 1 of A becomes column 1 of Aᵀ. An m×n matrix becomes n×m.
> - Matrices are named with bold capital letters (A, B), vectors with bold small letters (a, b) or with an arrow.

> **DEFINITION:** Eine **Matrix** (Mehrzahl **Matrizen**) ist eine rechteckige Anordnung von Zahlen.
> - **Elemente (Komponenten):** die einzelnen Einträge. a₁₂ ist das Element in **Zeile 1, Spalte 2**. Immer: zuerst Zeilen, später Spalten.
> - **Format (Größe):** Eine Matrix mit m Zeilen und n Spalten heißt **m×n-Matrix**. Eine 1×1-Matrix kann man als Zahl auffassen.
> - **Quadratische Matrix:** gleich viele Zeilen und Spalten.
> - **Vektoren:** Matrizen mit nur einer Zeile (**Zeilenvektor**) oder nur einer Spalte (**Spaltenvektor**).
> - **Transponierte Matrix Aᵀ:** Zeilen und Spalten vertauschen. Zeile 1 von A wird Spalte 1 von Aᵀ. Aus einer m×n-Matrix wird eine n×m-Matrix.
> - Matrizen bezeichnet man mit fetten Großbuchstaben (A, B), Vektoren mit fetten Kleinbuchstaben (a, b) oder mit Pfeil.

### 🧮 Worked examples / Musterbeispiele

**Example / Übung – book p. 30:** A = `[2 5 3; 0 6 9]` is a 2×3 matrix.
```
A = [2 5 3]
    [0 6 9]
```
- a₁₂ = 5, a₂₁ = 0
- Row vectors: (2 5 3) and (0 6 9)
- Column vectors: (2, 0)ᵀ, (5, 6)ᵀ, (3, 9)ᵀ
- Aᵀ = `[2 0; 5 6; 3 9]` (3×2)
  ```
  Aᵀ = [2 0]
       [5 6]
       [3 9]
  ```

**Beispiel / Übung – Buch S. 30:** A = `[2 5 3; 0 6 9]` ist eine 2×3-Matrix.
```
A = [2 5 3]
    [0 6 9]
```
- a₁₂ = 5, a₂₁ = 0
- Zeilenvektoren: (2 5 3) und (0 6 9)
- Spaltenvektoren: (2, 0)ᵀ, (5, 6)ᵀ, (3, 9)ᵀ
- Aᵀ = `[2 0; 5 6; 3 9]` (3×2)
  ```
  Aᵀ = [2 0]
       [5 6]
       [3 9]
  ```

📊 **Diagram (described):**

- general matrix A with elements a₁₁ … a_mn.
- Curly braces over the columns ("1.
- Spalte", "2.
- Spalte", "n-te Spalte") and next to the rows ("1.
- Zeile" … "m-te Zeile").
- Highlight a₁₂ with the note "Zeile 1, Spalte 2".

📊 **Diagramm (Beschreibung):**

- allgemeine Matrix A mit den Elementen a₁₁ … a_mn.
- Geschwungene Klammern über den Spalten („1.
- Spalte", „2.
- Spalte", „n-te Spalte") und neben den Zeilen („1.
- Zeile" … „m-te Zeile"). a₁₂ hervorheben mit dem Hinweis „Zeile 1, Spalte 2".

⚡ **EXAM TIP:** Typical question: "Give the format, a₁₂ and a₃₁, all row and column vectors, and Aᵀ." If the row or column does not exist, write "a₃₁ does not exist" (existiert nicht).

⚡ **PRÜFUNGSTIPP:** Typische Frage: „Gib das Format, a₁₂ und a₃₁, alle Zeilen- und Spaltenvektoren und Aᵀ an." Gibt es die Zeile oder Spalte nicht, schreib „a₃₁ existiert nicht".

### 📝 Exercises with full solutions / Übungen mit Lösungen

**Practice – Aufgabe 2.02 (verified):**
- a) A = `[3 5; 7 0; −2 1]`: format 3×2; a₁₂ = 5, a₃₁ = −2; rows (3 5), (7 0), (−2 1); columns (3, 7, −2)ᵀ, (5, 0, 1)ᵀ; Aᵀ = `[3 7 −2; 5 0 1]`.
  ```
  A = [ 3 5]
      [ 7 0]
      [−2 1]

  = [3 7 −2]
    [5 0  1]
  ```
- b) A = `[2; 4; 3]` (column vector): format 3×1; a₁₂ does not exist, a₃₁ = 3; rows (2), (4), (3); one column (2, 4, 3)ᵀ; Aᵀ = (2 4 3).
  ```
  A = [2]
      [4]
      [3]
  ```
- c) A = `[1 7 −1 3; 0 0 1 5; 6 0 0 1]`: format 3×4; a₁₂ = 7, a₃₁ = 6; rows (1 7 −1 3), (0 0 1 5), (6 0 0 1); columns (1, 0, 6)ᵀ, (7, 0, 0)ᵀ, (−1, 1, 0)ᵀ, (3, 5, 1)ᵀ; Aᵀ = `[1 0 6; 7 0 0; −1 1 0; 3 5 1]`.
  ```
  A = [1 7 −1 3]
      [0 0  1 5]
      [6 0  0 1]

  = [ 1 0 6]
    [ 7 0 0]
    [−1 1 0]
    [ 3 5 1]
  ```
- d) A = (0 6 9) (row vector): format 1×3; a₁₂ = 6, a₃₁ does not exist; Aᵀ = `[0; 6; 9]`.
  ```
  = [0]
    [6]
    [9]
  ```

**Übung – Aufgabe 2.02 (überprüft):**
- a) A = `[3 5; 7 0; −2 1]`: Format 3×2; a₁₂ = 5, a₃₁ = −2; Zeilen (3 5), (7 0), (−2 1); Spalten (3, 7, −2)ᵀ, (5, 0, 1)ᵀ; Aᵀ = `[3 7 −2; 5 0 1]`.
  ```
  A = [ 3 5]
      [ 7 0]
      [−2 1]

  = [3 7 −2]
    [5 0  1]
  ```
- b) A = `[2; 4; 3]` (Spaltenvektor): Format 3×1; a₁₂ existiert nicht, a₃₁ = 3; Zeilen (2), (4), (3); eine Spalte (2, 4, 3)ᵀ; Aᵀ = (2 4 3).
  ```
  A = [2]
      [4]
      [3]
  ```
- c) A = `[1 7 −1 3; 0 0 1 5; 6 0 0 1]`: Format 3×4; a₁₂ = 7, a₃₁ = 6; Zeilen (1 7 −1 3), (0 0 1 5), (6 0 0 1); Spalten (1, 0, 6)ᵀ, (7, 0, 0)ᵀ, (−1, 1, 0)ᵀ, (3, 5, 1)ᵀ; Aᵀ = `[1 0 6; 7 0 0; −1 1 0; 3 5 1]`.
  ```
  A = [1 7 −1 3]
      [0 0  1 5]
      [6 0  0 1]

  = [ 1 0 6]
    [ 7 0 0]
    [−1 1 0]
    [ 3 5 1]
  ```
- d) A = (0 6 9) (Zeilenvektor): Format 1×3; a₁₂ = 6, a₃₁ existiert nicht; Aᵀ = `[0; 6; 9]`.
  ```
  = [0]
    [6]
    [9]
  ```

## ✅ Self-check / Selbsttest

**English:** Can you do these without looking?

- ☐ I can give the format m×n of a matrix.
- ☐ I can read an element aᵢⱼ and say when it does not exist.
- ☐ I can list all row vectors and column vectors.
- ☐ I can write the transposed matrix Aᵀ and give its format.

**Deutsch:** Kannst du das ohne Nachschauen?

- ☐ Ich kann das Format m×n einer Matrix angeben.
- ☐ Ich kann ein Element aᵢⱼ ablesen und sagen, wann es nicht existiert.
- ☐ Ich kann alle Zeilen- und Spaltenvektoren angeben.
- ☐ Ich kann die transponierte Matrix Aᵀ schreiben und ihr Format angeben.

---

**Navigation:**
- ← Previous: Open file `04_Modelling_Mixture_Rate_Motion.md`
- → Next: Continue to file `06_Matrix_Addition_Subtraction.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
