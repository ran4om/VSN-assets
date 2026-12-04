# UNCO LZK 10.12.2026 set notes (Belegverbuchung)

- Stoff came only as a photo of the teacher's sheet (no exam note, no UNCO lesson notes after 29.09 in the vault). Book: Hölzel Unternehmensrechnung HAK II, printed pp. 14–24 and 38–107; PDF page = printed page + 12.
- The previous SA's OCR (2IBK_UNCO_SA_13-11-2026) had chunk-relative page markers, so it was not reused; fresh OCR of 81 pages took about a minute.
- Gap accepted by the user: stock changes of fertige/unfertige Erzeugnisse (1400/1500 ↔ 4500) are not in HAK II; written from standard HAK practice and labelled in booklet + study set.
- The Stoff's competence "betragsmäßige Erfolgs- und Liquiditätswirksamkeit" drove the design: every worked entry in RAW.md, booklet, study set and quizzes states profit (net) and liquidity (gross Kassa/Bank) amounts. Keep this for future UNCO sets.
- Verify all account numbers against `school-vault/02 Subjects/UNCO/Unterricht/Kontenplan.md`; it matched 100 % this time.
- NotebookLM was rate-limited on 04.12 (all four artifacts). Notebook 4ecbac48-… exists with the accounting prompt in manifest.json; rerun `notebooklm <ws>` the next day, then `push-assets` and `publish --target prod --replace`.
- Running vsn.mjs through the ~/.claude/skills symlink can exit silently for some commands (validate); use `node $(readlink -f …/vsn.mjs)`.
- app.vbsstudentnetwork.com did not resolve on 04.12: the domain expired 03.10.2026 and is in redemptionPeriod (NS = dns-expired.com). verify's "share URL serves the app" fails for that reason only. The app works at https://vsn-webapp.vercel.app/share/<id>.
