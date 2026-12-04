**Navigation:**
- ← Previous: Open file `01_Decision_Functions.md`
- → Next: Continue to file `03_Lookup_Functions.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 02 Nested IF Function
# 02 Verschachtelte WENN-Funktion

## 📑 Contents / Inhalt

- [💡 How nesting works / Aufbau der Verschachtelung](#-how-nesting-works--aufbau-der-verschachtelung)
- [💡 Order of the checks / Reihenfolge der Prüfungen](#-order-of-the-checks--reihenfolge-der-prüfungen)
- [💡 Nested IF or IFS? / Verschachtelte WENN oder WENNS?](#-nested-if-or-ifs--verschachtelte-wenn-oder-wenns)
- [📝 Exercises / Übungen](#-exercises--übungen)
- [✅ Self-check / Selbstcheck](#-self-check--selbstcheck)

## 🎯 Goals / Lernziele

- 🇬🇧 You build a nested IF with the right order of checks, the right number of brackets and fixed table cells.
- 🇩🇪 Du baust eine verschachtelte WENN mit der richtigen Reihenfolge der Prüfungen, der richtigen Anzahl an Klammern und fixierten Tabellenzellen.

---

## 💡 How nesting works / Aufbau der Verschachtelung

### 🇬🇧 English

> **DEFINITION:** A **nested IF (verschachtelte WENN-Funktion)** has a second IF in the value-if-false part (Sonst_Wert). n results need n − 1 IFs. Every IF opens a bracket, and all of them close at the end.

- **English:** `=IF(test1, result1, IF(test2, result2, result3))`
- **Deutsch:** `=WENN(Prüfung1; Ergebnis1; WENN(Prüfung2; Ergebnis2; Ergebnis3))`

**Example (Übung):** Filmkategorien (sheet Film). Table G4:H6: Kinderfilm 12, Jugendfilm 18, nicht jugendfrei 18. Rule: up to 12 → Kinderfilm, under 18 → Jugendfilm, from 18 → nicht jugendfrei.
- Step 1: Age at most 12? `B4<=$H$4` → `$G$4`.
- Step 2: Otherwise a second IF: under 18? `B4<$H$5` → `$G$5`.
- Step 3: Otherwise `$G$6`.
- English `=IF(B4<=$H$4,$G$4,IF(B4<$H$5,$G$5,$G$6))`
- German `=WENN(B4<=$H$4;$G$4;WENN(B4<$H$5;$G$5;$G$6))`
- Results: Max Payne 16 → Jugendfilm, Blade Trinity 18 → nicht jugendfrei, Krabat 12 → Kinderfilm, Der Mondbär 0 → Kinderfilm, X-Men 12 → Kinderfilm, Bedtime Stories 0 → Kinderfilm, Gomorrha 16 → Jugendfilm.

📊 Decision tree for sheet Film (C4 holds the nested IF, table G4:H6 is the lookup table):

| Question (Frage) | If yes (Ja) | If no (Nein) |
| :--- | :--- | :--- |
| Alter ≤ 12? | Kinderfilm | go to the next question |
| Alter < 18? | Jugendfilm | nicht jugendfrei |

### 🇩🇪 Deutsch

> **DEFINITION:** Eine **verschachtelte WENN-Funktion (nested IF)** hat eine zweite WENN im Sonst_Wert (value if false). n Ergebnisse brauchen n − 1 WENN. Jede WENN öffnet eine Klammer, alle schließen am Ende.

- **Deutsch:** `=WENN(Prüfung1; Ergebnis1; WENN(Prüfung2; Ergebnis2; Ergebnis3))`
- **English:** `=IF(test1, result1, IF(test2, result2, result3))`

**Übung (Example):** Filmkategorien (Blatt Film). Tabelle G4:H6: Kinderfilm 12, Jugendfilm 18, nicht jugendfrei 18. Regel: bis 12 → Kinderfilm, unter 18 → Jugendfilm, ab 18 → nicht jugendfrei.
- Schritt 1: Alter höchstens 12? `B4<=$H$4` → `$G$4`.
- Schritt 2: Sonst eine zweite WENN: unter 18? `B4<$H$5` → `$G$5`.
- Schritt 3: Sonst `$G$6`.
- Deutsch `=WENN(B4<=$H$4;$G$4;WENN(B4<$H$5;$G$5;$G$6))`
- Englisch `=IF(B4<=$H$4,$G$4,IF(B4<$H$5,$G$5,$G$6))`
- Ergebnisse: Max Payne 16 → Jugendfilm, Blade Trinity 18 → nicht jugendfrei, Krabat 12 → Kinderfilm, Der Mondbär 0 → Kinderfilm, X-Men 12 → Kinderfilm, Bedtime Stories 0 → Kinderfilm, Gomorrha 16 → Jugendfilm.

📊 Entscheidungsbaum für Blatt Film (C4 enthält die verschachtelte WENN, Tabelle G4:H6 ist die Suchtabelle):

| Frage | Wenn ja | Wenn nein |
| :--- | :--- | :--- |
| Alter ≤ 12? | Kinderfilm | weiter zur nächsten Frage |
| Alter < 18? | Jugendfilm | nicht jugendfrei |

---

## 💡 Order of the checks / Reihenfolge der Prüfungen

### 🇬🇧 English

> **DEFINITION:** Excel takes the first TRUE test and stops. So the **order of the checks (Reihenfolge der Prüfungen)** matters: with `<` or `<=` start at the smallest limit, with `>` or `>=` start at the largest limit.

- **Why `B4<=12` comes first:** if Excel checked `B4<18` first, a film with age 0 or 12 would also pass and become "Jugendfilm". It would never reach the Kinderfilm test.

**Example (Übung):** Betriebsabrechnungsbogen (class workbook). Heizkosten ab 30 m² 56 €, ab 55 m² 78 €, ab 75 m² 109 €, ab 95 m² 130 €, ab 125 m² 168 € (B16:C20). It uses `>=`, so it starts with the largest limit.
- English `=IF(C3>=$B$20,$C$20,IF(C3>=$B$19,$C$19,IF(C3>=$B$18,$C$18,IF(C3>=$B$17,$C$17,$C$16))))`
- German `=WENN(C3>=$B$20;$C$20;WENN(C3>=$B$19;$C$19;WENN(C3>=$B$18;$C$18;WENN(C3>=$B$17;$C$17;$C$16))))`
- Rieser Martin, 56 m²: ≥ 125 no, ≥ 95 no, ≥ 75 no, ≥ 55 yes → 78 €. 4 IFs, 4 closing brackets.

⚡ **EXAM TIP:** Before Enter, check: (1) order of the tests, (2) one closing bracket per IF, (3) dollar signs on the table cells so the formula can be copied. If Excel rejects the formula, count the brackets first.

### 🇩🇪 Deutsch

> **DEFINITION:** Excel nimmt die erste WAHRE Prüfung und hört auf. Darum zählt die **Reihenfolge der Prüfungen (order of the checks)**: Bei `<` oder `<=` mit der kleinsten Grenze beginnen, bei `>` oder `>=` mit der größten.

- **Warum `B4<=12` zuerst kommt:** Würde Excel zuerst `B4<18` prüfen, wäre auch ein Film mit Alter 0 oder 12 "unter 18" und damit "Jugendfilm". Die Kinderfilm-Prüfung käme nie dran.

**Übung (Example):** Betriebsabrechnungsbogen (Klassen-Arbeitsmappe). Heizkosten ab 30 m² 56 €, ab 55 m² 78 €, ab 75 m² 109 €, ab 95 m² 130 €, ab 125 m² 168 € (B16:C20). Die Formel verwendet `>=`, also beginnt sie mit der größten Grenze.
- Deutsch `=WENN(C3>=$B$20;$C$20;WENN(C3>=$B$19;$C$19;WENN(C3>=$B$18;$C$18;WENN(C3>=$B$17;$C$17;$C$16))))`
- Englisch `=IF(C3>=$B$20,$C$20,IF(C3>=$B$19,$C$19,IF(C3>=$B$18,$C$18,IF(C3>=$B$17,$C$17,$C$16))))`
- Rieser Martin, 56 m²: ≥ 125 nein, ≥ 95 nein, ≥ 75 nein, ≥ 55 ja → 78 €. 4 WENN, 4 schließende Klammern.

⚡ **EXAM TIP:** Vor dem Enter prüfen: (1) Reihenfolge der Prüfungen, (2) eine schließende Klammer pro WENN, (3) Dollarzeichen bei den Tabellenzellen, damit die Formel kopierbar ist. Lehnt Excel die Formel ab, zuerst die Klammern zählen.

---

## 💡 Nested IF or IFS? / Verschachtelte WENN oder WENNS?

### 🇬🇧 English

> **DEFINITION:** Nested IF and **IFS (WENNS)** give the same results. IFS lists the test/value pairs in one bracket, but the last case needs its own test.

- English `=IFS(B4<=$H$4,$G$4,B4<$H$5,$G$5,B4>=$H$5,$G$6)`
- German `=WENNS(B4<=$H$4;$G$4;B4<$H$5;$G$5;B4>=$H$5;$G$6)`
- If the SA asks for a "verschachtelte WENN-Funktion", write nested IF.

📊 Sheet Film, two columns side by side. Both give the same categories:

| Column | Function | Formula type |
| :--- | :--- | :--- |
| C | nested IF (verschachtelte WENN) | `=IF(B4<=$H$4,$G$4,IF(B4<$H$5,$G$5,$G$6))` |
| D | IFS (WENNS) | `=IFS(B4<=$H$4,$G$4,B4<$H$5,$G$5,B4>=$H$5,$G$6)` |

### 🇩🇪 Deutsch

> **DEFINITION:** Verschachtelte WENN und **WENNS (IFS)** liefern dieselben Ergebnisse. WENNS listet die Paare aus Prüfung und Wert in einer Klammer auf, der letzte Fall braucht aber eine eigene Prüfung.

- Deutsch `=WENNS(B4<=$H$4;$G$4;B4<$H$5;$G$5;B4>=$H$5;$G$6)`
- Englisch `=IFS(B4<=$H$4,$G$4,B4<$H$5,$G$5,B4>=$H$5,$G$6)`
- Verlangt die SA eine "verschachtelte WENN-Funktion", schreib eine verschachtelte WENN.

📊 Blatt Film, zwei Spalten nebeneinander. Beide zeigen dieselben Kategorien:

| Spalte | Funktion | Formel |
| :--- | :--- | :--- |
| C | verschachtelte WENN | `=WENN(B4<=$H$4;$G$4;WENN(B4<$H$5;$G$5;$G$6))` |
| D | WENNS | `=WENNS(B4<=$H$4;$G$4;B4<$H$5;$G$5;B4>=$H$5;$G$6)` |

---

## 📝 Exercises / Übungen

### 🇬🇧 English

**Extra practice (Zusatzübung).** Points in B2: from 90 Sehr gut, from 80 Gut, from 65 Befriedigend, from 50 Genügend, below Nicht genügend. What do 72, 50 and 49 give?

**Solution:**
- "from" means `>=`, so start at 90. 5 results → 4 IFs → 4 closing brackets.
- English `=IF(B2>=90,"Sehr gut",IF(B2>=80,"Gut",IF(B2>=65,"Befriedigend",IF(B2>=50,"Genügend","Nicht genügend"))))`
- German `=WENN(B2>=90;"Sehr gut";WENN(B2>=80;"Gut";WENN(B2>=65;"Befriedigend";WENN(B2>=50;"Genügend";"Nicht genügend"))))`
- Answer: 72 → Befriedigend, 50 → Genügend (50 >= 50 is TRUE), 49 → Nicht genügend.

### 🇩🇪 Deutsch

**Zusatzübung (Extra practice).** Punkte in B2: ab 90 Sehr gut, ab 80 Gut, ab 65 Befriedigend, ab 50 Genügend, darunter Nicht genügend. Was ergeben 72, 50 und 49?

**Lösung:**
- "ab" heißt `>=`, also bei 90 beginnen. 5 Ergebnisse → 4 WENN → 4 schließende Klammern.
- Deutsch `=WENN(B2>=90;"Sehr gut";WENN(B2>=80;"Gut";WENN(B2>=65;"Befriedigend";WENN(B2>=50;"Genügend";"Nicht genügend"))))`
- Englisch `=IF(B2>=90,"Sehr gut",IF(B2>=80,"Gut",IF(B2>=65,"Befriedigend",IF(B2>=50,"Genügend","Nicht genügend"))))`
- Antwort: 72 → Befriedigend, 50 → Genügend (50 >= 50 ist WAHR), 49 → Nicht genügend.

---

## ✅ Self-check / Selbstcheck

- [ ] 🇬🇧 I know n results need n − 1 IFs and n − 1 closing brackets.
- [ ] 🇬🇧 I start at the smallest limit with `<` or `<=` and at the largest with `>` or `>=`.
- [ ] 🇬🇧 I fix the table cells with dollar signs before I copy.
- [ ] 🇬🇧 I write nested IF when the SA asks for it, not IFS.
- [ ] 🇩🇪 Ich weiß: n Ergebnisse brauchen n − 1 WENN und n − 1 schließende Klammern.
- [ ] 🇩🇪 Ich beginne bei `<` oder `<=` mit der kleinsten Grenze und bei `>` oder `>=` mit der größten.
- [ ] 🇩🇪 Ich fixiere die Tabellenzellen mit Dollarzeichen, bevor ich kopiere.
- [ ] 🇩🇪 Ich schreibe eine verschachtelte WENN, wenn die SA sie verlangt, nicht WENNS.

---

**Navigation:**
- ← Previous: Open file `01_Decision_Functions.md`
- → Next: Continue to file `03_Lookup_Functions.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
