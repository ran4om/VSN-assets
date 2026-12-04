**Navigation:**
- ← Previous: Open file `05_Conditional_Formatting.md`
- → Next: Continue to file `07_Protection.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 06 Data Validation
# 06 Datenüberprüfung

## 📑 Contents / Inhalt

- [💡 Allowed entries / Zulässigkeit von Eingaben](#-allowed-entries--zulässigkeit-von-eingaben)
- [💡 Drop-down list / Dropdownliste](#-drop-down-list--dropdownliste)
- [💡 Input message and error alert / Eingabemeldung und Fehlermeldung](#-input-message-and-error-alert--eingabemeldung-und-fehlermeldung)
- [📝 Exercises / Übungen](#-exercises--übungen)
- [✅ Self-check / Selbstcheck](#-self-check--selbstcheck)

## 🎯 Goals / Lernziele

- 🇬🇧 You limit what a cell accepts, add a drop-down list, and set an input message and an error alert.
- 🇩🇪 Du schränkst ein, was eine Zelle annimmt, legst eine Dropdownliste an und setzt Eingabemeldung und Fehlermeldung.

---

## 💡 Allowed entries / Zulässigkeit von Eingaben

### 🇬🇧 English

> **DEFINITION:** **Data validation (Datenüberprüfung)** sets which entries a cell accepts. Path: Data › Data Validation = Daten › Datenüberprüfung. Tabs: Settings (Einstellungen), Input Message (Eingabemeldung), Error Alert (Fehlermeldung).

- **Allow (Zulassen):** Whole number (Ganze Zahl), Decimal (Dezimal), List (Liste), Date (Datum), Text length (Textlänge), Custom (Benutzerdefiniert).

**Example (Übung):** Sheet Daten, C4:C8: Allow Whole number, between 1 and 500. Allowed: 120, 500. Rejected: 0, 900, 12.5.

### 🇩🇪 Deutsch

> **DEFINITION:** Die **Datenüberprüfung (data validation)** legt fest, welche Eingaben eine Zelle annimmt. Weg: Daten › Datenüberprüfung = Data › Data Validation. Registerkarten: Einstellungen (Settings), Eingabemeldung (Input Message), Fehlermeldung (Error Alert).

- **Zulassen (Allow):** Ganze Zahl (Whole number), Dezimal (Decimal), Liste (List), Datum (Date), Textlänge (Text length), Benutzerdefiniert (Custom).

**Übung (Example):** Blatt Daten, C4:C8: Zulassen Ganze Zahl, zwischen 1 und 500. Erlaubt: 120, 500. Abgelehnt: 0, 900, 12,5.

---

## 💡 Drop-down list / Dropdownliste

### 🇬🇧 English

> **DEFINITION:** A **drop-down list (Dropdownliste)** offers fixed entries to pick from. Allow: List (Liste), Source (Quelle): `Stammkunde,Neukunde` in English Excel, `Stammkunde;Neukunde` in German Excel, or a cell range.

**Example (Übung):** Sheet Daten, B4:B8 → List with source Stammkunde, Neukunde, "In-cell dropdown" (Zellendropdown) ticked. An arrow appears next to the cell.

📊 Settings in the dialog:

| Setting | English Excel | Deutsches Excel |
| :--- | :--- | :--- |
| Allow (Zulassen) | List | Liste |
| Source (Quelle) | `Stammkunde,Neukunde` | `Stammkunde;Neukunde` |
| In-cell dropdown | ticked | Zellendropdown: Haken |

The open drop-down list in sheet Daten then offers Stammkunde and Neukunde.

### 🇩🇪 Deutsch

> **DEFINITION:** Eine **Dropdownliste (drop-down list)** bietet feste Einträge zur Auswahl. Zulassen: Liste (List), Quelle (Source): `Stammkunde;Neukunde` im deutschen Excel, `Stammkunde,Neukunde` im englischen, oder ein Zellbereich.

**Übung (Example):** Blatt Daten, B4:B8 → Liste mit Quelle Stammkunde, Neukunde, Haken bei "Zellendropdown" (In-cell dropdown). Neben der Zelle erscheint ein Pfeil.

📊 Einstellungen im Dialog:

| Einstellung | Deutsches Excel | English Excel |
| :--- | :--- | :--- |
| Zulassen (Allow) | Liste | List |
| Quelle (Source) | `Stammkunde;Neukunde` | `Stammkunde,Neukunde` |
| Zellendropdown | Haken | In-cell dropdown: ticked |

Die geöffnete Dropdownliste auf Blatt Daten bietet dann Stammkunde und Neukunde an.

---

## 💡 Input message and error alert / Eingabemeldung und Fehlermeldung

### 🇬🇧 English

> **DEFINITION:** An **input message (Eingabemeldung)** appears when the cell is selected. An **error alert (Fehlermeldung)** appears after a wrong entry.

| Style (Typ) | After a wrong entry |
| :--- | :--- |
| Stop (Stopp) | entry blocked: Retry or Cancel |
| Warning (Warnung) | "Continue?": Yes keeps the wrong value |
| Information | OK keeps the wrong value |

**Example (Übung):** B4:B8 input message title "Kundenart", text "Bitte aus der Liste wählen." C4:C8 error alert Stop, title "Ungültige Menge", text "Bitte eine ganze Zahl von 1 bis 500 eingeben." Typing 900 → blocked.

📊 After 900 is typed in C6, the Stop box appears with the title "Ungültige Menge".

⚡ **EXAM TIP:** Only Stop really blocks. With Warning or Information the wrong value can stay. Select the whole range before you open the dialog.

### 🇩🇪 Deutsch

> **DEFINITION:** Eine **Eingabemeldung (input message)** erscheint, sobald die Zelle markiert ist. Eine **Fehlermeldung (error alert)** erscheint nach einer falschen Eingabe.

| Typ (Style) | Nach einer falschen Eingabe |
| :--- | :--- |
| Stopp (Stop) | Eingabe blockiert: Wiederholen oder Abbrechen |
| Warnung (Warning) | "Fortfahren?": Ja behält den falschen Wert |
| Information | OK behält den falschen Wert |

**Übung (Example):** B4:B8 Eingabemeldung mit Titel "Kundenart", Text "Bitte aus der Liste wählen." C4:C8 Fehlermeldung Stopp, Titel "Ungültige Menge", Text "Bitte eine ganze Zahl von 1 bis 500 eingeben." Eingabe 900 → blockiert.

📊 Nachdem 900 in C6 getippt wurde, erscheint die Stopp-Meldung mit dem Titel "Ungültige Menge".

⚡ **EXAM TIP:** Nur Stopp blockiert wirklich. Bei Warnung oder Information kann der falsche Wert bleiben. Den ganzen Bereich markieren, bevor du den Dialog öffnest.

---

## 📝 Exercises / Übungen

### 🇬🇧 English

**Extra practice (Zusatzübung).**
- a) Only grades 1 to 5?
- b) "Stammkundin" typed into the list cell (style Stop)?

**Solution:**
- a) Whole number, between, minimum 1, maximum 5.
- b) Blocked, the word is not in the list.

### 🇩🇪 Deutsch

**Zusatzübung (Extra practice).**
- a) Nur Noten 1 bis 5?
- b) "Stammkundin" in die Listenzelle getippt (Typ Stopp)?

**Lösung:**
- a) Ganze Zahl, zwischen, Minimum 1, Maximum 5.
- b) Blockiert, das Wort steht nicht in der Liste.

---

## ✅ Self-check / Selbstcheck

- [ ] 🇬🇧 I know the path Data › Data Validation (Daten › Datenüberprüfung) and its three tabs.
- [ ] 🇬🇧 I can name the Allow types: whole number, decimal, list, date, text length, custom.
- [ ] 🇬🇧 I write the list source with a comma in English Excel and a semicolon in German Excel.
- [ ] 🇬🇧 I know only Stop blocks a wrong entry.
- [ ] 🇬🇧 I select the whole range before I open the dialog.
- [ ] 🇩🇪 Ich kenne den Weg Daten › Datenüberprüfung (Data › Data Validation) und die drei Registerkarten.
- [ ] 🇩🇪 Ich nenne die Zulassen-Typen: Ganze Zahl, Dezimal, Liste, Datum, Textlänge, Benutzerdefiniert.
- [ ] 🇩🇪 Ich schreibe die Listenquelle im deutschen Excel mit Strichpunkt, im englischen mit Komma.
- [ ] 🇩🇪 Ich weiß: Nur Stopp blockiert eine falsche Eingabe.
- [ ] 🇩🇪 Ich markiere den ganzen Bereich, bevor ich den Dialog öffne.

---

**Navigation:**
- ← Previous: Open file `05_Conditional_Formatting.md`
- → Next: Continue to file `07_Protection.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
