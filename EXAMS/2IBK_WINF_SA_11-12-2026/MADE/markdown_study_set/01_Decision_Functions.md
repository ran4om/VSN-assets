**Navigation:**
- ← Previous: Open file `00_MASTER_Study_Guide.md`
- → Next: Continue to file `02_Nested_IF.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 01 Decision Functions: IF, IFS, IF-AND, IF-OR
# 01 Entscheidungsfunktionen: WENN, WENNS, WENN-UND, WENN-ODER

## 📑 Contents / Inhalt

- [💡 Excel languages / Excel-Sprachen](#-excel-languages--excel-sprachen)
- [💡 Structure of the IF function / Aufbau der WENN-Funktion](#-structure-of-the-if-function--aufbau-der-wenn-funktion)
- [💡 IFS / WENNS](#-ifs--wenns)
- [💡 IF with AND / WENN mit UND](#-if-with-and--wenn-mit-und)
- [💡 IF with OR / WENN mit ODER](#-if-with-or--wenn-mit-oder)
- [📝 Exercises / Übungen](#-exercises--übungen)
- [✅ Self-check / Selbstcheck](#-self-check--selbstcheck)

## 🎯 Goals / Lernziele

- 🇬🇧 You write IF, IFS, IF-AND and IF-OR formulas in English and German Excel. You know when AND restricts and when OR extends.
- 🇩🇪 Du schreibst WENN-, WENNS-, WENN-UND- und WENN-ODER-Formeln in englischem und deutschem Excel. Du weißt, wann UND einschränkt und wann ODER erweitert.

---

## 💡 Excel languages / Excel-Sprachen

### 🇬🇧 English

> **INFO:** School uses German Excel, the screenshots show English Excel, so every term appears as **English (Deutsch)**. German Excel separates arguments with a semicolon (;) and writes decimals with a comma (1,2). English Excel uses a comma (,) and a decimal point (1.2).

### 🇩🇪 Deutsch

> **INFO:** In der Schule arbeitest du mit deutschem Excel, die Screenshots zeigen englisches Excel. Darum steht jeder Begriff als **English (Deutsch)** da. Deutsches Excel trennt Argumente mit Strichpunkt (;) und schreibt Dezimalzahlen mit Komma (1,2). Englisches Excel verwendet Komma (,) und Dezimalpunkt (1.2).

---

## 💡 Structure of the IF function / Aufbau der WENN-Funktion

### 🇬🇧 English

> **DEFINITION:** The **IF function (WENN-Funktion)** checks a condition. If it is TRUE (WAHR), Excel shows the first result. If it is FALSE (FALSCH), Excel shows the second result.

- **English:** `IF(logical_test, value_if_true, value_if_false)`
- **Deutsch:** `WENN(Prüfung; Dann_Wert; Sonst_Wert)`
- **Logical test (Prüfung):** a comparison like `B4>35000`. Operators: `=` equal, `<>` not equal, `>` greater, `<` less, `>=` greater or equal, `<=` less or equal.
- Text results go in quotation marks ("Ja"). Numbers and cell references do not.

📊 The three parts in the example below:

| Part | English | Deutsch | In the example |
| :--- | :--- | :--- | :--- |
| 1 | logical test | Prüfung | `B4>35000` |
| 2 | value if true | Dann_Wert | `"Ja"` |
| 3 | value if false | Sonst_Wert | `"kein Rabatt"` |

**Example (Übung):** Weinversand (sheet WENN). Discount (Rabatt) if the monthly order (Bestellmenge, column B) is above 35,000 bottles.
- Step 1: In C4 type English `=IF(B4>35000,"Ja","kein Rabatt")`, German `=WENN(B4>35000;"Ja";"kein Rabatt")`.
- Step 2: Copy down to C15 with the fill handle (Ausfüllkästchen).
- Result: Mai (38,600) to Oktober (37,300) get "Ja". The other 6 months get "kein Rabatt".

```
English: =IF(B4>35000,"Ja","kein Rabatt")
Deutsch: =WENN(B4>35000;"Ja";"kein Rabatt")
```

⚡ **EXAM TIP:** Typical traps: text without quotation marks gives #NAME?; a thousands separator inside a number (write 35000, never 35.000); `>` where the task says "ab / mindestens" (`>=`). "über / mehr als" means `>`, so exactly 35,000 gives "kein Rabatt".

### 🇩🇪 Deutsch

> **DEFINITION:** Die **WENN-Funktion (IF)** prüft eine Bedingung. Ist sie WAHR (TRUE), zeigt Excel das erste Ergebnis. Ist sie FALSCH (FALSE), zeigt Excel das zweite.

- **Deutsch:** `WENN(Prüfung; Dann_Wert; Sonst_Wert)`
- **English:** `IF(logical_test, value_if_true, value_if_false)`
- **Prüfung (logical test):** ein Vergleich wie `B4>35000`. Operatoren: `=` gleich, `<>` ungleich, `>` größer, `<` kleiner, `>=` größer oder gleich, `<=` kleiner oder gleich.
- Text steht unter Anführungszeichen ("Ja"). Zahlen und Zellbezüge nicht.

📊 Die drei Teile im Beispiel:

| Teil | Deutsch | English | Im Beispiel |
| :--- | :--- | :--- | :--- |
| 1 | Prüfung | logical test | `B4>35000` |
| 2 | Dann_Wert | value if true | `"Ja"` |
| 3 | Sonst_Wert | value if false | `"kein Rabatt"` |

**Übung (Example):** Weinversand (Blatt WENN). Rabatt, wenn die Monatsbestellung (Bestellmenge, Spalte B) über 35.000 Flaschen liegt.
- Schritt 1: In C4 eingeben, deutsch `=WENN(B4>35000;"Ja";"kein Rabatt")`, englisch `=IF(B4>35000,"Ja","kein Rabatt")`.
- Schritt 2: Mit dem Ausfüllkästchen (fill handle) bis C15 kopieren.
- Ergebnis: Mai (38.600) bis Oktober (37.300) bekommen "Ja". Die anderen 6 Monate bekommen "kein Rabatt".

⚡ **EXAM TIP:** Typische Fallen: Text ohne Anführungszeichen ergibt #NAME?; Tausenderpunkt in der Zahl (schreib 35000, nie 35.000); `>` statt `>=`, wenn die Angabe "ab / mindestens" sagt. "über / mehr als" heißt `>`, also ergibt genau 35.000 "kein Rabatt".

---

## 💡 IFS / WENNS

### 🇬🇧 English

> **DEFINITION:** **IFS (WENNS)** checks several conditions in order and returns the value of the first TRUE one. It replaces a nested IF with a flat list of test/value pairs.

- **English:** `IFS(logical_test1, value_if_true1, logical_test2, value_if_true2, ...)`
- **Deutsch:** `WENNS(Prüfung1; Wert1; Prüfung2; Wert2; ...)`

> **INFO:** IFS has no "else" part. If no test is TRUE, the result is #N/A (#NV). So the last test must catch the rest, for example TRUE (WAHR). IFS exists from Excel 2019.

### 🇩🇪 Deutsch

> **DEFINITION:** **WENNS (IFS)** prüft mehrere Bedingungen der Reihe nach und liefert den Wert der ersten WAHREN. Sie ersetzt eine verschachtelte WENN durch eine flache Liste aus Paaren (Prüfung, Wert).

- **Deutsch:** `WENNS(Prüfung1; Wert1; Prüfung2; Wert2; ...)`
- **English:** `IFS(logical_test1, value_if_true1, logical_test2, value_if_true2, ...)`

> **INFO:** WENNS hat keinen Sonst-Teil. Ist keine Prüfung WAHR, erscheint #NV (#N/A). Die letzte Prüfung muss also den Rest abdecken, zum Beispiel WAHR (TRUE). WENNS gibt es ab Excel 2019.

---

## 💡 IF with AND / WENN mit UND

### 🇬🇧 English

> **DEFINITION:** **AND (UND)** returns TRUE only if **all** conditions are TRUE. Inside IF it is **restrictive (einschränkend)**: every extra condition makes "Ja" harder, so there are fewer hits.

- **English:** `IF(AND(test1, test2), value_if_true, value_if_false)`
- **Deutsch:** `WENN(UND(Prüfung1; Prüfung2); Dann_Wert; Sonst_Wert)`

**Example (Übung):** Gratislieferung (sheet UND_ODER): at least 40,000 bottles **and** Stammkunde.
- English `=IF(AND(C4>=40000,B4="Stammkunde"),"Ja","Nein")`
- German `=WENN(UND(C4>=40000;B4="Stammkunde");"Ja";"Nein")`

### 🇩🇪 Deutsch

> **DEFINITION:** **UND (AND)** liefert nur WAHR, wenn **alle** Bedingungen WAHR sind. In der WENN ist sie **einschränkend (restrictive)**: Jede weitere Bedingung macht ein "Ja" schwerer, es gibt weniger Treffer.

- **Deutsch:** `WENN(UND(Prüfung1; Prüfung2); Dann_Wert; Sonst_Wert)`
- **English:** `IF(AND(test1, test2), value_if_true, value_if_false)`

**Übung (Example):** Gratislieferung (Blatt UND_ODER): mindestens 40.000 Flaschen **und** Stammkunde.
- Deutsch `=WENN(UND(C4>=40000;B4="Stammkunde");"Ja";"Nein")`
- Englisch `=IF(AND(C4>=40000,B4="Stammkunde"),"Ja","Nein")`

---

## 💡 IF with OR / WENN mit ODER

### 🇬🇧 English

> **DEFINITION:** **OR (ODER)** returns TRUE if **at least one** condition is TRUE. Inside IF it is **extended (erweitert)**: one condition is enough, so there are more hits.

- **English:** `IF(OR(test1, test2), value_if_true, value_if_false)`
- **Deutsch:** `WENN(ODER(Prüfung1; Prüfung2); Dann_Wert; Sonst_Wert)`

**Example (Übung):** Treuebonus (sheet UND_ODER): at least 40,000 bottles **or** Stammkunde.
- English `=IF(OR(C4>=40000,B4="Stammkunde"),"Ja","Nein")`
- German `=WENN(ODER(C4>=40000;B4="Stammkunde");"Ja";"Nein")`

📊 Result table:

| Kunde | Kundenart | Menge | AND: Gratislieferung | OR: Treuebonus |
| :--- | :--- | ---: | :--- | :--- |
| Hofer KG | Stammkunde | 52,000 | Ja | Ja |
| Gasthof Rieser | Neukunde | 61,000 | Nein | Ja |
| Pichler & Söhne | Stammkunde | 18,500 | Nein | Ja |
| Café Zeiler | Neukunde | 9,800 | Nein | Nein |
| Weinbar Staindl | Stammkunde | 44,000 | Ja | Ja |
| Hotel Schober | Neukunde | 40,000 | Nein | Ja |

AND gives 2 × "Ja", OR gives 5 × "Ja". Only Café Zeiler fails both conditions.

📊 What to see on the sheet UND_ODER:

| Cell | Formula | Result | Effect |
| :--- | :--- | :--- | :--- |
| D4 | AND formula | 2 green "Ja" | AND = einschränkend (restrictive) |
| E4 | OR formula | 5 green "Ja" | OR = erweitert (extended) |

⚡ **EXAM TIP:** AND and OR always sit inside the test of IF: `IF(AND(...),...)`, never `AND(IF(...))`. Close the AND bracket before "Ja".

### 🇩🇪 Deutsch

> **DEFINITION:** **ODER (OR)** liefert WAHR, wenn **mindestens eine** Bedingung WAHR ist. In der WENN ist sie **erweitert (extended)**: Eine Bedingung reicht, es gibt mehr Treffer.

- **Deutsch:** `WENN(ODER(Prüfung1; Prüfung2); Dann_Wert; Sonst_Wert)`
- **English:** `IF(OR(test1, test2), value_if_true, value_if_false)`

**Übung (Example):** Treuebonus (Blatt UND_ODER): mindestens 40.000 Flaschen **oder** Stammkunde.
- Deutsch `=WENN(ODER(C4>=40000;B4="Stammkunde");"Ja";"Nein")`
- Englisch `=IF(OR(C4>=40000,B4="Stammkunde"),"Ja","Nein")`

📊 Ergebnistabelle:

| Kunde | Kundenart | Menge | UND: Gratislieferung | ODER: Treuebonus |
| :--- | :--- | ---: | :--- | :--- |
| Hofer KG | Stammkunde | 52.000 | Ja | Ja |
| Gasthof Rieser | Neukunde | 61.000 | Nein | Ja |
| Pichler & Söhne | Stammkunde | 18.500 | Nein | Ja |
| Café Zeiler | Neukunde | 9.800 | Nein | Nein |
| Weinbar Staindl | Stammkunde | 44.000 | Ja | Ja |
| Hotel Schober | Neukunde | 40.000 | Nein | Ja |

UND ergibt 2 × "Ja", ODER ergibt 5 × "Ja". Nur Café Zeiler erfüllt keine der beiden Bedingungen.

📊 Das siehst du auf Blatt UND_ODER:

| Zelle | Formel | Ergebnis | Wirkung |
| :--- | :--- | :--- | :--- |
| D4 | UND-Formel | 2 grüne "Ja" | UND = einschränkend |
| E4 | ODER-Formel | 5 grüne "Ja" | ODER = erweitert |

⚡ **EXAM TIP:** UND und ODER stehen immer in der Prüfung der WENN: `WENN(UND(...);...)`, nie `UND(WENN(...))`. Die UND-Klammer vor "Ja" schließen.

---

## 📝 Exercises / Übungen

### 🇬🇧 English

**Extra practice (Zusatzübung).** Hotel Schober is a Neukunde with exactly 40,000 bottles. Why Treuebonus "Ja" but Gratislieferung "Nein"?

**Solution:**
- 40,000 >= 40,000 is TRUE. OR needs one TRUE → "Ja".
- AND also needs Stammkunde, which is FALSE → "Nein".

### 🇩🇪 Deutsch

**Zusatzübung (Extra practice).** Hotel Schober ist Neukunde mit genau 40.000 Flaschen. Warum Treuebonus "Ja", aber Gratislieferung "Nein"?

**Lösung:**
- 40.000 >= 40.000 ist WAHR. ODER braucht ein WAHR → "Ja".
- UND braucht auch Stammkunde, das ist FALSCH → "Nein".

---

## ✅ Self-check / Selbstcheck

- [ ] 🇬🇧 I can write IF in English `IF(a, b, c)` and German `WENN(a; b; c)`.
- [ ] 🇬🇧 I put text in quotation marks and write 35000 without a thousands separator.
- [ ] 🇬🇧 I know "ab / mindestens" means `>=` and "über / mehr als" means `>`.
- [ ] 🇬🇧 I know IFS has no else part and returns #N/A (#NV) if no test is TRUE.
- [ ] 🇬🇧 I know AND is restrictive and OR is extended, and both sit inside the IF test.
- [ ] 🇩🇪 Ich kann die WENN deutsch `WENN(a; b; c)` und englisch `IF(a, b, c)` schreiben.
- [ ] 🇩🇪 Ich setze Text unter Anführungszeichen und schreibe 35000 ohne Tausenderpunkt.
- [ ] 🇩🇪 Ich weiß: "ab / mindestens" heißt `>=`, "über / mehr als" heißt `>`.
- [ ] 🇩🇪 Ich weiß: WENNS hat keinen Sonst-Teil und liefert #NV (#N/A), wenn keine Prüfung WAHR ist.
- [ ] 🇩🇪 Ich weiß: UND ist einschränkend, ODER ist erweitert, beide stehen in der WENN-Prüfung.

---

**Navigation:**
- ← Previous: Open file `00_MASTER_Study_Guide.md`
- → Next: Continue to file `02_Nested_IF.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
