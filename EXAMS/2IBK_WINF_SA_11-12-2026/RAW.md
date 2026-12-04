# Wirtschaftsinformatik (WINF): Excel: Entscheidungsfunktionen, Verweise, Bezüge, Datenüberprüfung & Schutz

## [English]

[INFO] School uses German Excel, the screenshots show English Excel, so every term appears as **English (Deutsch)**. German Excel separates arguments with a semicolon (;) and writes decimals with a comma (1,2). English Excel uses a comma (,) and a decimal point (1.2).

### 1. Decision Functions (Entscheidungsfunktionen): IF, IFS, IF-AND, IF-OR

#### Structure of the IF function (Aufbau der WENN-Funktion)

[DEFINITION] The **IF function (WENN-Funktion)** checks a condition. If it is TRUE (WAHR), Excel shows the first result. If it is FALSE (FALSCH), Excel shows the second result.

- **English:** `IF(logical_test, value_if_true, value_if_false)`
- **Deutsch:** `WENN(Prüfung; Dann_Wert; Sonst_Wert)`
- **Logical test (Prüfung):** a comparison like `B4>35000`. Operators: = equal, <> not equal, > greater, < less, >= greater or equal, <= less or equal.
- Text results go in quotation marks ("Ja"). Numbers and cell references do not.

**Example / Übung:** Weinversand (sheet WENN). Discount (Rabatt) if the monthly order (Bestellmenge, column B) is above 35,000 bottles.
- Step 1: In C4 type English `=IF(B4>35000,"Ja","kein Rabatt")`, German `=WENN(B4>35000;"Ja";"kein Rabatt")`.
- Step 2: Copy down to C15 with the fill handle (Ausfüllkästchen).
- Result: Mai (38,600) to Oktober (37,300) get "Ja". The other 6 months get "kein Rabatt".

[DIAGRAM SUGGESTION: Screenshot of sheet WENN, C4 selected, formula bar showing =IF(B4>35000,"Ja","kein Rabatt"); label the three parts: logical test, value if true, value if false.]

[TIP] Typical traps: text without quotation marks gives #NAME?; a thousands separator inside a number (write 35000, never 35.000); > where the task says "ab / mindestens" (>=). "über / mehr als" means >, so exactly 35,000 gives "kein Rabatt".

#### IFS (WENNS)

[DEFINITION] **IFS (WENNS)** checks several conditions in order and returns the value of the first TRUE one. It replaces a nested IF with a flat list of test/value pairs.

- **English:** `IFS(logical_test1, value_if_true1, logical_test2, value_if_true2, ...)`
- **Deutsch:** `WENNS(Prüfung1; Wert1; Prüfung2; Wert2; ...)`

[INFO] IFS has no "else" part. If no test is TRUE, the result is #N/A (#NV). So the last test must catch the rest, for example TRUE (WAHR). IFS exists from Excel 2019.

#### IF with AND (WENN-UND): restrictive

[DEFINITION] **AND (UND)** returns TRUE only if **all** conditions are TRUE. Inside IF it is **restrictive (einschränkend)**: every extra condition makes "Ja" harder, so there are fewer hits.

- **English:** `IF(AND(test1, test2), value_if_true, value_if_false)`
- **Deutsch:** `WENN(UND(Prüfung1; Prüfung2); Dann_Wert; Sonst_Wert)`

**Example / Übung:** Gratislieferung (sheet UND_ODER): at least 40,000 bottles **and** Stammkunde.
- English `=IF(AND(C4>=40000,B4="Stammkunde"),"Ja","Nein")`
- German `=WENN(UND(C4>=40000;B4="Stammkunde");"Ja";"Nein")`

#### IF with OR (WENN-ODER): extended

[DEFINITION] **OR (ODER)** returns TRUE if **at least one** condition is TRUE. Inside IF it is **extended (erweitert)**: one condition is enough, so there are more hits.

- **English:** `IF(OR(test1, test2), value_if_true, value_if_false)`
- **Deutsch:** `WENN(ODER(Prüfung1; Prüfung2); Dann_Wert; Sonst_Wert)`

**Example / Übung:** Treuebonus (sheet UND_ODER): at least 40,000 bottles **or** Stammkunde.
- English `=IF(OR(C4>=40000,B4="Stammkunde"),"Ja","Nein")`
- German `=WENN(ODER(C4>=40000;B4="Stammkunde");"Ja";"Nein")`

| Kunde | Kundenart | Menge | AND: Gratislieferung | OR: Treuebonus |
| :--- | :--- | ---: | :--- | :--- |
| Hofer KG | Stammkunde | 52,000 | Ja | Ja |
| Gasthof Rieser | Neukunde | 61,000 | Nein | Ja |
| Pichler & Söhne | Stammkunde | 18,500 | Nein | Ja |
| Café Zeiler | Neukunde | 9,800 | Nein | Nein |
| Weinbar Staindl | Stammkunde | 44,000 | Ja | Ja |
| Hotel Schober | Neukunde | 40,000 | Nein | Ja |

AND gives 2 × "Ja", OR gives 5 × "Ja". Only Café Zeiler fails both conditions.

[DIAGRAM SUGGESTION: Two screenshots of sheet UND_ODER: D4 selected with the AND formula (2 green "Ja"), E4 selected with the OR formula (5 green "Ja"). Caption: AND = einschränkend, OR = erweitert.]

[TIP] AND and OR always sit inside the test of IF: `IF(AND(...),...)`, never `AND(IF(...))`. Close the AND bracket before "Ja".

**Example / Übung:** Extra practice. Hotel Schober is a Neukunde with exactly 40,000 bottles. Why Treuebonus "Ja" but Gratislieferung "Nein"?
- 40,000 >= 40,000 is TRUE. OR needs one TRUE → "Ja".
- AND also needs Stammkunde, which is FALSE → "Nein".

### 2. Nested IF Function (Verschachtelte WENN-Funktion)

#### How nesting works (Aufbau der Verschachtelung)

[DEFINITION] A **nested IF (verschachtelte WENN-Funktion)** has a second IF in the value-if-false part (Sonst_Wert). n results need n − 1 IFs. Every IF opens a bracket, and all of them close at the end.

- **English:** `=IF(test1, result1, IF(test2, result2, result3))`
- **Deutsch:** `=WENN(Prüfung1; Ergebnis1; WENN(Prüfung2; Ergebnis2; Ergebnis3))`

**Example / Übung:** Filmkategorien (sheet Film). Table G4:H6: Kinderfilm 12, Jugendfilm 18, nicht jugendfrei 18. Rule: up to 12 → Kinderfilm, under 18 → Jugendfilm, from 18 → nicht jugendfrei.
- Step 1: Age at most 12? `B4<=$H$4` → `$G$4`.
- Step 2: Otherwise a second IF: under 18? `B4<$H$5` → `$G$5`.
- Step 3: Otherwise `$G$6`.
- English `=IF(B4<=$H$4,$G$4,IF(B4<$H$5,$G$5,$G$6))`
- German `=WENN(B4<=$H$4;$G$4;WENN(B4<$H$5;$G$5;$G$6))`
- Results: Max Payne 16 → Jugendfilm, Blade Trinity 18 → nicht jugendfrei, Krabat 12 → Kinderfilm, Der Mondbär 0 → Kinderfilm, X-Men 12 → Kinderfilm, Bedtime Stories 0 → Kinderfilm, Gomorrha 16 → Jugendfilm.

[DIAGRAM SUGGESTION: Screenshot of sheet Film, C4 selected with the nested IF, table G4:H6 in yellow; plus a decision tree: Alter ≤ 12? → Kinderfilm; else Alter < 18? → Jugendfilm; else nicht jugendfrei.]

#### Order of the checks (Reihenfolge der Prüfungen)

[DEFINITION] Excel takes the first TRUE test and stops. So the **order of the checks (Reihenfolge der Prüfungen)** matters: with < or <= start at the smallest limit, with > or >= start at the largest limit.

- **Why B4<=12 comes first:** if Excel checked `B4<18` first, a film with age 0 or 12 would also pass and become "Jugendfilm". It would never reach the Kinderfilm test.

**Example / Übung:** Betriebsabrechnungsbogen (class workbook). Heizkosten ab 30 m² 56 €, ab 55 m² 78 €, ab 75 m² 109 €, ab 95 m² 130 €, ab 125 m² 168 € (B16:C20). It uses >=, so it starts with the largest limit.
- English `=IF(C3>=$B$20,$C$20,IF(C3>=$B$19,$C$19,IF(C3>=$B$18,$C$18,IF(C3>=$B$17,$C$17,$C$16))))`
- German `=WENN(C3>=$B$20;$C$20;WENN(C3>=$B$19;$C$19;WENN(C3>=$B$18;$C$18;WENN(C3>=$B$17;$C$17;$C$16))))`
- Rieser Martin, 56 m²: ≥ 125 no, ≥ 95 no, ≥ 75 no, ≥ 55 yes → 78 €. 4 IFs, 4 closing brackets.

[TIP] Before Enter, check: (1) order of the tests, (2) one closing bracket per IF, (3) dollar signs on the table cells so the formula can be copied. If Excel rejects the formula, count the brackets first.

#### Nested IF or IFS? (Verschachtelte WENN oder WENNS?)

[DEFINITION] Nested IF and **IFS (WENNS)** give the same results. IFS lists the test/value pairs in one bracket, but the last case needs its own test.

- English `=IFS(B4<=$H$4,$G$4,B4<$H$5,$G$5,B4>=$H$5,$G$6)`
- German `=WENNS(B4<=$H$4;$G$4;B4<$H$5;$G$5;B4>=$H$5;$G$6)`
- If the SA asks for a "verschachtelte WENN-Funktion", write nested IF.

[DIAGRAM SUGGESTION: Screenshot of sheet Film with column C (nested IF) and column D (IFS) side by side, D4 selected; both columns show the same categories.]

**Example / Übung:** Extra practice. Points in B2: from 90 Sehr gut, from 80 Gut, from 65 Befriedigend, from 50 Genügend, below Nicht genügend. What do 72, 50 and 49 give?
- "from" means >=, so start at 90. 5 results → 4 IFs → 4 closing brackets.
- English `=IF(B2>=90,"Sehr gut",IF(B2>=80,"Gut",IF(B2>=65,"Befriedigend",IF(B2>=50,"Genügend","Nicht genügend"))))`
- German `=WENN(B2>=90;"Sehr gut";WENN(B2>=80;"Gut";WENN(B2>=65;"Befriedigend";WENN(B2>=50;"Genügend";"Nicht genügend"))))`
- Solution: 72 → Befriedigend, 50 → Genügend (50 >= 50 is TRUE), 49 → Nicht genügend.

### 3. Lookup Functions (Verweisfunktionen): VLOOKUP, HLOOKUP, XLOOKUP

#### VLOOKUP (SVERWEIS): vertical

[DEFINITION] **VLOOKUP (SVERWEIS)** searches the **search criterion (Suchkriterium)** in the **first column** of a table and returns the value from the same row in another column. S = senkrecht: the search criterion is in a column, the table runs down.

- **English:** `VLOOKUP(lookup_value, table_array, col_index_num, [range_lookup])`
- **Deutsch:** `SVERWEIS(Suchkriterium; Matrix; Spaltenindex; [Bereich_Verweis])`
- **Matrix / table array (Matrix):** the lookup table. **Column index (Spaltenindex):** the result column, counted from 1 inside the Matrix.

**Example / Übung:** Sonnenschein & Co (sheet S_W_VERWEIS). Heizkosten table H4:I8: ab 30 m² 56 €, ab 55 m² 78 €, ab 75 m² 109 €, ab 95 m² 130 €, ab 125 m² 168 €.
- Search criterion B4 (m²), Matrix `$H$4:$I$8` (absolute, it must not move), column index 2, range lookup TRUE.
- English `=VLOOKUP(B4,$H$4:$I$8,2,TRUE)`, German `=SVERWEIS(B4;$H$4:$I$8;2;WAHR)`
- Rieser Martin, 56 m²: there is no row 56. The largest value ≤ 56 is 55 → 78 €.

[DIAGRAM SUGGESTION: Screenshot of sheet S_W_VERWEIS, D4 selected with the VLOOKUP formula, table H4:I8 in yellow; arrow from 56 down the first table column to 55, then right to 78 €.]

#### Range lookup: TRUE or FALSE (Bereich_Verweis: WAHR oder FALSCH)

[DEFINITION] The 4th argument, **range lookup (Bereich_Verweis)**, sets how VLOOKUP and HLOOKUP search. If you leave it out, Excel uses TRUE.

| | TRUE (WAHR): approximate match (ungefähre Übereinstimmung) | FALSE (FALSCH): exact match (genaue Übereinstimmung) |
| :--- | :--- | :--- |
| Finds | largest value ≤ search criterion | exactly the search criterion |
| Table | first column sorted ascending | any order |
| Use | "ab" tables (ab m², ab Stock) | names, article numbers, tariffs |
| Missing | value below the first row → #N/A (#NV) | not in table → #N/A (#NV) |

[TIP] With TRUE (WAHR) an unsorted table gives wrong values and no error. For text always write FALSE (FALSCH). The class Telefonabrechnung solution left out the 4th argument and only worked because the tariff names happen to be sorted.

**Example / Übung:** Telefonabrechnung with exact match. Tariff "Flower 7" in C13, price per minute to other mobile networks in column 3, 147 minutes in B15:
- English `=VLOOKUP($C$13,$A$5:$H$7,3,FALSE)*B15`, German `=SVERWEIS($C$13;$A$5:$H$7;3;FALSCH)*B15`
- Flower 7: 0.06 € · 147 = 8.82 €.

#### HLOOKUP (WVERWEIS): horizontal

[DEFINITION] **HLOOKUP (WVERWEIS)** works like VLOOKUP for a table that lies across. W = waagrecht: the search criterion is in the **first row**, the result in a row below.

- **English:** `HLOOKUP(lookup_value, table_array, row_index_num, [range_lookup])`
- **Deutsch:** `WVERWEIS(Suchkriterium; Matrix; Zeilenindex; [Bereich_Verweis])`
- **Row index (Zeilenindex):** the result row, counted from 1 inside the Matrix.

**Example / Übung:** Liftgebühr, table I11:L12: ab Stock 1 → 15 €, 3 → 25 €, 5 → 35 €, 7 → 55 €.
- English `=HLOOKUP(C4,$I$11:$L$12,2,TRUE)`, German `=WVERWEIS(C4;$I$11:$L$12;2;WAHR)`
- Rieser Martin, Stock 1 → 15 €. Gesamt `=D4+E4` = 78 € + 15 € = 93 €.

[DIAGRAM SUGGESTION: Screenshot of sheet S_W_VERWEIS, E4 selected with the HLOOKUP formula, table I11:L12 in yellow; arrow along the first row to Stock 1, then down to 15 €.]

#### XLOOKUP (XVERWEIS): the "joker"

[DEFINITION] **XLOOKUP (XVERWEIS)** takes the search column and the result column separately. So the search criterion does NOT have to be in the first column, and the result may lie to the left. Default is exact match.

- **English:** `XLOOKUP(lookup_value, lookup_array, return_array, [if_not_found], ...)`
- **Deutsch:** `XVERWEIS(Suchkriterium; Suchmatrix; Rückgabematrix; [wenn_nicht_gefunden]; ...)`
- **If not found (wenn_nicht_gefunden):** your own text instead of #N/A. Available in Microsoft 365 and Excel 2021.

**Example / Übung:** Sheet XVERWEIS: column A = Art.-Nr. (4711 to 4716), B = article name, C = price. Find the number, which is LEFT of the name.
- English `=XLOOKUP(E4,B4:B9,A4:A9,"nicht gefunden")`, German `=XVERWEIS(E4;B4:B9;A4:A9;"nicht gefunden")`
- "Zweigelt" → 4714. "Rotwein" → "nicht gefunden".

[DIAGRAM SUGGESTION: Screenshot of sheet XVERWEIS, F4 selected with the XLOOKUP formula; arrow from "Zweigelt" in column B left to 4714 in column A; F5 shows "nicht gefunden".]

[TIP] Table runs down, search value in the first column → VLOOKUP. Table runs across → HLOOKUP. Search value not in the first column → XLOOKUP. Always fix the table with dollar signs before copying.

**Example / Übung:** Extra practice. A flat has 25 m². What does the VLOOKUP above show? Solution: no value ≤ 25 → #N/A (#NV).

### 4. Cell References and AutoFill (Bezüge und Autoausfüllen)

#### Relative reference (relativer Bezug)

[DEFINITION] A **relative reference (relativer Bezug)** like `B5` shifts when copied. `=B5+C5` in D5 becomes `=B6+C6` in D6. That is the normal case.

#### Absolute reference (absoluter Bezug)

[DEFINITION] An **absolute reference (absoluter / fixer Bezug)** like `$B$2` never changes when copied. The dollar sign before the letter fixes the column, before the number it fixes the row.

**Example / Übung:** Sheet Bezuege. B2 = VAT rate (MwSt) 20 %. C5 `=B5*$B$2`, D5 `=B5+C5` (same in both languages). Copied down, C6 becomes `=B6*$B$2`.
- H2Ö 1 l Wasser 0.89 € → VAT 0.18 €, gross 1.07 €. Zweigelt 8.50 € → 1.70 €, 10.20 €.

[TIP] Most common SA mistake: no dollar signs before copying. `=B5*B2` becomes `=B6*B3` in C6. B3 is empty → VAT 0 €. Ask yourself: which cell must stay fixed?

#### Mixed reference (gemischter Bezug)

[DEFINITION] A **mixed reference (gemischter Bezug)** fixes one part: `$F5` fixes column F, `G$4` fixes row 4. Use it for tables that calculate in two directions.

**Example / Übung:** Discount table (sheet Bezuege): prices F5:F8 (10, 20, 50, 100 €), discounts G4:I4 (5 %, 10 %, 15 %).
- G5: `=$F5*(1-G$4)`. Copy right to I5, then down to row 8.
- 10 € → 9.50 / 9.00 / 8.50 €. 100 € → 95 / 90 / 85 €.

[DIAGRAM SUGGESTION: Screenshot of sheet Bezuege with Formulas › Show Formulas (Formeln › Formeln anzeigen): column C shows =B5*$B$2, =B6*$B$2 ...; second screenshot with I8 selected showing =$F8*(1-I$4).]

#### The F4 key (F4-Taste)

[DEFINITION] Click into a reference and press **F4 (F4-Taste)** to cycle: `A1` → `$A$1` → `A$1` → `$A1` → `A1`. On many laptops use Fn + F4.

#### AutoFill (Autoausfüllen)

[DEFINITION] **AutoFill (Autoausfüllen)** copies a cell or continues a series when you drag the **fill handle (Ausfüllkästchen)**, the small square at the bottom right of a cell. The pointer becomes a thin black cross.

- Formulas: relative references shift, absolute ones stay.
- Series: Woche 1 → Woche 2, Jänner → Februar, a date day by day.
- Two cells 5 and 10 selected → 15, 20 ... One number alone is only copied.
- Double-click on the fill handle fills down to the end of the neighbouring column.

**Example / Übung:** Sheet Autoausfuellen: A4 "Woche 1", B4:B5 = 5 and 10, C4:C5 = 04.01.2027 and 11.01.2027. Select and drag to row 15.
- Result: Woche 1 to Woche 12, 5 to 60, Mondays up to 22.03.2027.

[DIAGRAM SUGGESTION: Screenshot while dragging the fill handle down from A4 (tooltip "Woche 12"), then the finished columns.]

**Example / Übung:** Extra practice.
- a) G5 `=$F5*(1-G$4)` is copied to I8. Formula and result? Solution: `=$F8*(1-I$4)` = 100 € · 0.85 = 85 €.
- b) Row 10 of sheet Autoausfuellen? Solution: Woche 7, 35, 15.02.2027.

### 5. Conditional Formatting (Bedingte Formatierung)

#### Rule with a cell reference (Regel mit Zellbezug)

[DEFINITION] **Conditional formatting (bedingte Formatierung)** formats cells automatically when they meet a rule. A **rule with a cell reference (Regel mit Zellbezug)** compares with a cell instead of a fixed number, so changing that cell updates the highlighting.

- **Path:** Home › Conditional Formatting › New Rule › Use a formula to determine which cells to format = Start › Bedingte Formatierung › Neue Regel › Formel zur Ermittlung der zu formatierenden Zellen verwenden.
- Manage Rules (Regeln verwalten) edits or deletes rules.

**Example / Übung:** Sheet Bedingt, Zielmenge 40,000 in F2.
- Step 1: Select A4:B15.
- Step 2: Rule `=$B4>=$F$2`, pink fill.
- Result: Juni, Juli, August, September (4 months).
- `$F$2`: every row uses the same target. `$B4`: the column is fixed, so column A also checks B. The row stays relative, so each row checks its own value.

[TIP] "Die Markierung soll sich bei Änderung von F2 anpassen" means the rule must use `$F$2`, not the number 40000.

#### Data bars (Datenbalken)

[DEFINITION] **Data bars (Datenbalken)** draw a bar in each cell. Longer bar = larger value. Path: Home › Conditional Formatting › Data Bars = Start › Bedingte Formatierung › Datenbalken. On sheet Bedingt (column C) Juli (104,000) has the longest bar.

#### Colour scales (Farbskalen)

[DEFINITION] **Colour scales (Farbskalen)** colour cells along a colour gradient. Red-Yellow-Green: smallest value red, middle yellow, largest green. Path: Home › Conditional Formatting › Color Scales = Start › Bedingte Formatierung › Farbskalen.

**Example / Übung:** Sheet Farbskala, sales of 4 branches per quarter (B4:E7, in T€). Enns Q1 (15) is red, Linz Q3 (78) is green.

[DIAGRAM SUGGESTION: Screenshot of sheet Bedingt (pink rows, data bars in column C), of the Rules Manager showing =$B4>=$F$2, and of sheet Farbskala with the colour scale.]

**Example / Übung:** Extra practice. F2 is changed to 35,000. How many months are pink? Solution: 6 (Mai and Oktober join).

### 6. Data Validation (Datenüberprüfung)

#### Allowed entries (Zulässigkeit von Eingaben)

[DEFINITION] **Data validation (Datenüberprüfung)** sets which entries a cell accepts. Path: Data › Data Validation = Daten › Datenüberprüfung. Tabs: Settings (Einstellungen), Input Message (Eingabemeldung), Error Alert (Fehlermeldung).

- **Allow (Zulassen):** Whole number (Ganze Zahl), Decimal (Dezimal), List (Liste), Date (Datum), Text length (Textlänge), Custom (Benutzerdefiniert).

**Example / Übung:** Sheet Daten, C4:C8: Allow Whole number, between 1 and 500. Allowed: 120, 500. Rejected: 0, 900, 12.5.

#### Drop-down list (Dropdownliste)

[DEFINITION] A **drop-down list (Dropdownliste)** offers fixed entries to pick from. Allow: List (Liste), Source (Quelle): `Stammkunde,Neukunde` in English Excel, `Stammkunde;Neukunde` in German Excel, or a cell range.

**Example / Übung:** Sheet Daten, B4:B8 → List with source Stammkunde, Neukunde, "In-cell dropdown" (Zellendropdown) ticked. An arrow appears next to the cell.

[DIAGRAM SUGGESTION: Data Validation dialog with Allow = List and Source = Stammkunde,Neukunde; the open drop-down list in sheet Daten.]

#### Input message and error alert (Eingabemeldung und Fehlermeldung)

[DEFINITION] An **input message (Eingabemeldung)** appears when the cell is selected. An **error alert (Fehlermeldung)** appears after a wrong entry.

| Style (Typ) | After a wrong entry |
| :--- | :--- |
| Stop (Stopp) | entry blocked: Retry or Cancel |
| Warning (Warnung) | "Continue?": Yes keeps the wrong value |
| Information | OK keeps the wrong value |

**Example / Übung:** B4:B8 input message title "Kundenart", text "Bitte aus der Liste wählen." C4:C8 error alert Stop, title "Ungültige Menge", text "Bitte eine ganze Zahl von 1 bis 500 eingeben." Typing 900 → blocked.

[DIAGRAM SUGGESTION: Screenshot of the stop box "Ungültige Menge" after 900 was typed in C6.]

[TIP] Only Stop really blocks. With Warning or Information the wrong value can stay. Select the whole range before you open the dialog.

**Example / Übung:** Extra practice.
- a) Only grades 1 to 5? Solution: Whole number, between, minimum 1, maximum 5.
- b) "Stammkundin" typed into the list cell (style Stop)? Solution: blocked, the word is not in the list.

### 7. Protection (Schutz): Sheet, Workbook, File

#### Protect Sheet (Blattschutz)

[DEFINITION] **Protect Sheet (Blatt schützen / Blattschutz)** blocks changes to locked cells. Path: Review › Protect Sheet = Überprüfen › Blatt schützen. All cells are locked by default, but locking only works once the sheet is protected.

- Unlock input cells first: Format Cells › Protection › untick Locked = Zellen formatieren › Schutz › Gesperrt (Ctrl/Strg + 1).
- Remove it: Review › Unprotect Sheet = Überprüfen › Blattschutz aufheben.

**Example / Übung:** Sheet Schutz: B3 = 100 (input, unlocked), B4 `=B3*1.2` (German `=B3*1,2`, locked) = 120.
- Unlock B3, then protect the sheet. B3 → 250, B4 shows 300. Typing in B4 is refused.

[TIP] Order: 1. unlock input cells, 2. protect the sheet. Unlocking without protecting protects nothing.

#### Protect Workbook structure (Arbeitsmappenschutz)

[DEFINITION] **Protect Workbook structure (Arbeitsmappe schützen / Arbeitsmappenschutz)** stops adding, deleting, renaming, moving and hiding sheets. Cell contents stay editable. Path: Review › Protect Workbook = Überprüfen › Arbeitsmappe schützen.

#### File protection (Dateischutz)

[DEFINITION] **File protection (Dateischutz)** puts a password on the whole file.

- **Encrypt with Password (Mit Kennwort verschlüsseln):** File › Info › Protect Workbook = Datei › Informationen › Arbeitsmappe schützen. Nobody opens the file without the password.
- **General Options (Allgemeine Optionen):** File › Save As › Tools › General Options = Speichern unter › Tools › Allgemeine Optionen. Password to open (Kennwort zum Öffnen) or password to modify (Kennwort zum Ändern). Without the second one the file opens read-only.

[INFO] A forgotten password cannot be recovered.

[DIAGRAM SUGGESTION: Screenshots: Protect Sheet dialog, Protect Structure and Windows dialog, File › Info › Protect Workbook menu.]

**Example / Übung:** Extra practice. Which protection?
- a) Formulas must not be overwritten → Blattschutz (input cells unlocked).
- b) Sheets must not be deleted or renamed → Arbeitsmappenschutz.
- c) Strangers must not open the file → Dateischutz, password to open.

## [Deutsch]

[INFO] In der Schule arbeitest du mit deutschem Excel, die Screenshots zeigen englisches Excel. Darum steht jeder Begriff als **English (Deutsch)** da. Deutsches Excel trennt Argumente mit Strichpunkt (;) und schreibt Dezimalzahlen mit Komma (1,2). Englisches Excel verwendet Komma (,) und Dezimalpunkt (1.2).

### 1. Entscheidungsfunktionen: WENN, WENNS, WENN-UND, WENN-ODER

#### Aufbau der WENN-Funktion (IF)

[DEFINITION] Die **WENN-Funktion (IF)** prüft eine Bedingung. Ist sie WAHR (TRUE), zeigt Excel das erste Ergebnis. Ist sie FALSCH (FALSE), zeigt Excel das zweite.

- **Deutsch:** `WENN(Prüfung; Dann_Wert; Sonst_Wert)`
- **English:** `IF(logical_test, value_if_true, value_if_false)`
- **Prüfung (logical test):** ein Vergleich wie `B4>35000`. Operatoren: = gleich, <> ungleich, > größer, < kleiner, >= größer oder gleich, <= kleiner oder gleich.
- Text steht unter Anführungszeichen ("Ja"). Zahlen und Zellbezüge nicht.

**Example / Übung:** Weinversand (Blatt WENN). Rabatt, wenn die Monatsbestellung (Bestellmenge, Spalte B) über 35.000 Flaschen liegt.
- Schritt 1: In C4 eingeben, deutsch `=WENN(B4>35000;"Ja";"kein Rabatt")`, englisch `=IF(B4>35000,"Ja","kein Rabatt")`.
- Schritt 2: Mit dem Ausfüllkästchen (fill handle) bis C15 kopieren.
- Ergebnis: Mai (38.600) bis Oktober (37.300) bekommen "Ja". Die anderen 6 Monate bekommen "kein Rabatt".

[DIAGRAM SUGGESTION: Screenshot von Blatt WENN, C4 markiert, Bearbeitungsleiste zeigt =IF(B4>35000,"Ja","kein Rabatt"); die drei Teile beschriften: Prüfung, Dann_Wert, Sonst_Wert.]

[TIP] Typische Fallen: Text ohne Anführungszeichen ergibt #NAME?; Tausenderpunkt in der Zahl (schreib 35000, nie 35.000); > statt >=, wenn die Angabe "ab / mindestens" sagt. "über / mehr als" heißt >, also ergibt genau 35.000 "kein Rabatt".

#### WENNS (IFS)

[DEFINITION] **WENNS (IFS)** prüft mehrere Bedingungen der Reihe nach und liefert den Wert der ersten WAHREN. Sie ersetzt eine verschachtelte WENN durch eine flache Liste aus Paaren (Prüfung, Wert).

- **Deutsch:** `WENNS(Prüfung1; Wert1; Prüfung2; Wert2; ...)`
- **English:** `IFS(logical_test1, value_if_true1, logical_test2, value_if_true2, ...)`

[INFO] WENNS hat keinen Sonst-Teil. Ist keine Prüfung WAHR, erscheint #NV (#N/A). Die letzte Prüfung muss also den Rest abdecken, zum Beispiel WAHR (TRUE). WENNS gibt es ab Excel 2019.

#### WENN mit UND (IF-AND): einschränkend

[DEFINITION] **UND (AND)** liefert nur WAHR, wenn **alle** Bedingungen WAHR sind. In der WENN ist sie **einschränkend (restrictive)**: Jede weitere Bedingung macht ein "Ja" schwerer, es gibt weniger Treffer.

- **Deutsch:** `WENN(UND(Prüfung1; Prüfung2); Dann_Wert; Sonst_Wert)`
- **English:** `IF(AND(test1, test2), value_if_true, value_if_false)`

**Example / Übung:** Gratislieferung (Blatt UND_ODER): mindestens 40.000 Flaschen **und** Stammkunde.
- Deutsch `=WENN(UND(C4>=40000;B4="Stammkunde");"Ja";"Nein")`
- Englisch `=IF(AND(C4>=40000,B4="Stammkunde"),"Ja","Nein")`

#### WENN mit ODER (IF-OR): erweitert

[DEFINITION] **ODER (OR)** liefert WAHR, wenn **mindestens eine** Bedingung WAHR ist. In der WENN ist sie **erweitert (extended)**: Eine Bedingung reicht, es gibt mehr Treffer.

- **Deutsch:** `WENN(ODER(Prüfung1; Prüfung2); Dann_Wert; Sonst_Wert)`
- **English:** `IF(OR(test1, test2), value_if_true, value_if_false)`

**Example / Übung:** Treuebonus (Blatt UND_ODER): mindestens 40.000 Flaschen **oder** Stammkunde.
- Deutsch `=WENN(ODER(C4>=40000;B4="Stammkunde");"Ja";"Nein")`
- Englisch `=IF(OR(C4>=40000,B4="Stammkunde"),"Ja","Nein")`

| Kunde | Kundenart | Menge | UND: Gratislieferung | ODER: Treuebonus |
| :--- | :--- | ---: | :--- | :--- |
| Hofer KG | Stammkunde | 52.000 | Ja | Ja |
| Gasthof Rieser | Neukunde | 61.000 | Nein | Ja |
| Pichler & Söhne | Stammkunde | 18.500 | Nein | Ja |
| Café Zeiler | Neukunde | 9.800 | Nein | Nein |
| Weinbar Staindl | Stammkunde | 44.000 | Ja | Ja |
| Hotel Schober | Neukunde | 40.000 | Nein | Ja |

UND ergibt 2 × "Ja", ODER ergibt 5 × "Ja". Nur Café Zeiler erfüllt keine der beiden Bedingungen.

[DIAGRAM SUGGESTION: Zwei Screenshots von Blatt UND_ODER: D4 markiert mit der UND-Formel (2 grüne "Ja"), E4 markiert mit der ODER-Formel (5 grüne "Ja"). Beschriftung: UND = einschränkend, ODER = erweitert.]

[TIP] UND und ODER stehen immer in der Prüfung der WENN: `WENN(UND(...);...)`, nie `UND(WENN(...))`. Die UND-Klammer vor "Ja" schließen.

**Example / Übung:** Zusatzübung. Hotel Schober ist Neukunde mit genau 40.000 Flaschen. Warum Treuebonus "Ja", aber Gratislieferung "Nein"?
- 40.000 >= 40.000 ist WAHR. ODER braucht ein WAHR → "Ja".
- UND braucht auch Stammkunde, das ist FALSCH → "Nein".

### 2. Verschachtelte WENN-Funktion

#### Aufbau der Verschachtelung (how nesting works)

[DEFINITION] Eine **verschachtelte WENN-Funktion (nested IF)** hat eine zweite WENN im Sonst_Wert (value if false). n Ergebnisse brauchen n − 1 WENN. Jede WENN öffnet eine Klammer, alle schließen am Ende.

- **Deutsch:** `=WENN(Prüfung1; Ergebnis1; WENN(Prüfung2; Ergebnis2; Ergebnis3))`
- **English:** `=IF(test1, result1, IF(test2, result2, result3))`

**Example / Übung:** Filmkategorien (Blatt Film). Tabelle G4:H6: Kinderfilm 12, Jugendfilm 18, nicht jugendfrei 18. Regel: bis 12 → Kinderfilm, unter 18 → Jugendfilm, ab 18 → nicht jugendfrei.
- Schritt 1: Alter höchstens 12? `B4<=$H$4` → `$G$4`.
- Schritt 2: Sonst eine zweite WENN: unter 18? `B4<$H$5` → `$G$5`.
- Schritt 3: Sonst `$G$6`.
- Deutsch `=WENN(B4<=$H$4;$G$4;WENN(B4<$H$5;$G$5;$G$6))`
- Englisch `=IF(B4<=$H$4,$G$4,IF(B4<$H$5,$G$5,$G$6))`
- Ergebnisse: Max Payne 16 → Jugendfilm, Blade Trinity 18 → nicht jugendfrei, Krabat 12 → Kinderfilm, Der Mondbär 0 → Kinderfilm, X-Men 12 → Kinderfilm, Bedtime Stories 0 → Kinderfilm, Gomorrha 16 → Jugendfilm.

[DIAGRAM SUGGESTION: Screenshot von Blatt Film, C4 markiert mit der verschachtelten WENN, Tabelle G4:H6 gelb; dazu ein Entscheidungsbaum: Alter ≤ 12? → Kinderfilm; sonst Alter < 18? → Jugendfilm; sonst nicht jugendfrei.]

#### Reihenfolge der Prüfungen (order of the checks)

[DEFINITION] Excel nimmt die erste WAHRE Prüfung und hört auf. Darum zählt die **Reihenfolge der Prüfungen (order of the checks)**: Bei < oder <= mit der kleinsten Grenze beginnen, bei > oder >= mit der größten.

- **Warum B4<=12 zuerst kommt:** Würde Excel zuerst `B4<18` prüfen, wäre auch ein Film mit Alter 0 oder 12 "unter 18" und damit "Jugendfilm". Die Kinderfilm-Prüfung käme nie dran.

**Example / Übung:** Betriebsabrechnungsbogen (Klassen-Arbeitsmappe). Heizkosten ab 30 m² 56 €, ab 55 m² 78 €, ab 75 m² 109 €, ab 95 m² 130 €, ab 125 m² 168 € (B16:C20). Die Formel verwendet >=, also beginnt sie mit der größten Grenze.
- Deutsch `=WENN(C3>=$B$20;$C$20;WENN(C3>=$B$19;$C$19;WENN(C3>=$B$18;$C$18;WENN(C3>=$B$17;$C$17;$C$16))))`
- Englisch `=IF(C3>=$B$20,$C$20,IF(C3>=$B$19,$C$19,IF(C3>=$B$18,$C$18,IF(C3>=$B$17,$C$17,$C$16))))`
- Rieser Martin, 56 m²: ≥ 125 nein, ≥ 95 nein, ≥ 75 nein, ≥ 55 ja → 78 €. 4 WENN, 4 schließende Klammern.

[TIP] Vor dem Enter prüfen: (1) Reihenfolge der Prüfungen, (2) eine schließende Klammer pro WENN, (3) Dollarzeichen bei den Tabellenzellen, damit die Formel kopierbar ist. Lehnt Excel die Formel ab, zuerst die Klammern zählen.

#### Verschachtelte WENN oder WENNS? (nested IF or IFS?)

[DEFINITION] Verschachtelte WENN und **WENNS (IFS)** liefern dieselben Ergebnisse. WENNS listet die Paare aus Prüfung und Wert in einer Klammer auf, der letzte Fall braucht aber eine eigene Prüfung.

- Deutsch `=WENNS(B4<=$H$4;$G$4;B4<$H$5;$G$5;B4>=$H$5;$G$6)`
- Englisch `=IFS(B4<=$H$4,$G$4,B4<$H$5,$G$5,B4>=$H$5,$G$6)`
- Verlangt die SA eine "verschachtelte WENN-Funktion", schreib eine verschachtelte WENN.

[DIAGRAM SUGGESTION: Screenshot von Blatt Film mit Spalte C (verschachtelte WENN) und Spalte D (WENNS) nebeneinander, D4 markiert; beide Spalten zeigen dieselben Kategorien.]

**Example / Übung:** Zusatzübung. Punkte in B2: ab 90 Sehr gut, ab 80 Gut, ab 65 Befriedigend, ab 50 Genügend, darunter Nicht genügend. Was ergeben 72, 50 und 49?
- "ab" heißt >=, also bei 90 beginnen. 5 Ergebnisse → 4 WENN → 4 schließende Klammern.
- Deutsch `=WENN(B2>=90;"Sehr gut";WENN(B2>=80;"Gut";WENN(B2>=65;"Befriedigend";WENN(B2>=50;"Genügend";"Nicht genügend"))))`
- Englisch `=IF(B2>=90,"Sehr gut",IF(B2>=80,"Gut",IF(B2>=65,"Befriedigend",IF(B2>=50,"Genügend","Nicht genügend"))))`
- Lösung: 72 → Befriedigend, 50 → Genügend (50 >= 50 ist WAHR), 49 → Nicht genügend.

### 3. Verweisfunktionen: S-Verweis, W-Verweis, X-Verweis (VLOOKUP, HLOOKUP, XLOOKUP)

#### SVERWEIS (VLOOKUP): senkrecht

[DEFINITION] Der **SVERWEIS (VLOOKUP)** sucht das **Suchkriterium (search criterion)** in der **ersten Spalte** einer Tabelle und liefert den Wert aus derselben Zeile in einer anderen Spalte. S = senkrecht: Das Suchkriterium steht in einer Spalte, die Tabelle läuft nach unten.

- **Deutsch:** `SVERWEIS(Suchkriterium; Matrix; Spaltenindex; [Bereich_Verweis])`
- **English:** `VLOOKUP(lookup_value, table_array, col_index_num, [range_lookup])`
- **Matrix (matrix / table array):** die Suchtabelle. **Spaltenindex (column index):** die Ergebnisspalte, gezählt ab 1 innerhalb der Matrix.

**Example / Übung:** Sonnenschein & Co (Blatt S_W_VERWEIS). Heizkostentabelle H4:I8: ab 30 m² 56 €, ab 55 m² 78 €, ab 75 m² 109 €, ab 95 m² 130 €, ab 125 m² 168 €.
- Suchkriterium B4 (m²), Matrix `$H$4:$I$8` (absolut, sie darf nicht wandern), Spaltenindex 2, Bereich_Verweis WAHR.
- Deutsch `=SVERWEIS(B4;$H$4:$I$8;2;WAHR)`, englisch `=VLOOKUP(B4,$H$4:$I$8,2,TRUE)`
- Rieser Martin, 56 m²: Es gibt keine Zeile 56. Der größte Wert ≤ 56 ist 55 → 78 €.

[DIAGRAM SUGGESTION: Screenshot von Blatt S_W_VERWEIS, D4 markiert mit der SVERWEIS-Formel, Tabelle H4:I8 gelb; Pfeil von 56 die erste Tabellenspalte hinunter bis 55, dann nach rechts zu 78 €.]

#### Bereich_Verweis: WAHR oder FALSCH (range lookup: TRUE or FALSE)

[DEFINITION] Das 4. Argument, **Bereich_Verweis (range lookup)**, legt fest, wie SVERWEIS und WVERWEIS suchen. Lässt man es weg, nimmt Excel WAHR.

| | WAHR (TRUE): ungefähre Übereinstimmung (approximate match) | FALSCH (FALSE): genaue Übereinstimmung (exact match) |
| :--- | :--- | :--- |
| Findet | größten Wert ≤ Suchkriterium | genau das Suchkriterium |
| Tabelle | erste Spalte aufsteigend sortiert | beliebige Reihenfolge |
| Verwendung | "ab"-Tabellen (ab m², ab Stock) | Namen, Artikelnummern, Tarife |
| Fehlt der Wert | Wert unter der ersten Zeile → #NV (#N/A) | nicht in der Tabelle → #NV (#N/A) |

[TIP] Mit WAHR liefert eine unsortierte Tabelle falsche Werte, aber keinen Fehler. Bei Text immer FALSCH schreiben. Die Klassenlösung zur Telefonabrechnung ließ das 4. Argument weg und funktionierte nur, weil die Tarifnamen zufällig sortiert sind.

**Example / Übung:** Telefonabrechnung mit genauer Übereinstimmung. Tarif "Flower 7" in C13, Minutenpreis zu anderen Mobilnetzen in Spalte 3, 147 Minuten in B15:
- Deutsch `=SVERWEIS($C$13;$A$5:$H$7;3;FALSCH)*B15`, englisch `=VLOOKUP($C$13,$A$5:$H$7,3,FALSE)*B15`
- Flower 7: 0,06 € · 147 = 8,82 €.

#### WVERWEIS (HLOOKUP): waagrecht

[DEFINITION] Der **WVERWEIS (HLOOKUP)** funktioniert wie der SVERWEIS, aber für eine quer liegende Tabelle. W = waagrecht: Das Suchkriterium steht in der **ersten Zeile**, das Ergebnis in einer Zeile darunter.

- **Deutsch:** `WVERWEIS(Suchkriterium; Matrix; Zeilenindex; [Bereich_Verweis])`
- **English:** `HLOOKUP(lookup_value, table_array, row_index_num, [range_lookup])`
- **Zeilenindex (row index):** die Ergebniszeile, gezählt ab 1 innerhalb der Matrix.

**Example / Übung:** Liftgebühr, Tabelle I11:L12: ab Stock 1 → 15 €, 3 → 25 €, 5 → 35 €, 7 → 55 €.
- Deutsch `=WVERWEIS(C4;$I$11:$L$12;2;WAHR)`, englisch `=HLOOKUP(C4,$I$11:$L$12,2,TRUE)`
- Rieser Martin, Stock 1 → 15 €. Gesamt `=D4+E4` = 78 € + 15 € = 93 €.

[DIAGRAM SUGGESTION: Screenshot von Blatt S_W_VERWEIS, E4 markiert mit der WVERWEIS-Formel, Tabelle I11:L12 gelb; Pfeil entlang der ersten Zeile zu Stock 1, dann nach unten zu 15 €.]

#### XVERWEIS (XLOOKUP): der "Joker"

[DEFINITION] Der **XVERWEIS (XLOOKUP)** bekommt Suchspalte und Ergebnisspalte getrennt. Darum muss das Suchkriterium NICHT in der ersten Spalte stehen, und das Ergebnis darf links davon liegen. Standard ist die genaue Übereinstimmung.

- **Deutsch:** `XVERWEIS(Suchkriterium; Suchmatrix; Rückgabematrix; [wenn_nicht_gefunden]; ...)`
- **English:** `XLOOKUP(lookup_value, lookup_array, return_array, [if_not_found], ...)`
- **wenn_nicht_gefunden (if not found):** eigener Text statt #NV. Gibt es in Microsoft 365 und Excel 2021.

**Example / Übung:** Blatt XVERWEIS: Spalte A = Art.-Nr. (4711 bis 4716), B = Artikelname, C = Preis. Gesucht ist die Nummer, die LINKS vom Namen steht.
- Deutsch `=XVERWEIS(E4;B4:B9;A4:A9;"nicht gefunden")`, englisch `=XLOOKUP(E4,B4:B9,A4:A9,"nicht gefunden")`
- "Zweigelt" → 4714. "Rotwein" → "nicht gefunden".

[DIAGRAM SUGGESTION: Screenshot von Blatt XVERWEIS, F4 markiert mit der XVERWEIS-Formel; Pfeil von "Zweigelt" in Spalte B nach links zu 4714 in Spalte A; F5 zeigt "nicht gefunden".]

[TIP] Tabelle läuft nach unten, Suchwert in der ersten Spalte → SVERWEIS. Tabelle liegt quer → WVERWEIS. Suchwert nicht in der ersten Spalte → XVERWEIS. Die Tabelle vor dem Kopieren immer mit Dollarzeichen fixieren.

**Example / Übung:** Zusatzübung. Eine Wohnung hat 25 m². Was zeigt der SVERWEIS oben? Lösung: kein Wert ≤ 25 → #NV (#N/A).

### 4. Bezüge und Autoausfüllen (cell references and AutoFill)

#### Relativer Bezug (relative reference)

[DEFINITION] Ein **relativer Bezug (relative reference)** wie `B5` wandert beim Kopieren mit. `=B5+C5` in D5 wird in D6 zu `=B6+C6`. Das ist der Normalfall.

#### Absoluter Bezug (absolute reference)

[DEFINITION] Ein **absoluter Bezug (absolute reference)**, auch fixer Bezug, wie `$B$2` ändert sich beim Kopieren nie. Das Dollarzeichen vor dem Buchstaben fixiert die Spalte, vor der Zahl die Zeile.

**Example / Übung:** Blatt Bezuege. B2 = MwSt-Satz 20 %. C5 `=B5*$B$2`, D5 `=B5+C5` (in beiden Sprachen gleich). Nach unten kopiert wird C6 zu `=B6*$B$2`.
- H2Ö 1 l Wasser 0,89 € → MwSt 0,18 €, brutto 1,07 €. Zweigelt 8,50 € → 1,70 €, 10,20 €.

[TIP] Häufigster SA-Fehler: keine Dollarzeichen vor dem Kopieren. `=B5*B2` wird in C6 zu `=B6*B3`. B3 ist leer → MwSt 0 €. Frag dich: Welche Zelle muss fix bleiben?

#### Gemischter Bezug (mixed reference)

[DEFINITION] Ein **gemischter Bezug (mixed reference)** fixiert nur einen Teil: `$F5` fixiert Spalte F, `G$4` fixiert Zeile 4. Du brauchst ihn für Tabellen, die in zwei Richtungen rechnen.

**Example / Übung:** Rabatttabelle (Blatt Bezuege): Preise F5:F8 (10, 20, 50, 100 €), Rabatte G4:I4 (5 %, 10 %, 15 %).
- G5: `=$F5*(1-G$4)`. Nach rechts bis I5 kopieren, dann nach unten bis Zeile 8.
- 10 € → 9,50 / 9,00 / 8,50 €. 100 € → 95 / 90 / 85 €.

[DIAGRAM SUGGESTION: Screenshot von Blatt Bezuege mit Formeln › Formeln anzeigen (Formulas › Show Formulas): Spalte C zeigt =B5*$B$2, =B6*$B$2 ...; zweiter Screenshot mit I8 markiert, Formel =$F8*(1-I$4).]

#### F4-Taste (the F4 key)

[DEFINITION] In einen Bezug klicken und **F4 (F4 key)** drücken schaltet weiter: `A1` → `$A$1` → `A$1` → `$A1` → `A1`. Auf vielen Laptops Fn + F4.

#### Autoausfüllen (AutoFill)

[DEFINITION] **Autoausfüllen (AutoFill)** kopiert eine Zelle oder setzt eine Reihe fort, wenn du am **Ausfüllkästchen (fill handle)** ziehst. Das ist das kleine Quadrat rechts unten an der Zelle. Der Zeiger wird zum dünnen schwarzen Kreuz.

- Formeln: Relative Bezüge wandern mit, absolute bleiben.
- Reihen: Woche 1 → Woche 2, Jänner → Februar, ein Datum Tag für Tag.
- Zwei Zellen 5 und 10 markiert → 15, 20 ... Eine einzelne Zahl wird nur kopiert.
- Doppelklick auf das Ausfüllkästchen füllt bis zum Ende der Nachbarspalte.

**Example / Übung:** Blatt Autoausfuellen: A4 "Woche 1", B4:B5 = 5 und 10, C4:C5 = 04.01.2027 und 11.01.2027. Markieren und bis Zeile 15 ziehen.
- Ergebnis: Woche 1 bis Woche 12, 5 bis 60, Montage bis 22.03.2027.

[DIAGRAM SUGGESTION: Screenshot beim Ziehen des Ausfüllkästchens von A4 nach unten (Hinweis "Woche 12"), dann die fertigen Spalten.]

**Example / Übung:** Zusatzübung.
- a) G5 `=$F5*(1-G$4)` wird nach I8 kopiert. Formel und Ergebnis? Lösung: `=$F8*(1-I$4)` = 100 € · 0,85 = 85 €.
- b) Zeile 10 von Blatt Autoausfuellen? Lösung: Woche 7, 35, 15.02.2027.

### 5. Bedingte Formatierung (conditional formatting)

#### Regel mit Zellbezug (rule with a cell reference)

[DEFINITION] Die **bedingte Formatierung (conditional formatting)** formatiert Zellen automatisch, wenn sie eine Regel erfüllen. Eine **Regel mit Zellbezug (rule with a cell reference)** vergleicht mit einer Zelle statt mit einer fixen Zahl. Ändert man diese Zelle, passt sich die Markierung an.

- **Weg:** Start › Bedingte Formatierung › Neue Regel › Formel zur Ermittlung der zu formatierenden Zellen verwenden = Home › Conditional Formatting › New Rule › Use a formula to determine which cells to format.
- Regeln verwalten (Manage Rules) bearbeitet oder löscht Regeln.

**Example / Übung:** Blatt Bedingt, Zielmenge 40.000 in F2.
- Schritt 1: A4:B15 markieren.
- Schritt 2: Regel `=$B4>=$F$2`, rosa Füllung.
- Ergebnis: Juni, Juli, August, September (4 Monate).
- `$F$2`: Jede Zeile nimmt dasselbe Ziel. `$B4`: Die Spalte ist fix, also prüft auch Spalte A die Spalte B. Die Zeile bleibt relativ, also prüft jede Zeile ihren eigenen Wert.

[TIP] "Die Markierung soll sich bei Änderung von F2 anpassen" heißt: Die Regel muss `$F$2` verwenden, nicht die Zahl 40000.

#### Datenbalken (data bars)

[DEFINITION] **Datenbalken (data bars)** zeichnen einen Balken in jede Zelle. Längerer Balken = größerer Wert. Weg: Start › Bedingte Formatierung › Datenbalken = Home › Conditional Formatting › Data Bars. Auf Blatt Bedingt (Spalte C) hat Juli (104.000) den längsten Balken.

#### Farbskalen (colour scales)

[DEFINITION] **Farbskalen (colour scales)** färben Zellen in einem Farbverlauf. Rot-Gelb-Grün: kleinster Wert rot, Mitte gelb, größter grün. Weg: Start › Bedingte Formatierung › Farbskalen = Home › Conditional Formatting › Color Scales.

**Example / Übung:** Blatt Farbskala, Umsatz von 4 Filialen je Quartal (B4:E7, in T€). Enns Q1 (15) ist rot, Linz Q3 (78) ist grün.

[DIAGRAM SUGGESTION: Screenshot von Blatt Bedingt (rosa Zeilen, Datenbalken in Spalte C), vom Regel-Manager mit =$B4>=$F$2 und von Blatt Farbskala mit der Farbskala.]

**Example / Übung:** Zusatzübung. F2 wird auf 35.000 geändert. Wie viele Monate sind rosa? Lösung: 6 (Mai und Oktober kommen dazu).

### 6. Datenüberprüfung (data validation)

#### Zulässigkeit von Eingaben (allowed entries)

[DEFINITION] Die **Datenüberprüfung (data validation)** legt fest, welche Eingaben eine Zelle annimmt. Weg: Daten › Datenüberprüfung = Data › Data Validation. Registerkarten: Einstellungen (Settings), Eingabemeldung (Input Message), Fehlermeldung (Error Alert).

- **Zulassen (Allow):** Ganze Zahl (Whole number), Dezimal (Decimal), Liste (List), Datum (Date), Textlänge (Text length), Benutzerdefiniert (Custom).

**Example / Übung:** Blatt Daten, C4:C8: Zulassen Ganze Zahl, zwischen 1 und 500. Erlaubt: 120, 500. Abgelehnt: 0, 900, 12,5.

#### Dropdownliste (drop-down list)

[DEFINITION] Eine **Dropdownliste (drop-down list)** bietet feste Einträge zur Auswahl. Zulassen: Liste (List), Quelle (Source): `Stammkunde;Neukunde` im deutschen Excel, `Stammkunde,Neukunde` im englischen, oder ein Zellbereich.

**Example / Übung:** Blatt Daten, B4:B8 → Liste mit Quelle Stammkunde, Neukunde, Haken bei "Zellendropdown" (In-cell dropdown). Neben der Zelle erscheint ein Pfeil.

[DIAGRAM SUGGESTION: Dialog Datenüberprüfung mit Zulassen = Liste und Quelle = Stammkunde,Neukunde; die geöffnete Dropdownliste auf Blatt Daten.]

#### Eingabemeldung und Fehlermeldung (input message and error alert)

[DEFINITION] Eine **Eingabemeldung (input message)** erscheint, sobald die Zelle markiert ist. Eine **Fehlermeldung (error alert)** erscheint nach einer falschen Eingabe.

| Typ (Style) | Nach einer falschen Eingabe |
| :--- | :--- |
| Stopp (Stop) | Eingabe blockiert: Wiederholen oder Abbrechen |
| Warnung (Warning) | "Fortfahren?": Ja behält den falschen Wert |
| Information | OK behält den falschen Wert |

**Example / Übung:** B4:B8 Eingabemeldung mit Titel "Kundenart", Text "Bitte aus der Liste wählen." C4:C8 Fehlermeldung Stopp, Titel "Ungültige Menge", Text "Bitte eine ganze Zahl von 1 bis 500 eingeben." Eingabe 900 → blockiert.

[DIAGRAM SUGGESTION: Screenshot der Stopp-Meldung "Ungültige Menge", nachdem 900 in C6 getippt wurde.]

[TIP] Nur Stopp blockiert wirklich. Bei Warnung oder Information kann der falsche Wert bleiben. Den ganzen Bereich markieren, bevor du den Dialog öffnest.

**Example / Übung:** Zusatzübung.
- a) Nur Noten 1 bis 5? Lösung: Ganze Zahl, zwischen, Minimum 1, Maximum 5.
- b) "Stammkundin" in die Listenzelle getippt (Typ Stopp)? Lösung: blockiert, das Wort steht nicht in der Liste.

### 7. Schutz: Blattschutz, Arbeitsmappenschutz, Dateischutz (protection)

#### Blattschutz (Protect Sheet)

[DEFINITION] Der **Blattschutz (Blatt schützen / Protect Sheet)** verhindert Änderungen an gesperrten Zellen. Weg: Überprüfen › Blatt schützen = Review › Protect Sheet. Alle Zellen sind standardmäßig gesperrt, die Sperre wirkt aber erst, wenn das Blatt geschützt ist.

- Eingabezellen zuerst entsperren: Zellen formatieren › Schutz › Haken bei Gesperrt entfernen = Format Cells › Protection › Locked (Strg/Ctrl + 1).
- Aufheben: Überprüfen › Blattschutz aufheben = Review › Unprotect Sheet.

**Example / Übung:** Blatt Schutz: B3 = 100 (Eingabe, entsperrt), B4 `=B3*1,2` (englisch `=B3*1.2`, gesperrt) = 120.
- B3 entsperren, dann Blatt schützen. B3 → 250, B4 zeigt 300. Eine Eingabe in B4 wird verweigert.

[TIP] Reihenfolge: 1. Eingabezellen entsperren, 2. Blatt schützen. Entsperren ohne Blattschutz schützt gar nichts.

#### Arbeitsmappenschutz (Protect Workbook structure)

[DEFINITION] Der **Arbeitsmappenschutz (Arbeitsmappe schützen / Protect Workbook structure)** verhindert, dass Blätter eingefügt, gelöscht, umbenannt, verschoben oder ausgeblendet werden. Die Zellinhalte bleiben änderbar. Weg: Überprüfen › Arbeitsmappe schützen = Review › Protect Workbook.

#### Dateischutz (file protection)

[DEFINITION] Der **Dateischutz (file protection)** legt ein Kennwort auf die ganze Datei.

- **Mit Kennwort verschlüsseln (Encrypt with Password):** Datei › Informationen › Arbeitsmappe schützen = File › Info › Protect Workbook. Ohne Kennwort öffnet niemand die Datei.
- **Allgemeine Optionen (General Options):** Speichern unter › Tools › Allgemeine Optionen = File › Save As › Tools › General Options. Kennwort zum Öffnen (password to open) oder Kennwort zum Ändern (password to modify). Ohne das zweite öffnet sich die Datei schreibgeschützt.

[INFO] Ein vergessenes Kennwort lässt sich nicht wiederherstellen.

[DIAGRAM SUGGESTION: Screenshots: Dialog Blatt schützen, Dialog Struktur und Fenster schützen, Menü Datei › Informationen › Arbeitsmappe schützen.]

**Example / Übung:** Zusatzübung. Welcher Schutz?
- a) Formeln dürfen nicht überschrieben werden → Blattschutz (Eingabezellen entsperrt).
- b) Blätter dürfen nicht gelöscht oder umbenannt werden → Arbeitsmappenschutz.
- c) Fremde dürfen die Datei nicht öffnen → Dateischutz, Kennwort zum Öffnen.
