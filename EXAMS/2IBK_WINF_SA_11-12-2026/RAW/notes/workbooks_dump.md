
# Bestellung_Weinversand - Fertig.xlsx

## Sheet Tabelle1 (A1:I25)
A1: Produktgruppe
B1: Monat
C1: Bestellmenge
D1: RABATT?
A2: H2Ö 1 l Wasser
B2: Jänner
C2: 22400
D2: =IF(C2>35000,"Ja","kein Rabatt")
A3: H2Ö 1 l Wasser
B3: Februar
C3: 22300
D3: =IF(C3>35000,"Ja","kein Rabatt")
A4: H2Ö 1 l Wasser
B4: März
C4: 26300
D4: =IF(C4>35000,"Ja","kein Rabatt")
A5: H2Ö 1 l Wasser
B5: April
C5: 33000
D5: =IF(C5>35000,"Ja","kein Rabatt")
A6: H2Ö 1 l Wasser
B6: Mai
C6: 38600
D6: =IF(C6>35000,"Ja","kein Rabatt")
A7: H2Ö 1 l Wasser
B7: Juni
C7: 76900
D7: =IF(C7>35000,"Ja","kein Rabatt")
A8: H2Ö 1 l Wasser
B8: Juli
C8: 104000
D8: =IF(C8>35000,"Ja","kein Rabatt")
A9: H2Ö 1 l Wasser
B9: August
C9: 94900
D9: =IF(C9>35000,"Ja","kein Rabatt")
A10: H2Ö 1 l Wasser
B10: September
C10: 40800
D10: =IF(C10>35000,"Ja","kein Rabatt")
A11: H2Ö 1 l Wasser
B11: Oktober
C11: 37300
D11: =IF(C11>35000,"Ja","kein Rabatt")
A12: H2Ö 1 l Wasser
B12: November
C12: 30500
D12: =IF(C12>35000,"Ja","kein Rabatt")
A13: H2Ö 1 l Wasser
B13: Dezember
C13: 33000
D13: =IF(C13>35000,"Ja","kein Rabatt")
A14: Gesamtmenge der best. Flaschen
C14: =SUM(C2:C13)
A15: höchste Bestellmenge
C15: =MAX(C2:C13)
A16: durchschnittliche Bestellmenge 
C16: =AVERAGE(C2:C13)
A17: geringste Bestellmenge 
C17: =MIN(C2:C13)

## Sheet Tabelle2 (A1:A1)

## Sheet Tabelle3 (A1:A1)

# Betriebsabrechnungsbogen - Fertig.xlsx

## Sheet Wenn-Fkt.  (A1:G20)
B1: Sonnenschein & Co
Hausverwaltung
A2: Nr.
B2: Name
C2: Fläche in m²
D2: Stock
E2: Heizkosten
F2: Liftgebühr
G2: Gesamt
A3: 1
B3: Rieser Martin
C3: 56
D3: 1
E3: =IF(C3>=$B$20,$C$20,IF(C3>=$B$19,$C$19,IF(C3>=$B$18,$C$18,IF(C3>=$B$17,$C$17,$C$16))))
F3: =IF(D3>=$E$19,$F$19,IF(D3>=$E$18,$F$18,IF(D3>=$E$17,$F$17,$F$16)))
G3: =SUM(E3:F3)
A4: 2
B4: Schober Susanne
C4: 34
D4: 3
E4: =IF(C4>=$B$20,$C$20,IF(C4>=$B$19,$C$19,IF(C4>=$B$18,$C$18,IF(C4>=$B$17,$C$17,$C$16))))
F4: =IF(D4>=$E$19,$F$19,IF(D4>=$E$18,$F$18,IF(D4>=$E$17,$F$17,$F$16)))
G4: =SUM(E4:F4)
A5: 3
B5: Staindl Sabrina
C5: 77
D5: 2
E5: =IF(C5>=$B$20,$C$20,IF(C5>=$B$19,$C$19,IF(C5>=$B$18,$C$18,IF(C5>=$B$17,$C$17,$C$16))))
F5: =IF(D5>=$E$19,$F$19,IF(D5>=$E$18,$F$18,IF(D5>=$E$17,$F$17,$F$16)))
G5: =SUM(E5:F5)
A6: 4
B6: Hofer Christian
C6: 35
D6: 5
E6: =IF(C6>=$B$20,$C$20,IF(C6>=$B$19,$C$19,IF(C6>=$B$18,$C$18,IF(C6>=$B$17,$C$17,$C$16))))
F6: =IF(D6>=$E$19,$F$19,IF(D6>=$E$18,$F$18,IF(D6>=$E$17,$F$17,$F$16)))
G6: =SUM(E6:F6)
A7: 5
B7: Pichler Wolfgang
C7: 120
D7: 8
E7: =IF(C7>=$B$20,$C$20,IF(C7>=$B$19,$C$19,IF(C7>=$B$18,$C$18,IF(C7>=$B$17,$C$17,$C$16))))
F7: =IF(D7>=$E$19,$F$19,IF(D7>=$E$18,$F$18,IF(D7>=$E$17,$F$17,$F$16)))
G7: =SUM(E7:F7)
A8: 6
B8: Zeiler Anton
C8: 79
D8: 7
E8: =IF(C8>=$B$20,$C$20,IF(C8>=$B$19,$C$19,IF(C8>=$B$18,$C$18,IF(C8>=$B$17,$C$17,$C$16))))
F8: =IF(D8>=$E$19,$F$19,IF(D8>=$E$18,$F$18,IF(D8>=$E$17,$F$17,$F$16)))
G8: =SUM(E8:F8)
A9: 7
B9: Erbschwandtner Stefanie
C9: 153
D9: 3
E9: =IF(C9>=$B$20,$C$20,IF(C9>=$B$19,$C$19,IF(C9>=$B$18,$C$18,IF(C9>=$B$17,$C$17,$C$16))))
F9: =IF(D9>=$E$19,$F$19,IF(D9>=$E$18,$F$18,IF(D9>=$E$17,$F$17,$F$16)))
G9: =SUM(E9:F9)
A10: 8
B10: Schreiber Anton
C10: 96
D10: 6
E10: =IF(C10>=$B$20,$C$20,IF(C10>=$B$19,$C$19,IF(C10>=$B$18,$C$18,IF(C10>=$B$17,$C$17,$C$16))))
F10: =IF(D10>=$E$19,$F$19,IF(D10>=$E$18,$F$18,IF(D10>=$E$17,$F$17,$F$16)))
G10: =SUM(E10:F10)
A11: 9
B11: Fleißig Christian
C11: 80
D11: 2
E11: =IF(C11>=$B$20,$C$20,IF(C11>=$B$19,$C$19,IF(C11>=$B$18,$C$18,IF(C11>=$B$17,$C$17,$C$16))))
F11: =IF(D11>=$E$19,$F$19,IF(D11>=$E$18,$F$18,IF(D11>=$E$17,$F$17,$F$16)))
G11: =SUM(E11:F11)
A12: 10
B12: Schimpl Franziska
C12: 35
D12: 2
E12: =IF(C12>=$B$20,$C$20,IF(C12>=$B$19,$C$19,IF(C12>=$B$18,$C$18,IF(C12>=$B$17,$C$17,$C$16))))
F12: =IF(D12>=$E$19,$F$19,IF(D12>=$E$18,$F$18,IF(D12>=$E$17,$F$17,$F$16)))
G12: =SUM(E12:F12)
B15: Heizkostenbeitrag ab m²
E15: Liftgebühr stockabhängig
B16: 30
C16: 56
E16: 1
F16: 15
B17: 55
C17: 78
E17: 3
F17: 25
B18: 75
C18: 109
E18: 5
F18: 35
B19: 95
C19: 130
E19: 7
F19: 55
B20: 125
C20: 168

## Sheet Alternativ (A2:O22)
B2: Sonnenschein & Co
Hausverwaltung
E3: WENN
F3: S-Verweis
G3: Index/Match
H3: W-Verweist
A4: Nr.
B4: Name
C4: Fläche in m²
D4: Stock
E4: Heizkosten
F4:  Heizkosten alternativ
G4: Liftgebühr
H4: Liftgebühr alternativ
I4: Gesamt
A5: 1
B5: Rieser Martin
C5: 56
D5: 1
E5: =IF(C5>=$B$22,$C$22,IF(C5>=$B$21,$C$21,IF(C5>=$B$20,$C$20,IF(C5>=$B$19,$C$19,$C$18))))
F5: =VLOOKUP(C5,$B$18:$C$22,2,TRUE)
G5: =INDEX($L$18:$O$18,1,MATCH(D5,$L$17:$O$17,1))
H5: =HLOOKUP(D5,$L$17:$O$18,2,TRUE)
I5: =E5+G5
A6: 2
B6: Schober Susanne
C6: 34
D6: 3
E6: =IF(C6>=$B$22,$C$22,IF(C6>=$B$21,$C$21,IF(C6>=$B$20,$C$20,IF(C6>=$B$19,$C$19,$C$18))))
F6: =VLOOKUP(C6,$B$18:$C$22,2,TRUE)
G6: =INDEX($L$18:$O$18,1,MATCH(D6,$L$17:$O$17,1))
H6: =HLOOKUP(D6,$L$17:$O$18,2,TRUE)
I6: =E6+G6
A7: 3
B7: Staindl Sabrina
C7: 77
D7: 2
E7: =IF(C7>=$B$22,$C$22,IF(C7>=$B$21,$C$21,IF(C7>=$B$20,$C$20,IF(C7>=$B$19,$C$19,$C$18))))
F7: =VLOOKUP(C7,$B$18:$C$22,2,TRUE)
G7: =INDEX($L$18:$O$18,1,MATCH(D7,$L$17:$O$17,1))
H7: =HLOOKUP(D7,$L$17:$O$18,2,TRUE)
I7: =E7+G7
A8: 4
B8: Hofer Christian
C8: 35
D8: 5
E8: =IF(C8>=$B$22,$C$22,IF(C8>=$B$21,$C$21,IF(C8>=$B$20,$C$20,IF(C8>=$B$19,$C$19,$C$18))))
F8: =VLOOKUP(C8,$B$18:$C$22,2,TRUE)
G8: =INDEX($L$18:$O$18,1,MATCH(D8,$L$17:$O$17,1))
H8: =HLOOKUP(D8,$L$17:$O$18,2,TRUE)
I8: =E8+G8
A9: 5
B9: Pichler Wolfgang
C9: 120
D9: 8
E9: =IF(C9>=$B$22,$C$22,IF(C9>=$B$21,$C$21,IF(C9>=$B$20,$C$20,IF(C9>=$B$19,$C$19,$C$18))))
F9: =VLOOKUP(C9,$B$18:$C$22,2,TRUE)
G9: =INDEX($L$18:$O$18,1,MATCH(D9,$L$17:$O$17,1))
H9: =HLOOKUP(D9,$L$17:$O$18,2,TRUE)
I9: =E9+G9
A10: 6
B10: Zeiler Anton
C10: 79
D10: 7
E10: =IF(C10>=$B$22,$C$22,IF(C10>=$B$21,$C$21,IF(C10>=$B$20,$C$20,IF(C10>=$B$19,$C$19,$C$18))))
F10: =VLOOKUP(C10,$B$18:$C$22,2,TRUE)
G10: =INDEX($L$18:$O$18,1,MATCH(D10,$L$17:$O$17,1))
H10: =HLOOKUP(D10,$L$17:$O$18,2,TRUE)
I10: =E10+G10
A11: 7
B11: Erbschwandtner Stefanie
C11: 153
D11: 3
E11: =IF(C11>=$B$22,$C$22,IF(C11>=$B$21,$C$21,IF(C11>=$B$20,$C$20,IF(C11>=$B$19,$C$19,$C$18))))
F11: =VLOOKUP(C11,$B$18:$C$22,2,TRUE)
G11: =INDEX($L$18:$O$18,1,MATCH(D11,$L$17:$O$17,1))
H11: =HLOOKUP(D11,$L$17:$O$18,2,TRUE)
I11: =E11+G11
A12: 8
B12: Schreiber Anton
C12: 96
D12: 6
E12: =IF(C12>=$B$22,$C$22,IF(C12>=$B$21,$C$21,IF(C12>=$B$20,$C$20,IF(C12>=$B$19,$C$19,$C$18))))
F12: =VLOOKUP(C12,$B$18:$C$22,2,TRUE)
G12: =INDEX($L$18:$O$18,1,MATCH(D12,$L$17:$O$17,1))
H12: =HLOOKUP(D12,$L$17:$O$18,2,TRUE)
I12: =E12+G12
A13: 9
B13: Fleißig Christian
C13: 80
D13: 2
E13: =IF(C13>=$B$22,$C$22,IF(C13>=$B$21,$C$21,IF(C13>=$B$20,$C$20,IF(C13>=$B$19,$C$19,$C$18))))
F13: =VLOOKUP(C13,$B$18:$C$22,2,TRUE)
G13: =INDEX($L$18:$O$18,1,MATCH(D13,$L$17:$O$17,1))
H13: =HLOOKUP(D13,$L$17:$O$18,2,TRUE)
I13: =E13+G13
A14: 10
B14: Schimpl Franziska
C14: 35
D14: 2
E14: =IF(C14>=$B$22,$C$22,IF(C14>=$B$21,$C$21,IF(C14>=$B$20,$C$20,IF(C14>=$B$19,$C$19,$C$18))))
F14: =VLOOKUP(C14,$B$18:$C$22,2,TRUE)
G14: =INDEX($L$18:$O$18,1,MATCH(D14,$L$17:$O$17,1))
H14: =HLOOKUP(D14,$L$17:$O$18,2,TRUE)
I14: =E14+G14
B17: Heizkostenbeitrag ab m²
E17: Liftgebühr stockabhängig
K17: Liftgebühr stockabhängig
L17: 1
M17: 3
N17: 5
O17: 7
B18: 30
C18: 56
E18: 15
G18: 1
L18: 15
M18: 25
N18: 35
O18: 55
B19: 55
C19: 78
E19: 25
G19: 3
B20: 75
C20: 109
E20: 35
G20: 5
B21: 95
C21: 130
E21: 55
G21: 7
B22: 125
C22: 168

# Filmkategorien_01 - Fertig.xlsx

## Sheet Aufgabe (A1:G12)
A1: Film
B1: Altersfreigabe
C1: Bewertung
F1: Bewertung
G1: Kategorien
A2: Max Payne
B2: 16
C2: =IF(B2<=$G$2,$F$2,IF(B2<$G$3,$F$3,$F$4))
F2: Kinderfilm
G2: 12
A3: Blade Trinity
B3: 18
C3: =IF(B3<=$G$2,$F$2,IF(B3<$G$3,$F$3,$F$4))
F3: Jugendfilm
G3: 18
A4: James Bond - Ein Quantum Trost
B4: 12
C4: =IF(B4<=$G$2,$F$2,IF(B4<$G$3,$F$3,$F$4))
F4: nicht jugendfrei
G4: 18
A5: Krabat
B5: 12
C5: =IF(B5<=$G$2,$F$2,IF(B5<$G$3,$F$3,$F$4))
A6: Der Mondbär
B6: 0
C6: =IF(B6<=$G$2,$F$2,IF(B6<$G$3,$F$3,$F$4))
A7: X-Men
B7: 12
C7: =IF(B7<=$G$2,$F$2,IF(B7<$G$3,$F$3,$F$4))
A8: Australia
B8: 12
C8: =IF(B8<=$G$2,$F$2,IF(B8<$G$3,$F$3,$F$4))
A9: Bedtime Stories
B9: 0
C9: =IF(B9<=$G$2,$F$2,IF(B9<$G$3,$F$3,$F$4))
A10: Gomorrha- Reise in das Reich der Camorra
B10: 16
C10: =IF(B10<=$G$2,$F$2,IF(B10<$G$3,$F$3,$F$4))
A11: The Happening
B11: 16
C11: =IF(B11<=$G$2,$F$2,IF(B11<$G$3,$F$3,$F$4))
A12: Underworld
B12: 18
C12: =IF(B12<=$G$2,$F$2,IF(B12<$G$3,$F$3,$F$4))

## Sheet Loesung1 (A1:F12)
A1: Film
B1: Altersfreigabe
C1: Bewertung
E1: Kategorien
F1: Bewertung
A2: Max Payne
B2: 16
C2: =IF(B2<=$E$2,$F$2,IF(B2<$E$3,$F$3,$F$4))
E2: 12
F2: Kinderfilm
A3: Blade Trinity
B3: 18
C3: =IF(B3<=$E$2,$F$2,IF(B3<$E$3,$F$3,$F$4))
E3: 18
F3: Jugendfilm
A4: James Bond - Ein Quantum Trost
B4: 12
C4: =IF(B4<=$E$2,$F$2,IF(B4<$E$3,$F$3,$F$4))
E4: 18
F4: nicht Jugendfrei
A5: Krabat
B5: 12
C5: =IF(B5<=$E$2,$F$2,IF(B5<$E$3,$F$3,$F$4))
A6: Der Mondbär
B6: 0
C6: =IF(B6<=$E$2,$F$2,IF(B6<$E$3,$F$3,$F$4))
A7: X-Men
B7: 12
C7: =IF(B7<=$E$2,$F$2,IF(B7<$E$3,$F$3,$F$4))
A8: Australia
B8: 12
C8: =IF(B8<=$E$2,$F$2,IF(B8<$E$3,$F$3,$F$4))
A9: Bedtime Stories
B9: 0
C9: =IF(B9<=$E$2,$F$2,IF(B9<$E$3,$F$3,$F$4))
A10: Gomorrha- Reise in das Reich der Camorra
B10: 16
C10: =IF(B10<=$E$2,$F$2,IF(B10<$E$3,$F$3,$F$4))
A11: The Happening
B11: 16
C11: =IF(B11<=$E$2,$F$2,IF(B11<$E$3,$F$3,$F$4))
A12: Underworld
B12: 18
C12: =IF(B12<=$E$2,$F$2,IF(B12<$E$3,$F$3,$F$4))

## Sheet Punkte (A1:C12)
A1: C12
C2: 1
C3: 1
C4: 1
C5: 1
C6: 1
C7: 1
C8: 1
C9: 1
C10: 1
C11: 1
C12: 1

# Telefonabrechnung - Fertig.xlsx

## Sheet Aufgabe (A1:H23)
A1: Telefonrechnung von Flower
A3: Entgelte pro Minute und inkl. USt.
C3: Freizeit
D3: Geschäftszeit
A4: Gebührenmodelle
B4: Monatliche Grundgebühr
C4: Zu anderen Mobilnetzen
E4: Zum Festnetz
F4: im eigenen Netz
G4: Abfrage der Flower-BOX
H4: SMS
A5: Flower 7
B5: 7
C5: 0.06
D5: 0.05
E5: 0.05
F5: 0.01
G5: 0.05
H5: 0.05
A6: Flower CLASSIC
B6: 18.1
C6: 0.03
D6: 0.02
E6: 0.02
F6: 0.01
G6: 0.05
H6: 0.04
A7: Flower STANDARD
B7: 29
C7: 0
D7: 0
E7: 0
F7: 0
G7: 0
H7: 0
A9: Telefonrechnung vom Monat Jänner
B12: Gesprächszeit in Minuten
C12: Kosten
A13: Gebührenmodell:
C13: Flower 7
A14: Grundgebühr:
C14: =IF($C$13=$A$5,$B$5,IF($C$13=$A$6,$B$6,$B$7))
A15: Zu anderen Mobilnetzen-Freizeit:
B15: 147
C15: =B15*IF($C$13=$A$5,$C$5,IF($C$13=$A$6,$C$6,$C$7))
A16: Zu anderen Mobilnetzen-Geschäftszeit:
B16: 95
C16: =B16*IF($C$13=$A$5,$D$5,IF($C$13=$A$6,$D$6,$D$7))
A17: Zum Festnetz:
B17: 289
C17: =B17*IF($C$13=$A$5,$E$5,IF($C$13=$A$6,$E$6,$E$7))
A18: im eigenen Netz:
B18: 345
C18: =B18*IF($C$13=$A$5,$F$5,IF($C$13=$A$6,$F$6,$F$7))
A19: Flower-BOX
B19: 10
C19: =B19*IF($C$13=$A$5,$G$5,IF($C$13=$A$6,$G$6,$G$7))
A20: SMS [Stk.]:
B20: 30
C20: =B20*IF($C$13=$A$5,$H$5,IF($C$13=$A$6,$H$6,$H$7))
A21: Summe inkl. USt.
C21: =SUM(C14:C20)
A22: davon enthaltene USt.
B22: 0.2
C22: =C21*B22/(1+B22)
A23: Summe exkl. USt.
C23: =C21-C22

## Sheet Loesung1 (A1:H23)
A1: Telefonrechnung von Flower
A3: Entgelte pro Minute und inkl. USt.
C3: Freizeit
D3: Geschäftszeit
A4: Gebührenmodelle
B4: Monatliche Grundgebühr
C4: Zu anderen Mobilnetzen
E4: Zum Festnetz
F4: im eigenen Netz
G4: Abfrage der Flower-BOX
H4: SMS
A5: Flower 7
B5: 7
C5: 0.36
D5: 0.36
E5: 0.22
F5: 0.07
G5: 0.22
H5: 0.22
A6: Flower CLASSIC
B6: 18.1
C6: 0.29
D6: 0.36
E6: 0.15
F6: 0.07
G6: 0.15
H6: 0.15
A7: Flower STANDARD
B7: 29
C7: 0.29
D7: 0.29
E7: 0.07
F7: 0.07
G7: 0.07
H7: 0.07
A9: Telefonrechnung vom Monat Januar 2010
B12: Gesprächszeit in Minuten
C12: Kosten
A13: Gebührenmodell:
C13: Flower 7
A14: Grundgebühr:
C14: =VLOOKUP($C$13,$A$5:$H$7,2)
A15: Zu anderen Mobilnetzen-Freizeit:
B15: 147
C15: =VLOOKUP($C$13,$A$5:$H$7,3)*B15
A16: Zu anderen Mobilnetzen-Geschäftszeit:
B16: 95
C16: =VLOOKUP($C$13,$A$5:$H$7,4)*B16
A17: Zum Festnetz:
B17: 289
C17: =VLOOKUP($C$13,$A$5:$H$7,5)*B17
A18: im eigenen Netz:
B18: 345
C18: =VLOOKUP($C$13,$A$5:$H$7,6)*B18
A19: Flower-BOX
B19: 10
C19: =VLOOKUP($C$13,$A$5:$H$7,7)*B19
A20: SMS [Stk.]:
B20: 30
C20: =VLOOKUP($C$13,$A$5:$H$7,8)*B20
A21: Summe
C21: =SUM(C14:C20)
A22: - Umsatzsteuer
B22: 0.2
C22: =C21*B22
A23: Summe exkl. USt.
C23: =SUM(C21:C22)

## Sheet Loesung2 (A1:H23)
A1: Telefonrechnung von Flower
A3: Entgelte pro Minute und inkl. USt.
C3: Freizeit
D3: Geschäftszeit
A4: Gebührenmodelle
B4: Monatliche Grundgebühr
C4: Zu anderen Mobilnetzen
E4: Zum Festnetz
F4: im eigenen Netz
G4: Abfrage der Flower-BOX
H4: SMS
A5: Flower 7
B5: 7
C5: 0.36
D5: 0.36
E5: 0.22
F5: 0.07
G5: 0.22
H5: 0.22
A6: Flower CLASSIC
B6: 18.1
C6: 0.29
D6: 0.36
E6: 0.15
F6: 0.07
G6: 0.15
H6: 0.15
A7: Flower STANDARD
B7: 29
C7: 0.29
D7: 0.29
E7: 0.07
F7: 0.07
G7: 0.07
H7: 0.07
A9: Telefonrechnung vom Monat Januar 2010
B12: Gesprächszeit in Minuten
C12: Kosten
A13: Gebührenmodell:
C13: Flower 7
A14: Grundgebühr:
C14: =VLOOKUP(C13,A5:H7,2)
A15: Zu anderen Mobilnetzen-Freizeit:
B15: 147
C15: =VLOOKUP(C13,A5:H7,3)*B15
A16: Zu anderen Mobilnetzen-Geschäftszeit:
B16: 95
C16: =VLOOKUP(C13,A5:H7,4)*B16
A17: Zum Festnetz:
B17: 289
C17: =VLOOKUP(C13,A5:H7,5)*B17
A18: im eigenen Netz:
B18: 345
C18: =VLOOKUP(C13,A5:H7,6)*B18
A19: Flower-BOX
B19: 10
C19: =VLOOKUP(C13,A5:H7,7)*B19
A20: SMS [Stk.]:
B20: 30
C20: =VLOOKUP(C13,A5:H7,8)*B20
A21: Summe
C21: =SUM(C14:C20)
A22: - Umsatzsteuer
B22: 0.2
C22: =C21*B22
A23: Summe exkl. USt.
C23: =C21+C22

## Sheet Punkte (A1:H23)
A1: C23
C13: 1
C14: 1
C15: 1
C16: 1
C17: 1
C18: 1
C19: 1
C20: 1
C21: 1
C22: 1
C23: 1
