**Navigation:**
- ← Previous: Open file `07_Matrix_Multiplication.md`
- → Next: none, this is the last topic. Continue with the self-check below, then go back to the Master Guide
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 08 Gozintographs and Production Processes

# 08 Gozintographen und Produktionsprozesse

## 📑 Contents / Inhalt

- [💡 Concept / Konzept: Gozintographs and Production Processes / Gozintographen und Produktionsprozesse](#-concept--konzept-gozintographs-and-production-processes--gozintographen-und-produktionsprozesse)
- [✅ Self-check / Selbsttest](#-self-check--selbsttest)

💡 **KEY POINT:** Multiply from left to right along the arrows: raw materials, intermediate products, end products, demand. V = V₁ · V₂ gives raw material per end product. V · n gives the raw material for the whole order.

💡 **KEY POINT (Deutsch):** Multipliziere von links nach rechts entlang der Pfeile: Rohstoffe, Zwischenprodukte, Endprodukte, Nachfrage. V = V₁ · V₂ gibt Rohstoff je Endprodukt. V · n gibt den Rohstoffbedarf der ganzen Bestellung.

## 💡 Concept / Konzept: Gozintographs and Production Processes / Gozintographen und Produktionsprozesse

> **DEFINITION:** Products are often made in stages: **raw materials / parts (Rohstoffe / Bestandteile)** → **intermediate products (Zwischenprodukte)** → **end products (Endprodukte)**. Three ways to show this:
> - **Gozintograph (Gozintograph = Verflechtungsdiagramm):** boxes for the products, arrows "goes into" with the quantity needed for **one** piece of the target. The name is a pun on English "goes into".
> - **Table (Tabelle):** rows "von" (from), columns "zu" (to).
> - **Interconnection matrix (Verflechtungsmatrix = Produktionsmatrix) V:** the table without headings. V₁: raw materials → intermediate products, V₂: intermediate products → end products. Rows = inputs, columns = outputs. A missing arrow is a 0.
> - **Total interconnection matrix (Verflechtungsmatrix der gesamten Produktion):** V = V₁ · V₂. Element vᵢⱼ = amount of raw material i in **one** end product j.
> - **Demand vector (Nachfragevektor) n:** column vector with the ordered number of each end product.
> - **Requirement vector (Bedarfsvektor):** V₁ · V₂ · n = amount of every raw material for the whole order. V₂ · n = number of intermediate products needed.
> - **Prices:** with a price **row** vector p of the raw materials: p · V₁ = cost of each intermediate product, p · V₁ · V₂ = material cost of each end product.

> **DEFINITION:** Produkte entstehen oft in Stufen: **Rohstoffe / Bestandteile** → **Zwischenprodukte** → **Endprodukte**. Drei Darstellungen:
> - **Gozintograph (= Verflechtungsdiagramm):** Kästchen für die Produkte, Pfeile „geht in" mit der Stückzahl bzw. Menge für **ein** Stück des Zielprodukts. Der Name ist ein Wortspiel aus dem englischen „goes into".
> - **Tabelle:** Zeilen „von", Spalten „zu".
> - **Verflechtungsmatrix (= Produktionsmatrix) V:** die Tabelle ohne Überschriften. V₁: Rohstoffe → Zwischenprodukte, V₂: Zwischenprodukte → Endprodukte. Zeilen = Eingänge, Spalten = Ausgänge. Fehlt ein Pfeil, steht 0.
> - **Verflechtungsmatrix der gesamten Produktion:** V = V₁ · V₂. Element vᵢⱼ = Menge von Rohstoff i in **einem** Endprodukt j.
> - **Nachfragevektor n:** Spaltenvektor mit den bestellten Stückzahlen der Endprodukte.
> - **Bedarfsvektor:** V₁ · V₂ · n = benötigte Menge jedes Rohstoffs für den ganzen Auftrag. V₂ · n = benötigte Zwischenprodukte.
> - **Preise:** Mit einem Preis-**Zeilen**vektor p der Rohstoffe gilt: p · V₁ = Kosten jedes Zwischenprodukts, p · V₁ · V₂ = Materialkosten jedes Endprodukts.

⚡ **EXAM TIP:** Order of factors: always "from left to right" along the arrows: raw → intermediate → end → demand. V₁ · V₂ · n works; n · V₁ does not. Interpret an element with both headings: "row Dübel, column Set B: 8 → one Set B needs 8 dowels". This interpretation is a typical Schularbeit question.

⚡ **PRÜFUNGSTIPP:** Reihenfolge der Faktoren: immer „von links nach rechts" entlang der Pfeile: Rohstoff → Zwischenprodukt → Endprodukt → Nachfrage. V₁ · V₂ · n geht; n · V₁ geht nicht. Ein Element immer mit beiden Überschriften interpretieren: „Zeile Dübel, Spalte Set B: 8 → für ein Set B braucht man 8 Dübel". Diese Interpretation ist eine typische Schularbeitsfrage.

### 🧮 Worked examples / Musterbeispiele

**Example / Übung – Musterbeispiel 2.18 (shelves, book p. 34):**  
Gozintograph arrows (exact quantities):
- Seitenwände → Basisregal: 2
- Bodenbretter → Basisregal: 3; Bodenbretter → CD-Einsatz: 2; Bodenbretter → DVD-Einsatz: 1
- Schrauben → Basisregal: 12
- Dübel → CD-Einsatz: 8; Dübel → DVD-Einsatz: 4
- Basisregal → Set A: 1; Basisregal → Set B: 1
- CD-Einsatz → Set A: 1
- DVD-Einsatz → Set A: 1; DVD-Einsatz → Set B: 2

**Beispiel / Übung – Musterbeispiel 2.18 (Regal-Produktion, Buch S. 34):**  
Pfeile im Gozintographen (genaue Mengen):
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

| von \ zu | Basisregal | CD-Einsatz | DVD-Einsatz |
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

| von \ zu | Set A | Set B |
|---|---|---|
| Basisregal | 1 | 1 |
| CD-Einsatz | 1 | 0 |
| DVD-Einsatz | 1 | 2 |

- V₁ = `[2 0 0; 3 2 1; 12 0 0; 0 8 4]` (4×3), V₂ = `[1 1; 1 0; 1 2]` (3×2)
  ```
  V₁ = [ 2 0 0]
       [ 3 2 1]
       [12 0 0]
       [ 0 8 4]

  (4×3), V₂ = [1 1]
              [1 0]
              [1 2]
  ```
- a) V = V₁ · V₂ = `[2 2; 6 5; 12 12; 12 8]` (4×2). Rows: side panels, shelf boards, screws, dowels; columns: Set A, Set B. Example: one Set B needs 5 shelf boards.
  ```
  V = V₁ · V₂ = [ 2  2]
                [ 6  5]
                [12 12]
                [12  8]
  ```
- b) Demand vector n = (50, 70)ᵀ (50 Sets A, 70 Sets B). V · n = (240, 650, 1440, 1160)ᵀ: 240 side panels, 650 shelf boards, 1440 screws, 1160 dowels.
- c) (p₁ p₂ p₃) · V₂ = (p₁ + p₂ + p₃, p₁ + 2p₃): the prices of one Set A and one Set B (from the prices of basic shelf, CD insert, DVD insert).
- **2.19** Prices of the sets from the prices of the parts: p · V₁ · V₂ (p = row vector of part prices).

- V₁ = `[2 0 0; 3 2 1; 12 0 0; 0 8 4]` (4×3), V₂ = `[1 1; 1 0; 1 2]` (3×2)
  ```
  V₁ = [ 2 0 0]
       [ 3 2 1]
       [12 0 0]
       [ 0 8 4]

  (4×3), V₂ = [1 1]
              [1 0]
              [1 2]
  ```
- a) V = V₁ · V₂ = `[2 2; 6 5; 12 12; 12 8]` (4×2). Zeilen: Seitenwände, Böden, Schrauben, Dübel; Spalten: Set A, Set B. Beispiel: Ein Set B braucht 5 Bodenbretter.
  ```
  V = V₁ · V₂ = [ 2  2]
                [ 6  5]
                [12 12]
                [12  8]
  ```
- b) Nachfragevektor n = (50, 70)ᵀ (50 Sets A, 70 Sets B). V · n = (240, 650, 1440, 1160)ᵀ: 240 Seitenwände, 650 Bodenbretter, 1440 Schrauben, 1160 Dübel.
- c) (p₁ p₂ p₃) · V₂ = (p₁ + p₂ + p₃, p₁ + 2p₃): Stückpreise für ein Set A bzw. ein Set B (aus den Preisen von Basisregal, CD-Einsatz, DVD-Einsatz).
- **2.19** Stückpreise der Sets aus den Preisen der Bestandteile: p · V₁ · V₂ (p = Zeilenvektor der Bestandteilpreise).

📊 **Diagram (described):**

- Gozintograph for 2.18 in three columns.
- Left (Bestandteile): Seitenwände, Bodenbretter, Schrauben, Dübel.
- Middle (Zwischenprodukte): Basisregal, CD-Einsatz, DVD-Einsatz.
- Right (Endprodukte): Set A, Set B.
- Arrows exactly as in the list above, each labelled with its number.

📊 **Diagramm (Beschreibung):**

- Gozintograph zu 2.18 in drei Spalten.
- Links (Bestandteile): Seitenwände, Bodenbretter, Schrauben, Dübel.
- Mitte (Zwischenprodukte): Basisregal, CD-Einsatz, DVD-Einsatz.
- Rechts (Endprodukte): Set A, Set B.
- Pfeile genau wie in der Liste oben, jeder mit seiner Zahl beschriftet.

### 📝 Exercises with full solutions / Übungen mit Lösungen

**Practice tasks (book p. 35 and 42–44), all verified:**
- **2.20** A confectioner makes 15 kg cherry cake (Kirschkuchen) and 12 kg curd slices (Topfenschnitten). 1 kg cherry cake: 0,5 kg dough + 0,5 kg cherry filling. 1 kg curd slices: 0,45 kg dough + 0,55 kg cream. 1 kg cherry filling: 1,3 kg cherries. 1 kg dough: 0,85 kg baking mix + 0,15 kg eggs. 1 kg cream: 0,5 kg cream mix + 0,3 kg curd + 0,2 kg eggs.  
  Gozintograph arrows (in kg): Kirschen → Kirschfüllung 1,3; Backmischung → Teig 0,85; Eier → Teig 0,15; Eier → Creme 0,2; Crememischung → Creme 0,5; Topfen → Creme 0,3; Kirschfüllung → Kirschkuchen 0,5; Teig → Kirschkuchen 0,5; Teig → Topfenschnitten 0,45; Creme → Topfenschnitten 0,55.  
  V₁ (rows Kirschen, Backmischung, Crememischung, Eier, Topfen; columns Kirschfüllung, Teig, Creme) = `[1,3 0 0; 0 0,85 0; 0 0 0,5; 0 0,15 0,2; 0 0 0,3]`
  ```
  = [1,3    0   0]
    [  0 0,85   0]
    [  0    0 0,5]
    [  0 0,15 0,2]
    [  0    0 0,3]
  ```
  V₂ (rows Kirschfüllung, Teig, Creme; columns Kirschkuchen, Topfenschnitten) = `[0,5 0; 0,5 0,45; 0 0,55]`
  ```
  = [0,5    0]
    [0,5 0,45]
    [  0 0,55]
  ```
  V₁ · V₂ = `[0,65 0; 0,425 0,3825; 0 0,275; 0,075 0,1775; 0 0,165]`
  ```
  V₁ · V₂ = [ 0,65      0]
            [0,425 0,3825]
            [    0  0,275]
            [0,075 0,1775]
            [    0  0,165]
  ```
  b) V₁ · V₂ · (15, 12)ᵀ = (9,75; 10,965; 3,3; 3,255; 1,98)ᵀ → cherries 9,75 kg, baking mix 10,965 kg, cream mix 3,3 kg, eggs 3,255 kg, curd 1,98 kg.
- **2.21** Wardrobes: Schrank A has 3 shelves (Regalboden), 1 trouser rail (Hosenaufhängung), 1 drawer (Schublade). Schrank B has 2 shelves, 1 clothes rail (Kleiderstange), 1 drawer. Deliveries: Schrank A → Graz 35, → Salzburg 20, → Klagenfurt 15; Schrank B → Graz 30, → Salzburg 40, → Klagenfurt 35.  
  a) Arrows to add: Regalboden → A 3, Regalboden → B 2; Schublade → A 1, Schublade → B 1; Hosenaufhängung → A 1; Kleiderstange → B 1.  
  V₁ (rows Regalboden, Schublade, Hosenaufhängung, Kleiderstange; columns A, B) = `[3 2; 1 1; 1 0; 0 1]`
  ```
  = [3 2]
    [1 1]
    [1 0]
    [0 1]
  ```
  V₂ (rows A, B; columns Graz, Salzburg, Klagenfurt) = `[35 20 15; 30 40 35]`
  ```
  = [35 20 15]
    [30 40 35]
  ```
  V₁ · V₂ = `[165 140 115; 65 60 50; 35 20 15; 30 40 35]`
  ```
  V₁ · V₂ = [165 140 115]
            [ 65  60  50]
            [ 35  20  15]
            [ 30  40  35]
  ```
  b) Row sums (· (1, 1, 1)ᵀ): 420 shelves, 175 drawers, 70 trouser rails, 105 clothes rails.  
  c) Prices (10 30 30 5) for (shelf, drawer, trouser rail, clothes rail): (10 30 30 5) · V₁ = (90 55) → Schrank A € 90, Schrank B € 55. Times V₂: (4800 4000 3275) → Graz € 4.800, Salzburg € 4.000, Klagenfurt € 3.275.
- **2.22** Match term, meaning, format: V₁ · V₂ → D (total interconnection matrix), general matrix (3). p · V₁ · V₂ → E (prices of the end products), row vector (2). p · V₁ → C (prices of the intermediate products), row vector (2). V₁ · V₂ · n → B (demand for raw materials), column vector (1). V₂ · n → A (demand for intermediate products), column vector (1). Short: D3, E2, C2, B1, A1.
- **2.23 a)** Gozintograph arrows: T₁ → Z₁ 2; T₂ → Z₁ 3; T₂ → Z₂ 2; T₃ → Z₁ 4; T₃ → Z₂ 1; Z₁ → E₁ 3; Z₁ → E₂ 2; Z₁ → E₃ 1; Z₂ → E₁ 5; Z₂ → E₂ 2; Z₂ → E₃ 4.  
  i. V₁ = `[2 0; 3 2; 4 1]` (rows T₁–T₃, columns Z₁, Z₂), V₂ = `[3 2 1; 5 2 4]` (rows Z₁, Z₂, columns E₁–E₃)
  ```
  i. V₁ = [2 0]
          [3 2]
          [4 1]

  = [3 2 1]
    [5 2 4]
  ```
  ii. V = V₁ · V₂ = `[6 4 2; 19 10 11; 17 10 8]`. Last row, 2nd column: 10 → one piece of E₂ needs 10 pieces of T₃.
  ```
  ii. V = V₁ · V₂ = [ 6  4  2]
                    [19 10 11]
                    [17 10  8]
  ```
  iii. n = (700, 300, 500)ᵀ: V · n = (6400, 21 800, 18 900)ᵀ → 6400 T₁, 21 800 T₂, 18 900 T₃.
- **2.23 b)** Gozintograph arrows: T₁ → Z₁ 3; T₁ → Z₂ 2; T₁ → Z₃ 1; T₂ → Z₁ 2; T₂ → Z₂ 2; T₂ → Z₃ 2; Z₁ → E₁ 1; Z₁ → E₂ 5; Z₂ → E₁ 3; Z₂ → E₂ 1; Z₂ → E₃ 3; Z₃ → E₂ 2; Z₃ → E₃ 4.  
  i. V₁ = `[3 2 1; 2 2 2]` (rows T₁, T₂; columns Z₁–Z₃), V₂ = `[1 5 0; 3 1 3; 0 2 4]` (rows Z₁–Z₃; columns E₁–E₃)
  ```
  i. V₁ = [3 2 1]
          [2 2 2]

  = [1 5 0]
    [3 1 3]
    [0 2 4]
  ```
  ii. V = V₁ · V₂ = `[9 19 10; 8 16 14]`. Last row, 2nd column: 16 → one E₂ needs 16 pieces of T₂.
  ```
  ii. V = V₁ · V₂ = [9 19 10]
                    [8 16 14]
  ```
  iii. V · (700, 300, 500)ᵀ = (17 000, 17 400)ᵀ → 17 000 T₁, 17 400 T₂.
- **2.49** Gugelhupf (three steps). Arrows: Eier → Basisteig 1 Stück; Butter → Basisteig 65 g; Zucker → Basisteig 100 g; Mehl → Basisteig 125 g; Milch → Basisteig 25 mL; Kakao → Kakao 5 g; Glasur → Glasur 85 g; Basisteig → Teig hell 1; Basisteig → Teig dunkel 1; Kakao → Teig dunkel 1; Glasur → Glasur 1; Teig hell → Marmorgugelhupf 1; Teig dunkel → Marmorgugelhupf 1; Teig dunkel → Schokogugelhupf 2; Glasur → Schokogugelhupf 1.  
  a) One chocolate Gugelhupf: 2 eggs, 130 g butter, 200 g sugar, 250 g flour, 50 mL milk, 10 g cocoa, 85 g icing.  
  b) V₁ (rows Eier, Butter, Zucker, Mehl, Milch, Kakao, Glasur; columns Basisteig, Kakao, Glasur) = `[1 0 0; 65 0 0; 100 0 0; 125 0 0; 25 0 0; 0 5 0; 0 0 85]`. V₂ (rows Basisteig, Kakao, Glasur; columns Teig hell, Teig dunkel, Glasur) = `[1 1 0; 0 1 0; 0 0 1]`. V₃ (rows Teig hell, Teig dunkel, Glasur; columns Marmor, Schoko) = `[1 0; 1 2; 0 1]`.
  ```
  = [  1 0  0]
    [ 65 0  0]
    [100 0  0]
    [125 0  0]
    [ 25 0  0]
    [  0 5  0]
    [  0 0 85]

  = [1 1 0]
    [0 1 0]
    [0 0 1]

  = [1 0]
    [1 2]
    [0 1]
  ```
  c) (7×3)·(3×3)·(3×2) → 7 rows (raw materials), 2 columns (cakes).  
  d) V₁·V₂·V₃ = `[2 2; 130 130; 200 200; 250 250; 50 50; 5 10; 0 85]`. Row 4, column 2: 250 → one chocolate Gugelhupf needs 250 g flour.
  ```
  V₁·V₂·V₃ = [  2   2]
             [130 130]
             [200 200]
             [250 250]
             [ 50  50]
             [  5  10]
             [  0  85]
  ```
  e) V · (35, 20)ᵀ = (110; 7150; 11 000; 13 750; 2750; 375; 1700)ᵀ → 110 eggs, 7,15 kg butter, 11 kg sugar, 13,75 kg flour, 2,75 L milk, 375 g cocoa, 1,7 kg icing.
- **2.51** Tables T → Z = `[3 1 4; 5 5 0; 0 1 7]`, Z → E = `[a 8 0; b 0 3; c 2 1]`, T → E = `[23 32 7; 15 40 15; 29 14 10]`. First column: 3a + b + 4c = 23, 5a + 5b = 15, b + 7c = 29 → a = 2, b = 1, c = 4. (Check: the other columns of the product give 32, 40, 14 and 7, 15, 10 ✓.)
  ```
  Tables T → Z = [3 1 4]
                 [5 5 0]
                 [0 1 7]

  Z → E = [a 8 0]
          [b 0 3]
          [c 2 1]

  T → E = [23 32  7]
          [15 40 15]
          [29 14 10]
  ```
- **2.52** Chocolate: V₁ (rows dark chocolate, white chocolate, nuts; columns Dunkle, Weiße, dunkle Nuss, helle Nuss, Kuhfleck, Kuhfleck Nuss) = `[100 0 70 0 85 60; 0 100 0 70 15 10; 0 0 30 30 0 30]` (in g). V₂ (rows the 6 bars; columns boxes Helle Freude, Dunkle Versuchung, GeNuss, Pures Vergnügen, Süße Flecken, Paradies) = `[0 2 0 2 0 1; 2 0 0 2 0 1; 0 1 1 0 0 1; 1 0 1 0 0 1; 0 0 0 0 2 1; 0 0 1 0 1 1]`.
  ```
  = [100   0 70  0 85 60]
    [  0 100  0 70 15 10]
    [  0   0 30 30  0 30]

  = [0 2 0 2 0 1]
    [2 0 0 2 0 1]
    [0 1 1 0 0 1]
    [1 0 1 0 0 1]
    [0 0 0 0 2 1]
    [0 0 1 0 1 1]
  ```
  V = V₁ · V₂ = `[0 270 130 200 230 315; 270 0 80 200 40 195; 30 30 90 0 30 90]`.
  ```
  V = V₁ · V₂ = [  0 270 130 200 230 315]
                [270   0  80 200  40 195]
                [ 30  30  90   0  30  90]
  ```
  a) "Helle Freude" = 2 Weiße + 1 helle Nuss → 270 g white chocolate and 30 g nuts.  
  c) Last column (Paradies): 315 g dark chocolate, 195 g white chocolate, 90 g nuts per box. Row 2, column 5: one box "Süße Flecken" contains 40 g white chocolate.  
  d) One "GeNuss" needs 130 g dark, 80 g white, 90 g nuts. 4000 : 90 ≈ 44,4; 50 000 : 130 ≈ 384; 50 000 : 80 = 625 → at most 44 boxes (nuts are the limit).
- **2.53** Bags: K = (k₁ k₂ k₃) · (7, 5, 20)ᵀ + F = 7k₁ + 5k₂ + 20k₃ + F. b) Same structure as K(x) = k·x + F: variable costs plus fixed costs. c) Average cost per piece: K divided by 7 + 5 + 20 = 32 pieces.
- **2.54** Engines: parts B → engines M = `[75 120 68; 31 40 36; 8 15 5]`, part costs (0,1 0,2 0,3) GE, production costs (90 120 100) GE. a) Total cost = ((0,1 0,2 0,3) · `[75 120 68; 31 40 36; 8 15 5]` + (90 120 100)) · (x₁, x₂, x₃)ᵀ. Cost per engine: (106,1 144,5 115,5). b) For (300, 100, 900): 106,1·300 + 144,5·100 + 115,5·900 = 150 230 GE.
  ```
  parts B → engines M = [75 120 68]
                        [31  40 36]
                        [ 8  15  5]

  [75 120 68]
  [31  40 36]
  [ 8  15  5]
  ```
- **2.56** Concrete: materials per ton of component `[0,5 0,55 0,7; 0,2 0,2 0,1; 0,2 0,15 0,1; 0,1 0,1 0,1]` · components per building `[80 180 200; 80 120 280; 240 300 320]` · (3, 15, 9)ᵀ = (10 548, 2670, 2442, 1740)ᵀ → gravel 10 548 t, cement 2670 t, steel 2442 t, water 1740 t.
  ```
  [0,5 0,55 0,7]
  [0,2  0,2 0,1]
  [0,2 0,15 0,1]
  [0,1  0,1 0,1]

  [ 80 180 200]
  [ 80 120 280]
  [240 300 320]
  ```

**Übungsaufgaben (Buch S. 35 und 42–44), alle überprüft:**
- **2.20** Ein Konditor produziert 15 kg Kirschkuchen und 12 kg Topfenschnitten. 1 kg Kirschkuchen: 0,5 kg Teig + 0,5 kg Kirschfüllung. 1 kg Topfenschnitten: 0,45 kg Teig + 0,55 kg Creme. 1 kg Kirschfüllung: 1,3 kg Kirschen. 1 kg Teig: 0,85 kg Backmischung + 0,15 kg Eier. 1 kg Creme: 0,5 kg Crememischung + 0,3 kg Topfen + 0,2 kg Eier.  
  Pfeile im Gozintographen (in kg): Kirschen → Kirschfüllung 1,3; Backmischung → Teig 0,85; Eier → Teig 0,15; Eier → Creme 0,2; Crememischung → Creme 0,5; Topfen → Creme 0,3; Kirschfüllung → Kirschkuchen 0,5; Teig → Kirschkuchen 0,5; Teig → Topfenschnitten 0,45; Creme → Topfenschnitten 0,55.  
  V₁ (Zeilen Kirschen, Backmischung, Crememischung, Eier, Topfen; Spalten Kirschfüllung, Teig, Creme) = `[1,3 0 0; 0 0,85 0; 0 0 0,5; 0 0,15 0,2; 0 0 0,3]`
  ```
  = [1,3    0   0]
    [  0 0,85   0]
    [  0    0 0,5]
    [  0 0,15 0,2]
    [  0    0 0,3]
  ```
  V₂ (Zeilen Kirschfüllung, Teig, Creme; Spalten Kirschkuchen, Topfenschnitten) = `[0,5 0; 0,5 0,45; 0 0,55]`
  ```
  = [0,5    0]
    [0,5 0,45]
    [  0 0,55]
  ```
  V₁ · V₂ = `[0,65 0; 0,425 0,3825; 0 0,275; 0,075 0,1775; 0 0,165]`
  ```
  V₁ · V₂ = [ 0,65      0]
            [0,425 0,3825]
            [    0  0,275]
            [0,075 0,1775]
            [    0  0,165]
  ```
  b) V₁ · V₂ · (15, 12)ᵀ = (9,75; 10,965; 3,3; 3,255; 1,98)ᵀ → Kirschen 9,75 kg, Backmischung 10,965 kg, Crememischung 3,3 kg, Eier 3,255 kg, Topfen 1,98 kg.
- **2.21** Kleiderschränke: Schrank A hat 3 Regalböden, 1 Hosenaufhängung, 1 Schublade. Schrank B hat 2 Regalböden, 1 Kleiderstange, 1 Schublade. Lieferungen: Schrank A → Graz 35, → Salzburg 20, → Klagenfurt 15; Schrank B → Graz 30, → Salzburg 40, → Klagenfurt 35.  
  a) Zu ergänzende Pfeile: Regalboden → A 3, Regalboden → B 2; Schublade → A 1, Schublade → B 1; Hosenaufhängung → A 1; Kleiderstange → B 1.  
  V₁ (Zeilen Regalboden, Schublade, Hosenaufhängung, Kleiderstange; Spalten A, B) = `[3 2; 1 1; 1 0; 0 1]`
  ```
  = [3 2]
    [1 1]
    [1 0]
    [0 1]
  ```
  V₂ (Zeilen A, B; Spalten Graz, Salzburg, Klagenfurt) = `[35 20 15; 30 40 35]`
  ```
  = [35 20 15]
    [30 40 35]
  ```
  V₁ · V₂ = `[165 140 115; 65 60 50; 35 20 15; 30 40 35]`
  ```
  V₁ · V₂ = [165 140 115]
            [ 65  60  50]
            [ 35  20  15]
            [ 30  40  35]
  ```
  b) Zeilensummen (· (1, 1, 1)ᵀ): 420 Regalböden, 175 Schubladen, 70 Hosenaufhängungen, 105 Kleiderstangen.  
  c) Preise (10 30 30 5) für (Regalboden, Schublade, Hosenaufhängung, Kleiderstange): (10 30 30 5) · V₁ = (90 55) → Schrank A 90 €, Schrank B 55 €. Mal V₂: (4800 4000 3275) → Graz 4.800 €, Salzburg 4.000 €, Klagenfurt 3.275 €.
- **2.22** Term, Bedeutung, Format zuordnen: V₁ · V₂ → D (Verflechtungsmatrix der gesamten Produktion), allgemeine Matrix (3). p · V₁ · V₂ → E (Preise der Endprodukte), Zeilenvektor (2). p · V₁ → C (Preise der Zwischenprodukte), Zeilenvektor (2). V₁ · V₂ · n → B (Bedarf an Rohstoffen), Spaltenvektor (1). V₂ · n → A (Bedarf an Zwischenprodukten), Spaltenvektor (1). Kurz: D3, E2, C2, B1, A1.
- **2.23 a)** Pfeile im Gozintographen: T₁ → Z₁ 2; T₂ → Z₁ 3; T₂ → Z₂ 2; T₃ → Z₁ 4; T₃ → Z₂ 1; Z₁ → E₁ 3; Z₁ → E₂ 2; Z₁ → E₃ 1; Z₂ → E₁ 5; Z₂ → E₂ 2; Z₂ → E₃ 4.  
  i. V₁ = `[2 0; 3 2; 4 1]` (Zeilen T₁–T₃, Spalten Z₁, Z₂), V₂ = `[3 2 1; 5 2 4]` (Zeilen Z₁, Z₂, Spalten E₁–E₃)
  ```
  i. V₁ = [2 0]
          [3 2]
          [4 1]

  = [3 2 1]
    [5 2 4]
  ```
  ii. V = V₁ · V₂ = `[6 4 2; 19 10 11; 17 10 8]`. Letzte Zeile, 2. Spalte: 10 → Für ein Stück E₂ braucht man 10 Stück T₃.
  ```
  ii. V = V₁ · V₂ = [ 6  4  2]
                    [19 10 11]
                    [17 10  8]
  ```
  iii. n = (700, 300, 500)ᵀ: V · n = (6400, 21 800, 18 900)ᵀ → 6400 T₁, 21 800 T₂, 18 900 T₃.
- **2.23 b)** Pfeile im Gozintographen: T₁ → Z₁ 3; T₁ → Z₂ 2; T₁ → Z₃ 1; T₂ → Z₁ 2; T₂ → Z₂ 2; T₂ → Z₃ 2; Z₁ → E₁ 1; Z₁ → E₂ 5; Z₂ → E₁ 3; Z₂ → E₂ 1; Z₂ → E₃ 3; Z₃ → E₂ 2; Z₃ → E₃ 4.  
  i. V₁ = `[3 2 1; 2 2 2]` (Zeilen T₁, T₂; Spalten Z₁–Z₃), V₂ = `[1 5 0; 3 1 3; 0 2 4]` (Zeilen Z₁–Z₃; Spalten E₁–E₃)
  ```
  i. V₁ = [3 2 1]
          [2 2 2]

  = [1 5 0]
    [3 1 3]
    [0 2 4]
  ```
  ii. V = V₁ · V₂ = `[9 19 10; 8 16 14]`. Letzte Zeile, 2. Spalte: 16 → Für ein E₂ braucht man 16 Stück T₂.
  ```
  ii. V = V₁ · V₂ = [9 19 10]
                    [8 16 14]
  ```
  iii. V · (700, 300, 500)ᵀ = (17 000, 17 400)ᵀ → 17 000 T₁, 17 400 T₂.
- **2.49** Gugelhupf (drei Stufen). Pfeile: Eier → Basisteig 1 Stück; Butter → Basisteig 65 g; Zucker → Basisteig 100 g; Mehl → Basisteig 125 g; Milch → Basisteig 25 mL; Kakao → Kakao 5 g; Glasur → Glasur 85 g; Basisteig → Teig hell 1; Basisteig → Teig dunkel 1; Kakao → Teig dunkel 1; Glasur → Glasur 1; Teig hell → Marmorgugelhupf 1; Teig dunkel → Marmorgugelhupf 1; Teig dunkel → Schokogugelhupf 2; Glasur → Schokogugelhupf 1.  
  a) Ein Schokogugelhupf: 2 Eier, 130 g Butter, 200 g Zucker, 250 g Mehl, 50 mL Milch, 10 g Kakao, 85 g Glasur.  
  b) V₁ (Zeilen Eier, Butter, Zucker, Mehl, Milch, Kakao, Glasur; Spalten Basisteig, Kakao, Glasur) = `[1 0 0; 65 0 0; 100 0 0; 125 0 0; 25 0 0; 0 5 0; 0 0 85]`. V₂ (Zeilen Basisteig, Kakao, Glasur; Spalten Teig hell, Teig dunkel, Glasur) = `[1 1 0; 0 1 0; 0 0 1]`. V₃ (Zeilen Teig hell, Teig dunkel, Glasur; Spalten Marmor, Schoko) = `[1 0; 1 2; 0 1]`.
  ```
  = [  1 0  0]
    [ 65 0  0]
    [100 0  0]
    [125 0  0]
    [ 25 0  0]
    [  0 5  0]
    [  0 0 85]

  = [1 1 0]
    [0 1 0]
    [0 0 1]

  = [1 0]
    [1 2]
    [0 1]
  ```
  c) (7×3)·(3×3)·(3×2) → 7 Zeilen (Rohstoffe), 2 Spalten (Kuchen).  
  d) V₁·V₂·V₃ = `[2 2; 130 130; 200 200; 250 250; 50 50; 5 10; 0 85]`. 4. Zeile, 2. Spalte: 250 → Für einen Schokogugelhupf braucht man 250 g Mehl.
  ```
  V₁·V₂·V₃ = [  2   2]
             [130 130]
             [200 200]
             [250 250]
             [ 50  50]
             [  5  10]
             [  0  85]
  ```
  e) V · (35, 20)ᵀ = (110; 7150; 11 000; 13 750; 2750; 375; 1700)ᵀ → 110 Eier, 7,15 kg Butter, 11 kg Zucker, 13,75 kg Mehl, 2,75 L Milch, 375 g Kakao, 1,7 kg Glasur.
- **2.51** Tabellen T → Z = `[3 1 4; 5 5 0; 0 1 7]`, Z → E = `[a 8 0; b 0 3; c 2 1]`, T → E = `[23 32 7; 15 40 15; 29 14 10]`. Erste Spalte: 3a + b + 4c = 23, 5a + 5b = 15, b + 7c = 29 → a = 2, b = 1, c = 4. (Probe: die anderen Spalten des Produkts ergeben 32, 40, 14 und 7, 15, 10 ✓.)
  ```
  Tabellen T → Z = [3 1 4]
                   [5 5 0]
                   [0 1 7]

  Z → E = [a 8 0]
          [b 0 3]
          [c 2 1]

  T → E = [23 32  7]
          [15 40 15]
          [29 14 10]
  ```
- **2.52** Schokolade: V₁ (Zeilen dunkle Schokolade, weiße Schokolade, Nüsse; Spalten Dunkle, Weiße, dunkle Nuss, helle Nuss, Kuhfleck, Kuhfleck Nuss) = `[100 0 70 0 85 60; 0 100 0 70 15 10; 0 0 30 30 0 30]` (in g). V₂ (Zeilen die 6 Tafeln; Spalten Boxen Helle Freude, Dunkle Versuchung, GeNuss, Pures Vergnügen, Süße Flecken, Paradies) = `[0 2 0 2 0 1; 2 0 0 2 0 1; 0 1 1 0 0 1; 1 0 1 0 0 1; 0 0 0 0 2 1; 0 0 1 0 1 1]`.
  ```
  = [100   0 70  0 85 60]
    [  0 100  0 70 15 10]
    [  0   0 30 30  0 30]

  = [0 2 0 2 0 1]
    [2 0 0 2 0 1]
    [0 1 1 0 0 1]
    [1 0 1 0 0 1]
    [0 0 0 0 2 1]
    [0 0 1 0 1 1]
  ```
  V = V₁ · V₂ = `[0 270 130 200 230 315; 270 0 80 200 40 195; 30 30 90 0 30 90]`.
  ```
  V = V₁ · V₂ = [  0 270 130 200 230 315]
                [270   0  80 200  40 195]
                [ 30  30  90   0  30  90]
  ```
  a) „Helle Freude" = 2 Weiße + 1 helle Nuss → 270 g weiße Schokolade und 30 g Nüsse.  
  c) Letzte Spalte (Paradies): 315 g dunkle Schokolade, 195 g weiße Schokolade, 90 g Nüsse pro Box. 2. Zeile, 5. Spalte: Eine Box „Süße Flecken" enthält 40 g weiße Schokolade.  
  d) Eine „GeNuss" braucht 130 g dunkle, 80 g weiße Schokolade, 90 g Nüsse. 4000 : 90 ≈ 44,4; 50 000 : 130 ≈ 384; 50 000 : 80 = 625 → höchstens 44 Boxen (die Nüsse begrenzen).
- **2.53** Taschen: K = (k₁ k₂ k₃) · (7, 5, 20)ᵀ + F = 7k₁ + 5k₂ + 20k₃ + F. b) Gleicher Aufbau wie K(x) = k·x + F: variable Kosten plus Fixkosten. c) Durchschnittliche Stückkosten: K durch 7 + 5 + 20 = 32 Stück.
- **2.54** Motoren: Bauteile B → Motoren M = `[75 120 68; 31 40 36; 8 15 5]`, Bauteilkosten (0,1 0,2 0,3) GE, Fertigungskosten (90 120 100) GE. a) Gesamtkosten = ((0,1 0,2 0,3) · `[75 120 68; 31 40 36; 8 15 5]` + (90 120 100)) · (x₁, x₂, x₃)ᵀ. Kosten pro Motor: (106,1 144,5 115,5). b) Für (300, 100, 900): 106,1·300 + 144,5·100 + 115,5·900 = 150 230 GE.
  ```
  Bauteile B → Motoren M = [75 120 68]
                           [31  40 36]
                           [ 8  15  5]

  [75 120 68]
  [31  40 36]
  [ 8  15  5]
  ```
- **2.56** Stahlbeton: Baustoffe pro Tonne Bauteil `[0,5 0,55 0,7; 0,2 0,2 0,1; 0,2 0,15 0,1; 0,1 0,1 0,1]` · Bauteile pro Gebäude `[80 180 200; 80 120 280; 240 300 320]` · (3, 15, 9)ᵀ = (10 548, 2670, 2442, 1740)ᵀ → Kies 10 548 t, Zement 2670 t, Stahl 2442 t, Wasser 1740 t.
  ```
  [0,5 0,55 0,7]
  [0,2  0,2 0,1]
  [0,2 0,15 0,1]
  [0,1  0,1 0,1]

  [ 80 180 200]
  [ 80 120 280]
  [240 300 320]
  ```

## ✅ Self-check / Selbsttest

**English:** Can you do these without looking?

- ☐ I can read a Gozintograph and write the table and the matrices V₁ and V₂.
- ☐ I can calculate V = V₁ · V₂ and interpret one element with both headings.
- ☐ I can calculate the requirement V · n for a demand vector n.
- ☐ I can calculate prices with p · V₁ and p · V₁ · V₂ and match terms to meanings and formats.

**Deutsch:** Kannst du das ohne Nachschauen?

- ☐ Ich kann einen Gozintographen lesen und Tabelle sowie Matrizen V₁ und V₂ aufstellen.
- ☐ Ich kann V = V₁ · V₂ berechnen und ein Element mit beiden Überschriften deuten.
- ☐ Ich kann den Bedarf V · n für einen Nachfragevektor n berechnen.
- ☐ Ich kann Preise mit p · V₁ und p · V₁ · V₂ berechnen und Terme Bedeutung und Format zuordnen.

---

**Navigation:**
- ← Previous: Open file `07_Matrix_Multiplication.md`
- → Next: none, this is the last topic. Continue with the self-check below, then go back to the Master Guide
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
