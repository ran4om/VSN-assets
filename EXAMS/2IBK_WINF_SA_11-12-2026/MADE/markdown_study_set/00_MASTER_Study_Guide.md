# Wirtschaftsinformatik (WINF): Excel Study Guide
# Wirtschaftsinformatik (WINF): Excel Lernunterlage

**2IBK · WINF (Wirtschaftsinformatik / Business Informatics) · SA (Schularbeit) · 11.12.2026**

*Made by VSN (VBS Student Network). Gemacht vom VSN (VBS Student Network).*

**Topic / Thema:** Excel: Decision functions, lookups, references, conditional formatting, data validation, protection.
Excel: Entscheidungsfunktionen, Verweise, Bezüge, bedingte Formatierung, Datenüberprüfung, Schutz.

---

## 📑 Contents / Inhaltsverzeichnis

| # | File / Datei | Covers / Inhalt |
| :--- | :--- | :--- |
| 1 | `01_Decision_Functions.md` | IF, IFS, IF-AND, IF-OR / WENN, WENNS, WENN-UND, WENN-ODER |
| 2 | `02_Nested_IF.md` | Nested IF, order of the checks, nested IF or IFS / Verschachtelte WENN, Reihenfolge der Prüfungen, WENN oder WENNS |
| 3 | `03_Lookup_Functions.md` | VLOOKUP, HLOOKUP, XLOOKUP, range lookup / SVERWEIS, WVERWEIS, XVERWEIS, Bereich_Verweis |
| 4 | `04_Cell_References_and_AutoFill.md` | Relative, absolute, mixed references, F4, AutoFill / Relative, absolute, gemischte Bezüge, F4, Autoausfüllen |
| 5 | `05_Conditional_Formatting.md` | Rule with cell reference, data bars, colour scales / Regel mit Zellbezug, Datenbalken, Farbskalen |
| 6 | `06_Data_Validation.md` | Allowed entries, drop-down list, input message, error alert / Zulässige Eingaben, Dropdownliste, Eingabe- und Fehlermeldung |
| 7 | `07_Protection.md` | Protect Sheet, Protect Workbook, file protection / Blattschutz, Arbeitsmappenschutz, Dateischutz |

## 🎯 How to use this set / So nutzt du die Unterlage

### 🇬🇧 English

- Read the topics in order. Each file has English first, then German.
- Every Excel term appears as **English (Deutsch)**, for example **VLOOKUP (SVERWEIS)**. School uses German Excel, the screenshots show English Excel.
- Every formula is shown in both notations. English Excel separates arguments with a comma, German Excel with a semicolon.
- Try each worked example in Excel yourself. Then solve the extra practice at the end of each file.
- Tick the self-check list. Do the quiz last.
- Before the SA, read all ⚡ exam tips once more.

### 🇩🇪 Deutsch

- Lies die Themen der Reihe nach. Jede Datei hat zuerst Englisch, dann Deutsch.
- Jeder Excel-Begriff steht als **English (Deutsch)** da, zum Beispiel **SVERWEIS (VLOOKUP)**. In der Schule arbeitest du mit deutschem Excel, die Screenshots zeigen englisches Excel.
- Jede Formel steht in beiden Schreibweisen da. Englisches Excel trennt Argumente mit Komma, deutsches Excel mit Strichpunkt.
- Probiere jedes Beispiel selbst in Excel aus. Löse dann die Zusatzübung am Ende jeder Datei.
- Hake die Selbstcheck-Liste ab. Mach das Quiz zuletzt.
- Lies vor der SA alle ⚡ Prüfungstipps noch einmal.

## 🔣 Emoji legend / Symbole

| Symbol | English | Deutsch |
| :--- | :--- | :--- |
| 📑 | contents | Inhalt |
| 🎯 | goals | Lernziele |
| 💡 | key point (concept section) | Kernpunkt (Konzept) |
| ⚡ | exam tip | Prüfungstipp |
| 📊 | data, table, diagram | Daten, Tabelle, Diagramm |
| 📝 | exercises | Übungen |
| ✅ | self-check | Selbstcheck |

## ⚡ Quick overview / Schnellüberblick

| Task / Aufgabe | English | Deutsch |
| :--- | :--- | :--- |
| Two outcomes | `IF(test, yes, no)` | `WENN(Prüfung; Dann; Sonst)` |
| All conditions true | `IF(AND(...), ...)` | `WENN(UND(...); ...)` |
| One condition enough | `IF(OR(...), ...)` | `WENN(ODER(...); ...)` |
| Several outcomes | nested IF, `>=` start at the largest limit | verschachtelte WENN, bei `>=` mit der größten Grenze beginnen |
| Table runs down | `VLOOKUP(x, $A$1:$B$9, 2, TRUE)` | `SVERWEIS(x; $A$1:$B$9; 2; WAHR)` |
| Table runs across | `HLOOKUP(x, $A$1:$D$2, 2, TRUE)` | `WVERWEIS(x; $A$1:$D$2; 2; WAHR)` |
| Result left of search column | `XLOOKUP(x, search, result)` | `XVERWEIS(x; Suchmatrix; Rückgabematrix)` |
| Fix a cell | `$B$2` (F4) | `$B$2` (F4) |
| Fix only the column or the row | `$F5` or `G$4` | `$F5` oder `G$4` |

---

**Start here / Starte hier:** open file `01_Decision_Functions.md`
