**Navigation:**
- ← Previous: Open file `04_Cell_References_and_AutoFill.md`
- → Next: Continue to file `06_Data_Validation.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 05 Conditional Formatting
# 05 Bedingte Formatierung

## 📑 Contents / Inhalt

- [💡 Rule with a cell reference / Regel mit Zellbezug](#-rule-with-a-cell-reference--regel-mit-zellbezug)
- [💡 Data bars / Datenbalken](#-data-bars--datenbalken)
- [💡 Colour scales / Farbskalen](#-colour-scales--farbskalen)
- [📝 Exercises / Übungen](#-exercises--übungen)
- [✅ Self-check / Selbstcheck](#-self-check--selbstcheck)

## 🎯 Goals / Lernziele

- 🇬🇧 You highlight cells with a formula rule that points to a fixed cell. You add data bars and colour scales.
- 🇩🇪 Du markierst Zellen mit einer Formelregel, die auf eine fixe Zelle zeigt. Du setzt Datenbalken und Farbskalen ein.

---

## 💡 Rule with a cell reference / Regel mit Zellbezug

### 🇬🇧 English

> **DEFINITION:** **Conditional formatting (bedingte Formatierung)** formats cells automatically when they meet a rule. A **rule with a cell reference (Regel mit Zellbezug)** compares with a cell instead of a fixed number, so changing that cell updates the highlighting.

- **Path:** Home › Conditional Formatting › New Rule › Use a formula to determine which cells to format = Start › Bedingte Formatierung › Neue Regel › Formel zur Ermittlung der zu formatierenden Zellen verwenden.
- Manage Rules (Regeln verwalten) edits or deletes rules.

**Example (Übung):** Sheet Bedingt, Zielmenge 40,000 in F2.
- Step 1: Select A4:B15.
- Step 2: Rule `=$B4>=$F$2`, pink fill.
- Result: Juni, Juli, August, September (4 months).
- `$F$2`: every row uses the same target. `$B4`: the column is fixed, so column A also checks B. The row stays relative, so each row checks its own value.

⚡ **EXAM TIP:** "Die Markierung soll sich bei Änderung von F2 anpassen" means the rule must use `$F$2`, not the number 40000.

### 🇩🇪 Deutsch

> **DEFINITION:** Die **bedingte Formatierung (conditional formatting)** formatiert Zellen automatisch, wenn sie eine Regel erfüllen. Eine **Regel mit Zellbezug (rule with a cell reference)** vergleicht mit einer Zelle statt mit einer fixen Zahl. Ändert man diese Zelle, passt sich die Markierung an.

- **Weg:** Start › Bedingte Formatierung › Neue Regel › Formel zur Ermittlung der zu formatierenden Zellen verwenden = Home › Conditional Formatting › New Rule › Use a formula to determine which cells to format.
- Regeln verwalten (Manage Rules) bearbeitet oder löscht Regeln.

**Übung (Example):** Blatt Bedingt, Zielmenge 40.000 in F2.
- Schritt 1: A4:B15 markieren.
- Schritt 2: Regel `=$B4>=$F$2`, rosa Füllung.
- Ergebnis: Juni, Juli, August, September (4 Monate).
- `$F$2`: Jede Zeile nimmt dasselbe Ziel. `$B4`: Die Spalte ist fix, also prüft auch Spalte A die Spalte B. Die Zeile bleibt relativ, also prüft jede Zeile ihren eigenen Wert.

⚡ **EXAM TIP:** "Die Markierung soll sich bei Änderung von F2 anpassen" heißt: Die Regel muss `$F$2` verwenden, nicht die Zahl 40000.

---

## 💡 Data bars / Datenbalken

### 🇬🇧 English

> **DEFINITION:** **Data bars (Datenbalken)** draw a bar in each cell. Longer bar = larger value. Path: Home › Conditional Formatting › Data Bars = Start › Bedingte Formatierung › Datenbalken. On sheet Bedingt (column C) Juli (104,000) has the longest bar.

### 🇩🇪 Deutsch

> **DEFINITION:** **Datenbalken (data bars)** zeichnen einen Balken in jede Zelle. Längerer Balken = größerer Wert. Weg: Start › Bedingte Formatierung › Datenbalken = Home › Conditional Formatting › Data Bars. Auf Blatt Bedingt (Spalte C) hat Juli (104.000) den längsten Balken.

---

## 💡 Colour scales / Farbskalen

### 🇬🇧 English

> **DEFINITION:** **Colour scales (Farbskalen)** colour cells along a colour gradient. Red-Yellow-Green: smallest value red, middle yellow, largest green. Path: Home › Conditional Formatting › Color Scales = Start › Bedingte Formatierung › Farbskalen.

**Example (Übung):** Sheet Farbskala, sales of 4 branches per quarter (B4:E7, in T€). Enns Q1 (15) is red, Linz Q3 (78) is green.

📊 Which format sits on which sheet:

| Sheet | Format | What you see |
| :--- | :--- | :--- |
| Bedingt | rule `=$B4>=$F$2` (checked in Manage Rules) | pink rows |
| Bedingt, column C | data bars | longest bar: Juli |
| Farbskala | colour scale Red-Yellow-Green | Enns Q1 (15) red, Linz Q3 (78) green |

### 🇩🇪 Deutsch

> **DEFINITION:** **Farbskalen (colour scales)** färben Zellen in einem Farbverlauf. Rot-Gelb-Grün: kleinster Wert rot, Mitte gelb, größter grün. Weg: Start › Bedingte Formatierung › Farbskalen = Home › Conditional Formatting › Color Scales.

**Übung (Example):** Blatt Farbskala, Umsatz von 4 Filialen je Quartal (B4:E7, in T€). Enns Q1 (15) ist rot, Linz Q3 (78) ist grün.

📊 Welches Format auf welchem Blatt liegt:

| Blatt | Format | Das siehst du |
| :--- | :--- | :--- |
| Bedingt | Regel `=$B4>=$F$2` (im Regel-Manager) | rosa Zeilen |
| Bedingt, Spalte C | Datenbalken | längster Balken: Juli |
| Farbskala | Farbskala Rot-Gelb-Grün | Enns Q1 (15) rot, Linz Q3 (78) grün |

---

## 📝 Exercises / Übungen

### 🇬🇧 English

**Extra practice (Zusatzübung).** F2 is changed to 35,000. How many months are pink?

**Solution:** 6 (Mai and Oktober join).

### 🇩🇪 Deutsch

**Zusatzübung (Extra practice).** F2 wird auf 35.000 geändert. Wie viele Monate sind rosa?

**Lösung:** 6 (Mai und Oktober kommen dazu).

---

## ✅ Self-check / Selbstcheck

- [ ] 🇬🇧 I know the path Home › Conditional Formatting › New Rule (Start › Bedingte Formatierung › Neue Regel).
- [ ] 🇬🇧 I use `$F$2` instead of a fixed number so the highlighting follows the cell.
- [ ] 🇬🇧 I know why `$B4` fixes the column but not the row.
- [ ] 🇬🇧 I can tell data bars (longer bar = larger value) from colour scales (gradient).
- [ ] 🇩🇪 Ich kenne den Weg Start › Bedingte Formatierung › Neue Regel (Home › Conditional Formatting › New Rule).
- [ ] 🇩🇪 Ich verwende `$F$2` statt einer fixen Zahl, damit die Markierung der Zelle folgt.
- [ ] 🇩🇪 Ich weiß, warum `$B4` die Spalte fixiert, aber nicht die Zeile.
- [ ] 🇩🇪 Ich unterscheide Datenbalken (längerer Balken = größerer Wert) von Farbskalen (Farbverlauf).

---

**Navigation:**
- ← Previous: Open file `04_Cell_References_and_AutoFill.md`
- → Next: Continue to file `06_Data_Validation.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
