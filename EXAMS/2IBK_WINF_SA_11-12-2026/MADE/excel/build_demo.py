# Builds VSN_Excel_Demo.xlsx: one sheet per Stoff topic, data from the class workbooks.
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import ColorScaleRule, DataBarRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation

NAVY, YEL, MAG = "1E2E48", "FBC92D", "DC4EBF"
H = Font(bold=True, color="FFFFFF")
HF = PatternFill("solid", fgColor=NAVY)
T = Font(bold=True, size=14, color=NAVY)
KEY = PatternFill("solid", fgColor="FFF4CC")
thin = Side(style="thin", color="B0B7C3")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
EUR = '#,##0.00 "€"'

wb = Workbook()

def sheet(name, title):
    ws = wb.create_sheet(name)
    ws["A1"] = title
    ws["A1"].font = T
    ws.sheet_view.zoomScale = 140
    return ws

def header(ws, row, col, labels):
    for i, l in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=l)
        c.font, c.fill, c.alignment, c.border = H, HF, Alignment(horizontal="center"), BOX

def box(ws, rng):
    for r in ws[rng]:
        for c in r:
            c.border = BOX

def widths(ws, **w):
    for k, v in w.items():
        ws.column_dimensions[k].width = v

months = ["Jänner", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
          "September", "Oktober", "November", "Dezember"]
qty = [22400, 22300, 26300, 33000, 38600, 76900, 104000, 94900, 40800, 37300, 30500, 33000]

# 1 WENN (IF): Weinversand, discount from 35,000 bottles
ws = sheet("WENN", "Bestellung Weinversand: Rabatt ab 35.000 Flaschen")
header(ws, 3, 1, ["Monat", "Bestellmenge", "RABATT?"])
for i, (m, q) in enumerate(zip(months, qty)):
    r = 4 + i
    ws.cell(r, 1, m); ws.cell(r, 2, q).number_format = "#,##0"
    ws.cell(r, 3, f'=IF(B{r}>35000,"Ja","kein Rabatt")')
box(ws, "A4:C15"); widths(ws, A=14, B=16, C=16)

# 2 WENN-UND / WENN-ODER
ws = sheet("UND_ODER", "Gratislieferung (UND) und Treuebonus (ODER)")
header(ws, 3, 1, ["Kunde", "Kundenart", "Bestellmenge", "Gratislieferung (UND)", "Treuebonus (ODER)"])
cust = [("Hofer KG", "Stammkunde", 52000), ("Gasthof Rieser", "Neukunde", 61000),
        ("Pichler & Söhne", "Stammkunde", 18500), ("Café Zeiler", "Neukunde", 9800),
        ("Weinbar Staindl", "Stammkunde", 44000), ("Hotel Schober", "Neukunde", 40000)]
for i, (k, a, q) in enumerate(cust):
    r = 4 + i
    ws.cell(r, 1, k); ws.cell(r, 2, a); ws.cell(r, 3, q).number_format = "#,##0"
    ws.cell(r, 4, f'=IF(AND(C{r}>=40000,B{r}="Stammkunde"),"Ja","Nein")')
    ws.cell(r, 5, f'=IF(OR(C{r}>=40000,B{r}="Stammkunde"),"Ja","Nein")')
box(ws, "A4:E9"); widths(ws, A=18, B=14, C=15, D=23, E=20)
ws.conditional_formatting.add("D4:E9", FormulaRule(formula=['D4="Ja"'], fill=PatternFill("solid", fgColor="D9F2D9")))

# 3 Verschachtelte WENN + 4 WENNS: Filmkategorien
ws = sheet("Film", "Filmkategorien: verschachtelte WENN und WENNS")
header(ws, 3, 1, ["Film", "Altersfreigabe", "Bewertung (WENN)", "Bewertung (WENNS)"])
films = [("Max Payne", 16), ("Blade Trinity", 18), ("Krabat", 12), ("Der Mondbär", 0),
         ("X-Men", 12), ("Bedtime Stories", 0), ("Gomorrha", 16)]
for i, (f, a) in enumerate(films):
    r = 4 + i
    ws.cell(r, 1, f); ws.cell(r, 2, a)
    ws.cell(r, 3, f"=IF(B{r}<=$H$4,$G$4,IF(B{r}<$H$5,$G$5,$G$6))")
    ws.cell(r, 4, f"=_xlfn.IFS(B{r}<=$H$4,$G$4,B{r}<$H$5,$G$5,B{r}>=$H$5,$G$6)")
box(ws, "A4:D10")
header(ws, 3, 7, ["Bewertung", "Alter"])
for i, (k, a) in enumerate([("Kinderfilm", 12), ("Jugendfilm", 18), ("nicht jugendfrei", 18)]):
    ws.cell(4 + i, 7, k).fill = KEY; ws.cell(4 + i, 8, a).fill = KEY
box(ws, "G4:H6"); widths(ws, A=17, B=14, C=19, D=19, E=3, F=3, G=16, H=8)

# 5 SVERWEIS + 6 WVERWEIS: Betriebsabrechnung Sonnenschein & Co
ws = sheet("S_W_VERWEIS", "Sonnenschein & Co: Heizkosten (SVERWEIS) und Liftgebühr (WVERWEIS)")
ws.sheet_view.zoomScale = 115
header(ws, 3, 1, ["Name", "Fläche in m²", "Stock", "Heizkosten", "Liftgebühr", "Gesamt"])
people = [("Rieser Martin", 56, 1), ("Schober Susanne", 34, 3), ("Staindl Sabrina", 77, 2),
          ("Hofer Christian", 35, 5), ("Pichler Wolfgang", 120, 8), ("Zeiler Anton", 79, 7),
          ("Erbschwandtner Stefanie", 153, 3), ("Schreiber Anton", 96, 6)]
for i, (n, a, s) in enumerate(people):
    r = 4 + i
    ws.cell(r, 1, n); ws.cell(r, 2, a); ws.cell(r, 3, s)
    ws.cell(r, 4, f"=VLOOKUP(B{r},$H$4:$I$8,2,TRUE)").number_format = EUR
    ws.cell(r, 5, f"=HLOOKUP(C{r},$I$11:$L$12,2,TRUE)").number_format = EUR
    ws.cell(r, 6, f"=D{r}+E{r}").number_format = EUR
box(ws, "A4:F11")
header(ws, 3, 8, ["ab m²", "Heizkosten"])
for i, (a, e) in enumerate([(30, 56), (55, 78), (75, 109), (95, 130), (125, 168)]):
    ws.cell(4 + i, 8, a).fill = KEY; c = ws.cell(4 + i, 9, e); c.fill = KEY; c.number_format = EUR
box(ws, "H4:I8")
ws.cell(11, 8, "ab Stock").font = H; ws.cell(11, 8).fill = HF
ws.cell(12, 8, "Liftgebühr").font = H; ws.cell(12, 8).fill = HF
for i, (s, e) in enumerate([(1, 15), (3, 25), (5, 35), (7, 55)]):
    ws.cell(11, 9 + i, s).fill = KEY; c = ws.cell(12, 9 + i, e); c.fill = KEY; c.number_format = EUR
box(ws, "H11:L12"); widths(ws, A=23, B=13, C=8, D=12, E=12, F=12, G=3, H=12, I=12, J=10, K=10, L=10)

# 7 XVERWEIS: search column right of result column
ws = sheet("XVERWEIS", "Artikelliste: Artikelnummer zum Namen finden (XVERWEIS)")
header(ws, 3, 1, ["Art.-Nr.", "Artikel", "Preis"])
items = [(4711, "H2Ö 1 l Wasser", 0.89), (4712, "Apfelsaft 1 l", 1.79), (4713, "Grüner Veltliner", 7.90),
         (4714, "Zweigelt", 8.50), (4715, "Traubensaft 1 l", 2.29), (4716, "Holunder-Sirup", 4.20)]
for i, (n, a, p) in enumerate(items):
    r = 4 + i
    ws.cell(r, 1, n); ws.cell(r, 2, a); ws.cell(r, 3, p).number_format = EUR
box(ws, "A4:C9")
header(ws, 3, 5, ["Suchbegriff", "Art.-Nr."])
ws["E4"] = "Zweigelt"; ws["E4"].fill = KEY
ws["F4"] = '=_xlfn.XLOOKUP(E4,B4:B9,A4:A9,"nicht gefunden")'
ws["E5"] = "Rotwein"; ws["E5"].fill = KEY
ws["F5"] = '=_xlfn.XLOOKUP(E5,B4:B9,A4:A9,"nicht gefunden")'
box(ws, "E4:F5"); widths(ws, A=10, B=19, C=10, D=3, E=14, F=16)

# 8 Bezüge: relative / absolute / mixed + Autoausfüllen
ws = sheet("Bezuege", "Relative, absolute und gemischte Bezüge")
ws["A2"] = "MwSt-Satz"; ws["B2"] = 0.2; ws["B2"].number_format = "0%"; ws["B2"].fill = KEY
header(ws, 4, 1, ["Artikel", "Netto", "MwSt", "Brutto"])
for i, (n, a, p) in enumerate(items[:5]):
    r = 5 + i
    ws.cell(r, 1, a); ws.cell(r, 2, p).number_format = EUR
    ws.cell(r, 3, f"=B{r}*$B$2").number_format = EUR
    ws.cell(r, 4, f"=B{r}+C{r}").number_format = EUR
box(ws, "A5:D9")
ws["F4"] = "Preis \\ Rabatt"; ws["F4"].font = H; ws["F4"].fill = HF
for j, d in enumerate([0.05, 0.10, 0.15]):
    c = ws.cell(4, 7 + j, d); c.number_format = "0%"; c.fill = KEY
for i, p in enumerate([10, 20, 50, 100]):
    c = ws.cell(5 + i, 6, p); c.number_format = EUR; c.fill = KEY
    for j in range(3):
        col = "GHI"[j]
        ws.cell(5 + i, 7 + j, f"=$F{5+i}*(1-{col}$4)").number_format = EUR
box(ws, "F4:I8"); widths(ws, A=18, B=11, C=11, D=11, E=3, F=15, G=11, H=11, I=11)

ws = sheet("Autoausfuellen", "Autoausfüllen: Reihen fortsetzen")
header(ws, 3, 1, ["Woche", "Menge", "Datum (Montag)"])
from datetime import date, timedelta
for i, m in enumerate(months):
    ws.cell(4 + i, 1, f"Woche {i + 1}"); ws.cell(4 + i, 2, (i + 1) * 5)
    c = ws.cell(4 + i, 3, date(2027, 1, 4) + timedelta(weeks=i)); c.number_format = "DD.MM.YYYY"
widths(ws, A=14, B=8, C=14)

# 9 Bedingte Formatierung
ws = sheet("Bedingt", "Bedingte Formatierung: Datenbalken, Farbskala, Regel mit Zellbezug")
ws["E2"] = "Zielmenge"; ws["F2"] = 40000; ws["F2"].number_format = "#,##0"; ws["F2"].fill = KEY
header(ws, 3, 1, ["Monat", "Bestellmenge", "Datenbalken"])
for i, (m, q) in enumerate(zip(months, qty)):
    r = 4 + i
    ws.cell(r, 1, m); ws.cell(r, 2, q).number_format = "#,##0"; ws.cell(r, 3, f"=B{r}").number_format = "#,##0"
box(ws, "A4:C15"); widths(ws, A=14, B=16, C=22, D=3, E=12, F=10)
ws.conditional_formatting.add("B4:B15", FormulaRule(formula=["$B4>=$F$2"], fill=PatternFill("solid", fgColor="F8D4EF"), font=Font(bold=True, color="8A1F73")))
ws.conditional_formatting.add("C4:C15", DataBarRule(start_type="min", end_type="max", color="2980B9", showValue=True))
ws.conditional_formatting.add("A4:A15", FormulaRule(formula=["$B4>=$F$2"], fill=PatternFill("solid", fgColor="F8D4EF")))
ws2 = sheet("Farbskala", "Farbskala: Umsatz je Filiale und Quartal")
header(ws2, 3, 1, ["Filiale", "Q1", "Q2", "Q3", "Q4"])
data = [("Linz", 41, 55, 78, 62), ("Wels", 33, 29, 47, 51), ("Steyr", 22, 38, 35, 30), ("Enns", 15, 19, 26, 44)]
for i, row in enumerate(data):
    for j, v in enumerate(row):
        c = ws2.cell(4 + i, 1 + j, v)
        if j: c.number_format = '#,##0" T€"'
box(ws2, "A4:E7"); widths(ws2, A=12, B=10, C=10, D=10, E=10)
ws2.conditional_formatting.add("B4:E7", ColorScaleRule(start_type="min", start_color="F8696B", mid_type="percentile", mid_value=50, mid_color="FFEB84", end_type="max", end_color="63BE7B"))

# 10 Datenüberprüfung
ws = sheet("Daten", "Datenüberprüfung: nur gültige Eingaben")
header(ws, 3, 1, ["Kunde", "Kundenart", "Menge (1 bis 500)"])
for i, (k, a, q) in enumerate([("Hofer KG", "Stammkunde", 120), ("Gasthof Rieser", "Neukunde", 45), ("Café Zeiler", "", None)]):
    ws.cell(4 + i, 1, k); ws.cell(4 + i, 2, a or None); ws.cell(4 + i, 3, q)
box(ws, "A4:C8"); widths(ws, A=18, B=16, C=19)
dv = DataValidation(type="list", formula1='"Stammkunde,Neukunde"', allow_blank=True)
dv.promptTitle, dv.prompt = "Kundenart", "Bitte aus der Liste wählen."
dv.showInputMessage = True
dv.add("B4:B8"); ws.add_data_validation(dv)
dv2 = DataValidation(type="whole", operator="between", formula1="1", formula2="500", allow_blank=True)
dv2.errorTitle, dv2.error, dv2.errorStyle, dv2.showErrorMessage = "Ungültige Menge", "Bitte eine ganze Zahl von 1 bis 500 eingeben.", "stop", True
dv2.add("C4:C8"); ws.add_data_validation(dv2)

# 11 Schutz
ws = sheet("Schutz", "Blattschutz, Arbeitsmappenschutz, Dateischutz")
ws["A3"] = "Eingabe (entsperrt)"; ws["B3"] = 100; ws["B3"].fill = KEY
ws["A4"] = "Formel (gesperrt)"; ws["B4"] = "=B3*1.2"
from openpyxl.styles import Protection
ws["B3"].protection = Protection(locked=False)
widths(ws, A=22, B=12)

del wb["Sheet"]
wb.properties.creator = "VSN"
wb.save(sys.argv[1])
print("ok", wb.sheetnames)
