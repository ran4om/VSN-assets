**Navigation:**
- ← Previous: Open file `02_Nested_IF.md`
- → Next: Continue to file `04_Cell_References_and_AutoFill.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 03 Lookup Functions: VLOOKUP, HLOOKUP, XLOOKUP
# 03 Verweisfunktionen: SVERWEIS, WVERWEIS, XVERWEIS

## 📑 Contents / Inhalt

- [💡 VLOOKUP / SVERWEIS](#-vlookup--sverweis)
- [💡 Range lookup: TRUE or FALSE / Bereich_Verweis: WAHR oder FALSCH](#-range-lookup-true-or-false--bereich_verweis-wahr-oder-falsch)
- [💡 HLOOKUP / WVERWEIS](#-hlookup--wverweis)
- [💡 XLOOKUP / XVERWEIS](#-xlookup--xverweis)
- [📝 Exercises / Übungen](#-exercises--übungen)
- [✅ Self-check / Selbstcheck](#-self-check--selbstcheck)

## 🎯 Goals / Lernziele

- 🇬🇧 You pick the right lookup function and write it with a fixed table and the right 4th argument.
- 🇩🇪 Du wählst die passende Verweisfunktion und schreibst sie mit fixierter Tabelle und richtigem 4. Argument.

---

## 💡 VLOOKUP / SVERWEIS

### 🇬🇧 English

> **DEFINITION:** **VLOOKUP (SVERWEIS)** searches the **search criterion (Suchkriterium)** in the **first column** of a table and returns the value from the same row in another column. S = senkrecht: the search criterion is in a column, the table runs down.

- **English:** `VLOOKUP(lookup_value, table_array, col_index_num, [range_lookup])`
- **Deutsch:** `SVERWEIS(Suchkriterium; Matrix; Spaltenindex; [Bereich_Verweis])`
- **Matrix / table array (Matrix):** the lookup table. **Column index (Spaltenindex):** the result column, counted from 1 inside the Matrix.

**Example (Übung):** Sonnenschein & Co (sheet S_W_VERWEIS). Heizkosten table H4:I8: ab 30 m² 56 €, ab 55 m² 78 €, ab 75 m² 109 €, ab 95 m² 130 €, ab 125 m² 168 €.
- Search criterion B4 (m²), Matrix `$H$4:$I$8` (absolute, it must not move), column index 2, range lookup TRUE.
- English `=VLOOKUP(B4,$H$4:$I$8,2,TRUE)`, German `=SVERWEIS(B4;$H$4:$I$8;2;WAHR)`
- Rieser Martin, 56 m²: there is no row 56. The largest value ≤ 56 is 55 → 78 €.

📊 How Excel finds the value (cell D4, table H4:I8):

| Step | What happens |
| :--- | :--- |
| 1 | Excel takes 56 from B4. |
| 2 | It goes down the first table column (30, 55, 75, 95, 125) and stops at 55, the largest value ≤ 56. |
| 3 | It moves right to column 2 and returns 78 €. |

### 🇩🇪 Deutsch

> **DEFINITION:** Der **SVERWEIS (VLOOKUP)** sucht das **Suchkriterium (search criterion)** in der **ersten Spalte** einer Tabelle und liefert den Wert aus derselben Zeile in einer anderen Spalte. S = senkrecht: Das Suchkriterium steht in einer Spalte, die Tabelle läuft nach unten.

- **Deutsch:** `SVERWEIS(Suchkriterium; Matrix; Spaltenindex; [Bereich_Verweis])`
- **English:** `VLOOKUP(lookup_value, table_array, col_index_num, [range_lookup])`
- **Matrix (matrix / table array):** die Suchtabelle. **Spaltenindex (column index):** die Ergebnisspalte, gezählt ab 1 innerhalb der Matrix.

**Übung (Example):** Sonnenschein & Co (Blatt S_W_VERWEIS). Heizkostentabelle H4:I8: ab 30 m² 56 €, ab 55 m² 78 €, ab 75 m² 109 €, ab 95 m² 130 €, ab 125 m² 168 €.
- Suchkriterium B4 (m²), Matrix `$H$4:$I$8` (absolut, sie darf nicht wandern), Spaltenindex 2, Bereich_Verweis WAHR.
- Deutsch `=SVERWEIS(B4;$H$4:$I$8;2;WAHR)`, englisch `=VLOOKUP(B4,$H$4:$I$8,2,TRUE)`
- Rieser Martin, 56 m²: Es gibt keine Zeile 56. Der größte Wert ≤ 56 ist 55 → 78 €.

📊 So findet Excel den Wert (Zelle D4, Tabelle H4:I8):

| Schritt | Was passiert |
| :--- | :--- |
| 1 | Excel nimmt 56 aus B4. |
| 2 | Es geht die erste Tabellenspalte hinunter (30, 55, 75, 95, 125) und bleibt bei 55 stehen, dem größten Wert ≤ 56. |
| 3 | Es geht nach rechts in Spalte 2 und liefert 78 €. |

---

## 💡 Range lookup: TRUE or FALSE / Bereich_Verweis: WAHR oder FALSCH

### 🇬🇧 English

> **DEFINITION:** The 4th argument, **range lookup (Bereich_Verweis)**, sets how VLOOKUP and HLOOKUP search. If you leave it out, Excel uses TRUE.

| | TRUE (WAHR): approximate match (ungefähre Übereinstimmung) | FALSE (FALSCH): exact match (genaue Übereinstimmung) |
| :--- | :--- | :--- |
| Finds | largest value ≤ search criterion | exactly the search criterion |
| Table | first column sorted ascending | any order |
| Use | "ab" tables (ab m², ab Stock) | names, article numbers, tariffs |
| Missing | value below the first row → #N/A (#NV) | not in table → #N/A (#NV) |

⚡ **EXAM TIP:** With TRUE (WAHR) an unsorted table gives wrong values and no error. For text always write FALSE (FALSCH). The class Telefonabrechnung solution left out the 4th argument and only worked because the tariff names happen to be sorted.

**Example (Übung):** Telefonabrechnung with exact match. Tariff "Flower 7" in C13, price per minute to other mobile networks in column 3, 147 minutes in B15:
- English `=VLOOKUP($C$13,$A$5:$H$7,3,FALSE)*B15`, German `=SVERWEIS($C$13;$A$5:$H$7;3;FALSCH)*B15`
- Flower 7: 0.06 € · 147 = 8.82 €.

### 🇩🇪 Deutsch

> **DEFINITION:** Das 4. Argument, **Bereich_Verweis (range lookup)**, legt fest, wie SVERWEIS und WVERWEIS suchen. Lässt man es weg, nimmt Excel WAHR.

| | WAHR (TRUE): ungefähre Übereinstimmung (approximate match) | FALSCH (FALSE): genaue Übereinstimmung (exact match) |
| :--- | :--- | :--- |
| Findet | größten Wert ≤ Suchkriterium | genau das Suchkriterium |
| Tabelle | erste Spalte aufsteigend sortiert | beliebige Reihenfolge |
| Verwendung | "ab"-Tabellen (ab m², ab Stock) | Namen, Artikelnummern, Tarife |
| Fehlt der Wert | Wert unter der ersten Zeile → #NV (#N/A) | nicht in der Tabelle → #NV (#N/A) |

⚡ **EXAM TIP:** Mit WAHR liefert eine unsortierte Tabelle falsche Werte, aber keinen Fehler. Bei Text immer FALSCH schreiben. Die Klassenlösung zur Telefonabrechnung ließ das 4. Argument weg und funktionierte nur, weil die Tarifnamen zufällig sortiert sind.

**Übung (Example):** Telefonabrechnung mit genauer Übereinstimmung. Tarif "Flower 7" in C13, Minutenpreis zu anderen Mobilnetzen in Spalte 3, 147 Minuten in B15:
- Deutsch `=SVERWEIS($C$13;$A$5:$H$7;3;FALSCH)*B15`, englisch `=VLOOKUP($C$13,$A$5:$H$7,3,FALSE)*B15`
- Flower 7: 0,06 € · 147 = 8,82 €.

---

## 💡 HLOOKUP / WVERWEIS

### 🇬🇧 English

> **DEFINITION:** **HLOOKUP (WVERWEIS)** works like VLOOKUP for a table that lies across. W = waagrecht: the search criterion is in the **first row**, the result in a row below.

- **English:** `HLOOKUP(lookup_value, table_array, row_index_num, [range_lookup])`
- **Deutsch:** `WVERWEIS(Suchkriterium; Matrix; Zeilenindex; [Bereich_Verweis])`
- **Row index (Zeilenindex):** the result row, counted from 1 inside the Matrix.

**Example (Übung):** Liftgebühr, table I11:L12: ab Stock 1 → 15 €, 3 → 25 €, 5 → 35 €, 7 → 55 €.
- English `=HLOOKUP(C4,$I$11:$L$12,2,TRUE)`, German `=WVERWEIS(C4;$I$11:$L$12;2;WAHR)`
- Rieser Martin, Stock 1 → 15 €. Gesamt `=D4+E4` = 78 € + 15 € = 93 €.

📊 How Excel finds the value (cell E4, table I11:L12):

| Step | What happens |
| :--- | :--- |
| 1 | Excel takes Stock 1 from C4. |
| 2 | It goes along the first table row (1, 3, 5, 7) to Stock 1. |
| 3 | It moves down to row 2 and returns 15 €. |

### 🇩🇪 Deutsch

> **DEFINITION:** Der **WVERWEIS (HLOOKUP)** funktioniert wie der SVERWEIS, aber für eine quer liegende Tabelle. W = waagrecht: Das Suchkriterium steht in der **ersten Zeile**, das Ergebnis in einer Zeile darunter.

- **Deutsch:** `WVERWEIS(Suchkriterium; Matrix; Zeilenindex; [Bereich_Verweis])`
- **English:** `HLOOKUP(lookup_value, table_array, row_index_num, [range_lookup])`
- **Zeilenindex (row index):** die Ergebniszeile, gezählt ab 1 innerhalb der Matrix.

**Übung (Example):** Liftgebühr, Tabelle I11:L12: ab Stock 1 → 15 €, 3 → 25 €, 5 → 35 €, 7 → 55 €.
- Deutsch `=WVERWEIS(C4;$I$11:$L$12;2;WAHR)`, englisch `=HLOOKUP(C4,$I$11:$L$12,2,TRUE)`
- Rieser Martin, Stock 1 → 15 €. Gesamt `=D4+E4` = 78 € + 15 € = 93 €.

📊 So findet Excel den Wert (Zelle E4, Tabelle I11:L12):

| Schritt | Was passiert |
| :--- | :--- |
| 1 | Excel nimmt Stock 1 aus C4. |
| 2 | Es geht entlang der ersten Tabellenzeile (1, 3, 5, 7) zu Stock 1. |
| 3 | Es geht nach unten in Zeile 2 und liefert 15 €. |

---

## 💡 XLOOKUP / XVERWEIS

### 🇬🇧 English

> **DEFINITION:** **XLOOKUP (XVERWEIS)** takes the search column and the result column separately. So the search criterion does NOT have to be in the first column, and the result may lie to the left. Default is exact match.

- **English:** `XLOOKUP(lookup_value, lookup_array, return_array, [if_not_found], ...)`
- **Deutsch:** `XVERWEIS(Suchkriterium; Suchmatrix; Rückgabematrix; [wenn_nicht_gefunden]; ...)`
- **If not found (wenn_nicht_gefunden):** your own text instead of #N/A. Available in Microsoft 365 and Excel 2021.

**Example (Übung):** Sheet XVERWEIS: column A = Art.-Nr. (4711 to 4716), B = article name, C = price. Find the number, which is LEFT of the name.
- English `=XLOOKUP(E4,B4:B9,A4:A9,"nicht gefunden")`, German `=XVERWEIS(E4;B4:B9;A4:A9;"nicht gefunden")`
- "Zweigelt" → 4714. "Rotwein" → "nicht gefunden".

📊 Cells F4 and F5:

| Cell | Search value | Result |
| :--- | :--- | :--- |
| F4 | "Zweigelt" in column B | 4714 from column A, to the left |
| F5 | "Rotwein" | "nicht gefunden" |

⚡ **EXAM TIP:** Table runs down, search value in the first column → VLOOKUP. Table runs across → HLOOKUP. Search value not in the first column → XLOOKUP. Always fix the table with dollar signs before copying.

### 🇩🇪 Deutsch

> **DEFINITION:** Der **XVERWEIS (XLOOKUP)** bekommt Suchspalte und Ergebnisspalte getrennt. Darum muss das Suchkriterium NICHT in der ersten Spalte stehen, und das Ergebnis darf links davon liegen. Standard ist die genaue Übereinstimmung.

- **Deutsch:** `XVERWEIS(Suchkriterium; Suchmatrix; Rückgabematrix; [wenn_nicht_gefunden]; ...)`
- **English:** `XLOOKUP(lookup_value, lookup_array, return_array, [if_not_found], ...)`
- **wenn_nicht_gefunden (if not found):** eigener Text statt #NV. Gibt es in Microsoft 365 und Excel 2021.

**Übung (Example):** Blatt XVERWEIS: Spalte A = Art.-Nr. (4711 bis 4716), B = Artikelname, C = Preis. Gesucht ist die Nummer, die LINKS vom Namen steht.
- Deutsch `=XVERWEIS(E4;B4:B9;A4:A9;"nicht gefunden")`, englisch `=XLOOKUP(E4,B4:B9,A4:A9,"nicht gefunden")`
- "Zweigelt" → 4714. "Rotwein" → "nicht gefunden".

📊 Zellen F4 und F5:

| Zelle | Suchwert | Ergebnis |
| :--- | :--- | :--- |
| F4 | "Zweigelt" in Spalte B | 4714 aus Spalte A, links davon |
| F5 | "Rotwein" | "nicht gefunden" |

⚡ **EXAM TIP:** Tabelle läuft nach unten, Suchwert in der ersten Spalte → SVERWEIS. Tabelle liegt quer → WVERWEIS. Suchwert nicht in der ersten Spalte → XVERWEIS. Die Tabelle vor dem Kopieren immer mit Dollarzeichen fixieren.

---

## 📝 Exercises / Übungen

### 🇬🇧 English

**Extra practice (Zusatzübung).** A flat has 25 m². What does the VLOOKUP above show?

**Solution:** No value ≤ 25 in the first column (it starts at 30) → #N/A (#NV).

### 🇩🇪 Deutsch

**Zusatzübung (Extra practice).** Eine Wohnung hat 25 m². Was zeigt der SVERWEIS oben?

**Lösung:** Kein Wert ≤ 25 in der ersten Spalte (sie beginnt bei 30) → #NV (#N/A).

---

## ✅ Self-check / Selbstcheck

- [ ] 🇬🇧 I know VLOOKUP searches in the first column, HLOOKUP in the first row.
- [ ] 🇬🇧 I count the column or row index from 1 inside the Matrix.
- [ ] 🇬🇧 I write TRUE for "ab" tables and FALSE for names and numbers.
- [ ] 🇬🇧 I use XLOOKUP when the search value is not in the first column.
- [ ] 🇬🇧 I fix the Matrix with dollar signs before copying.
- [ ] 🇩🇪 Ich weiß: SVERWEIS sucht in der ersten Spalte, WVERWEIS in der ersten Zeile.
- [ ] 🇩🇪 Ich zähle Spalten- und Zeilenindex ab 1 innerhalb der Matrix.
- [ ] 🇩🇪 Ich schreibe WAHR für "ab"-Tabellen und FALSCH für Namen und Nummern.
- [ ] 🇩🇪 Ich nehme XVERWEIS, wenn der Suchwert nicht in der ersten Spalte steht.
- [ ] 🇩🇪 Ich fixiere die Matrix mit Dollarzeichen vor dem Kopieren.

---

**Navigation:**
- ← Previous: Open file `02_Nested_IF.md`
- → Next: Continue to file `04_Cell_References_and_AutoFill.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
