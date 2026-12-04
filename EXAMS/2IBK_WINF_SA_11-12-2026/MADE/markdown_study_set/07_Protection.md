**Navigation:**
- ← Previous: Open file `06_Data_Validation.md`
- → Next: Back to the start, open file `00_MASTER_Study_Guide.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`

---

# 07 Protection: Sheet, Workbook, File
# 07 Schutz: Blattschutz, Arbeitsmappenschutz, Dateischutz

## 📑 Contents / Inhalt

- [💡 Protect Sheet / Blattschutz](#-protect-sheet--blattschutz)
- [💡 Protect Workbook structure / Arbeitsmappenschutz](#-protect-workbook-structure--arbeitsmappenschutz)
- [💡 File protection / Dateischutz](#-file-protection--dateischutz)
- [📝 Exercises / Übungen](#-exercises--übungen)
- [✅ Self-check / Selbstcheck](#-self-check--selbstcheck)

## 🎯 Goals / Lernziele

- 🇬🇧 You protect formulas with sheet protection, sheets with workbook protection, and the whole file with a password.
- 🇩🇪 Du schützt Formeln mit dem Blattschutz, Blätter mit dem Arbeitsmappenschutz und die ganze Datei mit einem Kennwort.

---

## 💡 Protect Sheet / Blattschutz

### 🇬🇧 English

> **DEFINITION:** **Protect Sheet (Blatt schützen / Blattschutz)** blocks changes to locked cells. Path: Review › Protect Sheet = Überprüfen › Blatt schützen. All cells are locked by default, but locking only works once the sheet is protected.

- Unlock input cells first: Format Cells › Protection › untick Locked = Zellen formatieren › Schutz › Gesperrt (Ctrl/Strg + 1).
- Remove it: Review › Unprotect Sheet = Überprüfen › Blattschutz aufheben.

**Example (Übung):** Sheet Schutz: B3 = 100 (input, unlocked), B4 `=B3*1.2` (German `=B3*1,2`, locked) = 120.
- Unlock B3, then protect the sheet. B3 → 250, B4 shows 300. Typing in B4 is refused.

⚡ **EXAM TIP:** Order: 1. unlock input cells, 2. protect the sheet. Unlocking without protecting protects nothing.

### 🇩🇪 Deutsch

> **DEFINITION:** Der **Blattschutz (Blatt schützen / Protect Sheet)** verhindert Änderungen an gesperrten Zellen. Weg: Überprüfen › Blatt schützen = Review › Protect Sheet. Alle Zellen sind standardmäßig gesperrt, die Sperre wirkt aber erst, wenn das Blatt geschützt ist.

- Eingabezellen zuerst entsperren: Zellen formatieren › Schutz › Haken bei Gesperrt entfernen = Format Cells › Protection › Locked (Strg/Ctrl + 1).
- Aufheben: Überprüfen › Blattschutz aufheben = Review › Unprotect Sheet.

**Übung (Example):** Blatt Schutz: B3 = 100 (Eingabe, entsperrt), B4 `=B3*1,2` (englisch `=B3*1.2`, gesperrt) = 120.
- B3 entsperren, dann Blatt schützen. B3 → 250, B4 zeigt 300. Eine Eingabe in B4 wird verweigert.

⚡ **EXAM TIP:** Reihenfolge: 1. Eingabezellen entsperren, 2. Blatt schützen. Entsperren ohne Blattschutz schützt gar nichts.

---

## 💡 Protect Workbook structure / Arbeitsmappenschutz

### 🇬🇧 English

> **DEFINITION:** **Protect Workbook structure (Arbeitsmappe schützen / Arbeitsmappenschutz)** stops adding, deleting, renaming, moving and hiding sheets. Cell contents stay editable. Path: Review › Protect Workbook = Überprüfen › Arbeitsmappe schützen.

### 🇩🇪 Deutsch

> **DEFINITION:** Der **Arbeitsmappenschutz (Arbeitsmappe schützen / Protect Workbook structure)** verhindert, dass Blätter eingefügt, gelöscht, umbenannt, verschoben oder ausgeblendet werden. Die Zellinhalte bleiben änderbar. Weg: Überprüfen › Arbeitsmappe schützen = Review › Protect Workbook.

---

## 💡 File protection / Dateischutz

### 🇬🇧 English

> **DEFINITION:** **File protection (Dateischutz)** puts a password on the whole file.

- **Encrypt with Password (Mit Kennwort verschlüsseln):** File › Info › Protect Workbook = Datei › Informationen › Arbeitsmappe schützen. Nobody opens the file without the password.
- **General Options (Allgemeine Optionen):** File › Save As › Tools › General Options = Speichern unter › Tools › Allgemeine Optionen. Password to open (Kennwort zum Öffnen) or password to modify (Kennwort zum Ändern). Without the second one the file opens read-only.

> **INFO:** A forgotten password cannot be recovered.

📊 The three protection levels and where you find them:

| Level | Where | Path |
| :--- | :--- | :--- |
| Sheet (Blatt) | Protect Sheet dialog | Review › Protect Sheet |
| Workbook structure (Arbeitsmappe) | Protect Structure and Windows dialog | Review › Protect Workbook |
| File (Datei) | menu | File › Info › Protect Workbook |

### 🇩🇪 Deutsch

> **DEFINITION:** Der **Dateischutz (file protection)** legt ein Kennwort auf die ganze Datei.

- **Mit Kennwort verschlüsseln (Encrypt with Password):** Datei › Informationen › Arbeitsmappe schützen = File › Info › Protect Workbook. Ohne Kennwort öffnet niemand die Datei.
- **Allgemeine Optionen (General Options):** Speichern unter › Tools › Allgemeine Optionen = File › Save As › Tools › General Options. Kennwort zum Öffnen (password to open) oder Kennwort zum Ändern (password to modify). Ohne das zweite öffnet sich die Datei schreibgeschützt.

> **INFO:** Ein vergessenes Kennwort lässt sich nicht wiederherstellen.

📊 Die drei Schutzstufen und wo du sie findest:

| Stufe | Wo | Weg |
| :--- | :--- | :--- |
| Blatt | Dialog Blatt schützen | Überprüfen › Blatt schützen |
| Arbeitsmappe | Dialog Struktur und Fenster schützen | Überprüfen › Arbeitsmappe schützen |
| Datei | Menü | Datei › Informationen › Arbeitsmappe schützen |

---

## 📝 Exercises / Übungen

### 🇬🇧 English

**Extra practice (Zusatzübung).** Which protection?
- a) Formulas must not be overwritten.
- b) Sheets must not be deleted or renamed.
- c) Strangers must not open the file.

**Solution:**
- a) Blattschutz (input cells unlocked).
- b) Arbeitsmappenschutz.
- c) Dateischutz, password to open.

### 🇩🇪 Deutsch

**Zusatzübung (Extra practice).** Welcher Schutz?
- a) Formeln dürfen nicht überschrieben werden.
- b) Blätter dürfen nicht gelöscht oder umbenannt werden.
- c) Fremde dürfen die Datei nicht öffnen.

**Lösung:**
- a) Blattschutz (Eingabezellen entsperrt).
- b) Arbeitsmappenschutz.
- c) Dateischutz, Kennwort zum Öffnen.

---

## ✅ Self-check / Selbstcheck

- [ ] 🇬🇧 I unlock the input cells first, then I protect the sheet.
- [ ] 🇬🇧 I know workbook protection stops adding, deleting, renaming, moving and hiding sheets.
- [ ] 🇬🇧 I know the difference between password to open and password to modify.
- [ ] 🇬🇧 I know a forgotten password cannot be recovered.
- [ ] 🇩🇪 Ich entsperre zuerst die Eingabezellen, dann schütze ich das Blatt.
- [ ] 🇩🇪 Ich weiß: Der Arbeitsmappenschutz verhindert Einfügen, Löschen, Umbenennen, Verschieben und Ausblenden von Blättern.
- [ ] 🇩🇪 Ich kenne den Unterschied zwischen Kennwort zum Öffnen und Kennwort zum Ändern.
- [ ] 🇩🇪 Ich weiß: Ein vergessenes Kennwort lässt sich nicht wiederherstellen.

---

**Navigation:**
- ← Previous: Open file `06_Data_Validation.md`
- → Next: Back to the start, open file `00_MASTER_Study_Guide.md`
- ↑ Back to Master Guide: Open file `00_MASTER_Study_Guide.md`
