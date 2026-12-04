**Navigation:**
- ← Previous: Open file `03_Lookup_Functions.md`
- → Next: Continue to file `05_Conditional_Formatting.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 04 Cell References and AutoFill
# 04 Bezüge und Autoausfüllen

## 📑 Contents / Inhalt

- [💡 Relative reference / Relativer Bezug](#-relative-reference--relativer-bezug)
- [💡 Absolute reference / Absoluter Bezug](#-absolute-reference--absoluter-bezug)
- [💡 Mixed reference / Gemischter Bezug](#-mixed-reference--gemischter-bezug)
- [💡 The F4 key / F4-Taste](#-the-f4-key--f4-taste)
- [💡 AutoFill / Autoausfüllen](#-autofill--autoausfüllen)
- [📝 Exercises / Übungen](#-exercises--übungen)
- [✅ Self-check / Selbstcheck](#-self-check--selbstcheck)

## 🎯 Goals / Lernziele

- 🇬🇧 You choose relative, absolute or mixed references and copy formulas without errors. You use AutoFill for formulas and series.
- 🇩🇪 Du wählst relative, absolute oder gemischte Bezüge und kopierst Formeln fehlerfrei. Du verwendest Autoausfüllen für Formeln und Reihen.

---

## 💡 Relative reference / Relativer Bezug

### 🇬🇧 English

> **DEFINITION:** A **relative reference (relativer Bezug)** like `B5` shifts when copied. `=B5+C5` in D5 becomes `=B6+C6` in D6. That is the normal case.

### 🇩🇪 Deutsch

> **DEFINITION:** Ein **relativer Bezug (relative reference)** wie `B5` wandert beim Kopieren mit. `=B5+C5` in D5 wird in D6 zu `=B6+C6`. Das ist der Normalfall.

---

## 💡 Absolute reference / Absoluter Bezug

### 🇬🇧 English

> **DEFINITION:** An **absolute reference (absoluter / fixer Bezug)** like `$B$2` never changes when copied. The dollar sign before the letter fixes the column, before the number it fixes the row.

**Example (Übung):** Sheet Bezuege. B2 = VAT rate (MwSt) 20 %. C5 `=B5*$B$2`, D5 `=B5+C5` (same in both languages). Copied down, C6 becomes `=B6*$B$2`.
- H2Ö 1 l Wasser 0.89 € → VAT 0.18 €, gross 1.07 €. Zweigelt 8.50 € → 1.70 €, 10.20 €.

⚡ **EXAM TIP:** Most common SA mistake: no dollar signs before copying. `=B5*B2` becomes `=B6*B3` in C6. B3 is empty → VAT 0 €. Ask yourself: which cell must stay fixed?

📊 Show Formulas (Formeln anzeigen) on sheet Bezuege, column C:

| Row | With dollar sign | Without dollar sign (wrong) |
| :--- | :--- | :--- |
| C5 | `=B5*$B$2` | `=B5*B2` |
| C6 | `=B6*$B$2` | `=B6*B3` (B3 is empty, VAT 0 €) |

### 🇩🇪 Deutsch

> **DEFINITION:** Ein **absoluter Bezug (absolute reference)**, auch fixer Bezug, wie `$B$2` ändert sich beim Kopieren nie. Das Dollarzeichen vor dem Buchstaben fixiert die Spalte, vor der Zahl die Zeile.

**Übung (Example):** Blatt Bezuege. B2 = MwSt-Satz 20 %. C5 `=B5*$B$2`, D5 `=B5+C5` (in beiden Sprachen gleich). Nach unten kopiert wird C6 zu `=B6*$B$2`.
- H2Ö 1 l Wasser 0,89 € → MwSt 0,18 €, brutto 1,07 €. Zweigelt 8,50 € → 1,70 €, 10,20 €.

⚡ **EXAM TIP:** Häufigster SA-Fehler: keine Dollarzeichen vor dem Kopieren. `=B5*B2` wird in C6 zu `=B6*B3`. B3 ist leer → MwSt 0 €. Frag dich: Welche Zelle muss fix bleiben?

📊 Formeln anzeigen (Show Formulas) auf Blatt Bezuege, Spalte C:

| Zeile | Mit Dollarzeichen | Ohne Dollarzeichen (falsch) |
| :--- | :--- | :--- |
| C5 | `=B5*$B$2` | `=B5*B2` |
| C6 | `=B6*$B$2` | `=B6*B3` (B3 ist leer, MwSt 0 €) |

---

## 💡 Mixed reference / Gemischter Bezug

### 🇬🇧 English

> **DEFINITION:** A **mixed reference (gemischter Bezug)** fixes one part: `$F5` fixes column F, `G$4` fixes row 4. Use it for tables that calculate in two directions.

**Example (Übung):** Discount table (sheet Bezuege): prices F5:F8 (10, 20, 50, 100 €), discounts G4:I4 (5 %, 10 %, 15 %).
- G5: `=$F5*(1-G$4)`. Copy right to I5, then down to row 8.
- 10 € → 9.50 / 9.00 / 8.50 €. 100 € → 95 / 90 / 85 €.

📊 Result table (price after discount):

| Price (Preis) | 5 % | 10 % | 15 % |
| ---: | ---: | ---: | ---: |
| 10 € | 9.50 € | 9.00 € | 8.50 € |
| 100 € | 95 € | 90 € | 85 € |

In I8 the formula reads `=$F8*(1-I$4)`.

### 🇩🇪 Deutsch

> **DEFINITION:** Ein **gemischter Bezug (mixed reference)** fixiert nur einen Teil: `$F5` fixiert Spalte F, `G$4` fixiert Zeile 4. Du brauchst ihn für Tabellen, die in zwei Richtungen rechnen.

**Übung (Example):** Rabatttabelle (Blatt Bezuege): Preise F5:F8 (10, 20, 50, 100 €), Rabatte G4:I4 (5 %, 10 %, 15 %).
- G5: `=$F5*(1-G$4)`. Nach rechts bis I5 kopieren, dann nach unten bis Zeile 8.
- 10 € → 9,50 / 9,00 / 8,50 €. 100 € → 95 / 90 / 85 €.

📊 Ergebnistabelle (Preis nach Rabatt):

| Preis | 5 % | 10 % | 15 % |
| ---: | ---: | ---: | ---: |
| 10 € | 9,50 € | 9,00 € | 8,50 € |
| 100 € | 95 € | 90 € | 85 € |

In I8 lautet die Formel `=$F8*(1-I$4)`.

---

## 💡 The F4 key / F4-Taste

### 🇬🇧 English

> **DEFINITION:** Click into a reference and press **F4 (F4-Taste)** to cycle: `A1` → `$A$1` → `A$1` → `$A1` → `A1`. On many laptops use Fn + F4.

### 🇩🇪 Deutsch

> **DEFINITION:** In einen Bezug klicken und **F4 (F4 key)** drücken schaltet weiter: `A1` → `$A$1` → `A$1` → `$A1` → `A1`. Auf vielen Laptops Fn + F4.

---

## 💡 AutoFill / Autoausfüllen

### 🇬🇧 English

> **DEFINITION:** **AutoFill (Autoausfüllen)** copies a cell or continues a series when you drag the **fill handle (Ausfüllkästchen)**, the small square at the bottom right of a cell. The pointer becomes a thin black cross.

- Formulas: relative references shift, absolute ones stay.
- Series: Woche 1 → Woche 2, Jänner → Februar, a date day by day.
- Two cells 5 and 10 selected → 15, 20 ... One number alone is only copied.
- Double-click on the fill handle fills down to the end of the neighbouring column.

**Example (Übung):** Sheet Autoausfuellen: A4 "Woche 1", B4:B5 = 5 and 10, C4:C5 = 04.01.2027 and 11.01.2027. Select and drag to row 15.
- Result: Woche 1 to Woche 12, 5 to 60, Mondays up to 22.03.2027.

📊 While you drag from A4 down, the tooltip shows "Woche 12" at row 15. The finished columns:

| Column | Start | Last cell (row 15) |
| :--- | :--- | :--- |
| A | Woche 1 | Woche 12 |
| B | 5, 10 | 60 |
| C | 04.01.2027, 11.01.2027 | 22.03.2027 |

### 🇩🇪 Deutsch

> **DEFINITION:** **Autoausfüllen (AutoFill)** kopiert eine Zelle oder setzt eine Reihe fort, wenn du am **Ausfüllkästchen (fill handle)** ziehst. Das ist das kleine Quadrat rechts unten an der Zelle. Der Zeiger wird zum dünnen schwarzen Kreuz.

- Formeln: Relative Bezüge wandern mit, absolute bleiben.
- Reihen: Woche 1 → Woche 2, Jänner → Februar, ein Datum Tag für Tag.
- Zwei Zellen 5 und 10 markiert → 15, 20 ... Eine einzelne Zahl wird nur kopiert.
- Doppelklick auf das Ausfüllkästchen füllt bis zum Ende der Nachbarspalte.

**Übung (Example):** Blatt Autoausfuellen: A4 "Woche 1", B4:B5 = 5 und 10, C4:C5 = 04.01.2027 und 11.01.2027. Markieren und bis Zeile 15 ziehen.
- Ergebnis: Woche 1 bis Woche 12, 5 bis 60, Montage bis 22.03.2027.

📊 Beim Ziehen von A4 nach unten zeigt der Hinweis in Zeile 15 "Woche 12". Die fertigen Spalten:

| Spalte | Start | Letzte Zelle (Zeile 15) |
| :--- | :--- | :--- |
| A | Woche 1 | Woche 12 |
| B | 5, 10 | 60 |
| C | 04.01.2027, 11.01.2027 | 22.03.2027 |

---

## 📝 Exercises / Übungen

### 🇬🇧 English

**Extra practice (Zusatzübung).**
- a) G5 `=$F5*(1-G$4)` is copied to I8. Formula and result?
- b) Row 10 of sheet Autoausfuellen?

**Solution:**
- a) `=$F8*(1-I$4)` = 100 € · 0.85 = 85 €.
- b) Woche 7, 35, 15.02.2027.

### 🇩🇪 Deutsch

**Zusatzübung (Extra practice).**
- a) G5 `=$F5*(1-G$4)` wird nach I8 kopiert. Formel und Ergebnis?
- b) Zeile 10 von Blatt Autoausfuellen?

**Lösung:**
- a) `=$F8*(1-I$4)` = 100 € · 0,85 = 85 €.
- b) Woche 7, 35, 15.02.2027.

---

## ✅ Self-check / Selbstcheck

- [ ] 🇬🇧 I know a relative reference shifts, an absolute one never changes.
- [ ] 🇬🇧 I know `$F5` fixes the column and `G$4` fixes the row.
- [ ] 🇬🇧 I ask "which cell must stay fixed?" before I copy.
- [ ] 🇬🇧 I use F4 (Fn + F4) to cycle through the four forms.
- [ ] 🇬🇧 I know AutoFill continues a series from two start cells.
- [ ] 🇩🇪 Ich weiß: Ein relativer Bezug wandert, ein absoluter ändert sich nie.
- [ ] 🇩🇪 Ich weiß: `$F5` fixiert die Spalte, `G$4` fixiert die Zeile.
- [ ] 🇩🇪 Ich frage mich vor dem Kopieren: Welche Zelle muss fix bleiben?
- [ ] 🇩🇪 Ich schalte mit F4 (Fn + F4) durch die vier Formen.
- [ ] 🇩🇪 Ich weiß: Autoausfüllen setzt eine Reihe aus zwei Startzellen fort.

---

**Navigation:**
- ← Previous: Open file `03_Lookup_Functions.md`
- → Next: Continue to file `05_Conditional_Formatting.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
