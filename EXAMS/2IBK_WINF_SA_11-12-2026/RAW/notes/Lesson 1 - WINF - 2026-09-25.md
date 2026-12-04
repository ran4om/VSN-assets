---
subject: WINF
type: lesson
status: in-progress
date: 2026-09-25
lesson: 1
created: 2026-09-25T13:22:47+02:00
modified: 2026-09-25T13:23:50+02:00
tags:
  - subject/winf
  - type/lesson
---

# Lesson 1 - WINF - 2026-09-25

## Topic

Verschachtelte Wenn-Funktionen in Excel: use a second condition inside the “otherwise” branch when more than two outcomes are possible. Today's practice applies that pattern to age categories, phone tariffs, and discounts, then compares lookup formulas for operating costs.

## Material

- WINF, 12:35-13:25, CERVI, room 1.12 (24); timetable marker: irregular.
- Four supplied Excel workbooks and their embedded task text. The Teams assignment had no additional instructions.
- [[03 Assignments/WINF - Verschachtelte Wenn-Funktionen/WINF - Assignment - Verschachtelte Wenn-Funktionen]]
- The available Office und Publishing textbook covers document design, correspondence, and presentations in its contents; it has no spreadsheet-functions section relevant to this task. The supplied workbooks were therefore the working material.

## Notes

A `WENN` formula checks a condition and returns one result if it is true and another if it is false. Nest another `WENN` in the false branch to test the next case. Check thresholds in order so the first matching condition gives the right category.

Example from the film task, using the workbook's age limits:

```excel
=WENN(B2<=$G$2;$F$2;WENN(B2<$G$3;$F$3;$F$4))
```

This means: age up to 12 gets “Kinderfilm”; otherwise, age below 18 gets “Jugendfilm”; all remaining ages get “nicht jugendfrei.” At age 16, the second condition is true. At age 18, the final category applies. The original sheet's wording is inconsistent about whether age 18 belongs to the middle category; the completed copy follows its existing example formula and “ab 18” threshold. TODO: Confirm the intended age-18 category with the teacher.

## Tasks and answers

Completed workbook copies are linked in the assignment note. The phone calculation gives €40.47 including VAT, €6.745 included VAT, and €33.725 excluding VAT (shown to cents as €40.47, €6.75, and €33.73).

For practice, explain without looking: why does the formula check `B2<=$G$2` before `B2<$G$3`?