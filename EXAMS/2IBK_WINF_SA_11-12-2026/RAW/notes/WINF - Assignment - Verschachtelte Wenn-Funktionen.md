---
subject: WINF
type: assignment
status: done
due: 2026-09-26
created: 2026-09-25T13:22:47+02:00
modified: 2026-09-25T16:47:24+02:00
tags:
  - subject/winf
  - type/assignment
---

# WINF - Assignment - Verschachtelte Wenn-Funktionen

## Request and source

The request was to solve the assignment, save completed copies in this folder, and use the assignment as today's WINF topic. The Teams screenshot says there are no separate instructions; the four downloaded workbooks contain the task text used for each solution.

Due 2026-09-26 at 23:59.

## Completed files

- [[Filmkategorien_01 - Fertig.xlsx]] - nested age-category formula.
- [[Telefonabrechnung - Fertig.xlsx]] - plan-dependent fees, total including VAT, included VAT, and net amount.
- [[Betriebsabrechnungsbogen - Fertig.xlsx]] - heating and lift contributions, lookup comparisons, and totals.
- [[Bestellung_Weinversand - Fertig.xlsx]] - discount decision and monthly order statistics.

## Results and notes

- The phone bill totals €40.47 including VAT. The included VAT is €6.745 (displayed as €6.75), and the net amount is €33.725 (displayed as €33.73).
- The wine order totals 560,000 bottles across the year. The largest monthly order is 104,000, the average is 46,666.67, and the smallest is 2,300.
- The film workbook's table says “Jugendfilm bis 18 Jahre” while its next category says “nicht jugendfrei ab 18 Jahre.” The existing example formula tests ages below 18, so the completed copy follows that example: age 18 is “nicht jugendfrei.”

TODO: Confirm with the teacher whether age 18 should instead be included as a Jugendfilm.
- The phone workbook's `Loesung` tabs conflict with the tariff values on `Aufgabe`. The completed bill uses the `Aufgabe` tariff table and leaves those reference tabs unchanged.
- In the operating-cost workbook, the `Index/Match` column uses `INDEX` and `MATCH` because the spreadsheet calculation engine returned errors for `XLOOKUP`. Its results match the adjacent `HLOOKUP` fees, and the workbook recalculates without formula errors.

TODO: Rename the operating-cost worksheet `Alternativ` to `S-Verweis`, as requested in the workbook task text.

## Agent update

2026-09-25 - Marked the assignment done and the tracker entry closed at Kiarad's request. The existing clarification TODOs remain recorded.
