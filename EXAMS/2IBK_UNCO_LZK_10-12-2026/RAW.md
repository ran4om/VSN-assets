# Unternehmensrechnung: Belegverbuchung

## [English]

### 0. Booking documents, profit and liquidity / Belege, Erfolg und Liquidität

#### Documents and booking lines / Belege und Buchungszeilen

[DEFINITION] A booking document (Beleg) proves a business transaction. A booking entry (Buchungssatz) records its accounts and amounts. The debit account is on the left of the slash. The credit account is on the right. Total debits must equal total credits.

| Symbol | Document | Typical use |
|---|---|---|
| ER or E | Incoming invoice (Eingangsrechnung) | Purchase on credit |
| AR or A | Outgoing invoice (Ausgangsrechnung) | Sale on credit |
| B | Bank document (Bankbeleg) | Bank statement, transfer |
| K | Cash document (Kassabeleg) | Cash payment or receipt |
| S | Other document (sonstiger Beleg) | Card receipt, credit note, interest notice |
| U | Transfer document (Umbuchungsbeleg) | Year-end adjustment |
| EB | Opening document (Eröffnungsbeleg) | Opening account balance |

[INFO] The book sometimes writes the debit and credit accounts on separate lines using “an”. Here a slash means the same thing. A plus sign joins accounts on the same side. The amounts beside the accounts make the sides clear. Individual customer and supplier numbers such as 20112 and 33442 are personal accounts.

[TIP] First identify the document. Then ask which accounts change. Write each debit on the left and each credit on the right. Check the totals.

#### Profit and liquidity / Erfolg und Liquidität

[DEFINITION] An effect on profit (Erfolgswirksamkeit) arises when an expense or income changes profit and equity. An effect on liquidity (Liquiditätswirksamkeit) arises when available cash or bank funds change. The two questions are separate.

| Entry | Effect on profit | Effect on liquidity |
|---|---|---|
| Expense on credit, input VAT deductible | Profit falls by the net expense | None yet |
| Income on credit | Profit rises by the net income | None yet |
| Cash purchase of expense, input VAT deductible | Profit falls by the net expense | Cash falls by gross payment |
| Cash purchase without input VAT deduction | Profit falls by the gross expense | Cash falls by gross payment |
| Pay an existing supplier invoice, no discount | None | Bank falls by gross payment |
| Customer pays an existing invoice, no discount | None | Bank rises by gross receipt |
| Buy a fixed asset on credit | None immediately | None yet |
| Transfer between bank and cash | None | Composition changes. Total liquidity stays the same |
| Stock adjustment | Profit rises or falls by adjustment | None |
| Input VAT or output VAT | Never itself an expense or income in these examples | Only the related payment changes liquidity |

[INFO] If an input VAT deduction is not allowed, the tax is part of the expense or asset cost. Thus it can affect profit as part of an expense. It is not posted separately to 2500 Vorsteuer. A purchase of a vehicle is initially an asset, not an immediate operating expense. Later depreciation is outside these examples.

[TIP] Do not confuse profit with a bank movement. A payment with a discount has both a cash movement and a separate net discount effect. Transfers between 2700 Kassa and 2800 Bank change the individual balances but not their combined liquidity.

- **Practice A, credit purchase.** Net 1.000,00; input VAT 200,00; invoice 1.200,00.
  5100 Rohstoffverbrauch (-einsatz) 1.000,00 + 2500 Vorsteuer 200,00 / 3300 Lieferverbindlichkeiten 1.200,00.
  Effect on profit: −1.000,00 expense. Effect on liquidity: 0,00.
- **Practice B, pay the invoice.**
  3300 Lieferverbindlichkeiten 1.200,00 / 2800 Bank 1.200,00.
  Effect on profit: 0,00. Effect on liquidity: bank −1.200,00.
- **Practice C, cash sale of own products.** Net 500,00; output VAT 100,00; gross 600,00.
  2700 Kassa 600,00 / 4100 Fertigerzeugniserlöse 20 % 500,00 + 3500 Umsatzsteuer 100,00.
  Effect on profit: +500,00 income. Effect on liquidity: cash +600,00.

### I. Procurement and sales / Beschaffungs- und Absatzprozess

#### Postings for purchase of miscellaneous materials in account class 5 / Einkäufe verschiedener Materialien in Kontenklasse 5

[DEFINITION] Material expense (Materialaufwand) is recorded in class 5 when materials are purchased under the book's method. Deductible input VAT goes to 2500 Vorsteuer. The gross invoice becomes a supplier liability.

| Material | Expense account | Examples |
|---|---|---|
| Goods for resale | 5000 Handelswareneinsatz 20 % | Furniture bought for resale |
| Raw materials | 5100 Rohstoffverbrauch (-einsatz) | Wood, leather, plastics |
| Purchased components | 5200 Verbrauch von bezogenen Teilen | Soles incorporated into shoes |
| Auxiliary materials | 5300 Hilfsstoffverbrauch | Screws, hardening additives |
| Packaging | 5340 Verpackungsmaterialverbrauch | Cartons and packing paper |
| Operating materials | 5400 Betriebsstoffverbrauch | Materials used in operations |
| Lubricants | 5410 Schmiermittelverbrauch | Lubricants for production equipment |
| Spare parts | 5510 Ersatzteileverbrauch | Machine spare parts |
| Cleaning materials | 5450 Reinigungsmaterialverbrauch | Cleaning agents |

[INFO] The book records purchases directly as expenses during the year. It adjusts the stock account at year-end. Do not book the same purchase to both the stock and expense accounts.

[DIAGRAM SUGGESTION: Supplier → purchase invoice and class 5 expense → production → sale invoice and 4100 income. Show incoming and outgoing freight separately.]

- **Ü 2.14, purchases and sale.** The listed discount is deducted before VAT.
  Plastics: 32.000,00 − 6.400,00 = 25.600,00; VAT 5.120,00; gross 30.720,00.
  5100 Rohstoffverbrauch (-einsatz) 25.600,00 + 2500 Vorsteuer 5.120,00 / 33442 Marian Nowak KG 30.720,00.
  Effect on profit: −25.600,00 expense. Effect on liquidity: 0,00.
  Own products: 3.600,00 − 900,00 = 2.700,00; VAT 540,00; gross 3.240,00.
  20112 Victoria Mayr 3.240,00 / 4100 Fertigerzeugniserlöse 20 % 2.700,00 + 3500 Umsatzsteuer 540,00.
  Effect on profit: +2.700,00 income. Effect on liquidity: 0,00.
  Hardening additives on credit: 5300 Hilfsstoffverbrauch 1.200,00 + 2500 Vorsteuer 240,00 / 33263 Rudolf Eisinger e. U. 1.440,00.
  Effect on profit: −1.200,00 expense. Effect on liquidity: 0,00.
  Spare parts paid by debit card: 5510 Ersatzteileverbrauch 357,00 + 2500 Vorsteuer 71,40 / 3190 Verbindlichkeiten Debitkarten 428,40.
  Effect on profit: −357,00 expense. Effect on liquidity: 0,00 at the card document; the later bank debit changes liquidity.
- **Ü 2.15, leather purchase.** VAT is 24.370,00 × 20 % = 4.874,00. Gross is 29.244,00.
  5100 Rohstoffverbrauch (-einsatz) 24.370,00 + 2500 Vorsteuer 4.874,00 / 33037 Leder-Import KG 29.244,00.
  Effect on profit: −24.370,00 expense. Effect on liquidity: 0,00.
  Payment: 33037 Leder-Import KG 29.244,00 / 2800 Bank 29.244,00.
  Effect on profit: 0,00. Effect on liquidity: bank −29.244,00.

#### Incoming and outgoing freight / Bezugs- und Versandkosten

[DEFINITION] Incoming freight and related acquisition costs (Bezugskosten) arise on purchase. Outgoing freight (Versandkosten) arises when the seller sends goods. Contract terms decide who pays. The buyer's net acquisition cost adds net incoming costs to the net purchase price.

[INFO] For incoming freight the chart provides 5600 Bezugskosten. The book also permits posting freight for goods for resale to 5000 Handelswareneinsatz 20 %. Outgoing freight uses 7300 Ausgangsfrachten 20 %. The book distinguishes 7310 Paketgebühren 20 % and 7311 Paketgebühren 0 %.

- **Ü 1.9, incoming freight.** 235,20 gross ÷ 1,20 = 196,00 net; input VAT 39,20.
  5600 Bezugskosten 196,00 + 2500 Vorsteuer 39,20 / 33115 Schenker & Co AG 235,20.
  Effect on profit: −196,00 expense. Effect on liquidity: 0,00.
  Freight on another delivery: 5600 Bezugskosten 134,00 + 2500 Vorsteuer 26,80 / 33108 Quehenberger GmbH 160,80.
  Effect on profit: −134,00 expense. Effect on liquidity: 0,00.
  The furniture invoice is 17.820,00 gross, or 14.850,00 net. After return of 5.300,00 net, net goods cost is 9.550,00. Add 196,00 incoming freight. Acquisition cost is 9.746,00.
- **Ü 1.10, outgoing shipping.** The first postal receipt is 8,81 at 0 % VAT.
  7311 Paketgebühren 0 % 8,81 / 2700 Kassa 8,81.
  Effect on profit: −8,81 expense. Effect on liquidity: cash −8,81.
  The second postal receipt is 15,91 gross, including 2,65 VAT. Net is 13,26.
  7310 Paketgebühren 20 % 13,26 + 2500 Vorsteuer 2,65 / 2700 Kassa 15,91.
  Effect on profit: −13,26 expense. Effect on liquidity: cash −15,91.
  Freight invoice: 7300 Ausgangsfrachten 20 % 325,00 + 2500 Vorsteuer 65,00 / 33044 Gebrüder Weiss GmbH 390,00.
  Effect on profit: −325,00 expense. Effect on liquidity: 0,00.

[TIP] Incoming freight belongs to the buyer. Outgoing freight belongs to the seller who pays it. Read the invoice before selecting the VAT rate.

#### Late payment charges / Mahnspesen und Verzugszinsen

[DEFINITION] Default interest (Verzugszinsen) and reminder charges (Mahnspesen) arise when an invoice is paid late. The book treats these charges as outside VAT. Record them when charged, not again when paying the increased balance.

- **Ü 1.18, buyer.** The supplier charges 15,00 default interest and 10,00 reminder charges.
  8320 Verzugszinsenaufwand 15,00 + 8321 Mahnspesen 10,00 / 33077 Johann Krammer GmbH 25,00.
  Effect on profit: −25,00 expense. Effect on liquidity: 0,00.
  The 540,00 invoice plus charges is 565,00.
  33077 Johann Krammer GmbH 565,00 / 2800 Bank 565,00.
  Effect on profit: 0,00. Effect on liquidity: bank −565,00.
- **Ü 1.18, seller.** The customer owes 1.420,00 and is charged 20,00 interest.
  20421 Jürgen Rabenberger e. U. 20,00 / 8055 Verzugszinsenerträge 20,00.
  Effect on profit: +20,00 income. Effect on liquidity: 0,00.
  2800 Bank 1.440,00 / 20421 Jürgen Rabenberger e. U. 1.440,00.
  Effect on profit: 0,00. Effect on liquidity: bank +1.440,00.
- **Extra practice, seller reminder.** Charge a customer 10,00 reminder costs.
  2000 Lieferforderungen 10,00 / 4890 Mahnspesenvergütungen 10,00.
  Effect on profit: +10,00 income. Effect on liquidity: 0,00.

### II. Bank statements / Bankbelege und Kontoauszug

#### Cash discounts and debit cards / Skonto und Debitkarten

[DEFINITION] A cash discount (Skonto) reduces an invoice when payment meets the agreed deadline. Calculate the discount on the gross invoice. Split it into net discount and VAT correction. Settle the entire original receivable or payable.

| Step | Supplier invoice | Customer invoice |
|---|---|---|
| Gross discount | Gross invoice × discount rate | Gross invoice × discount rate |
| Net discount at 20 % | Gross discount ÷ 1,20 | Gross discount ÷ 1,20 |
| VAT correction | Gross discount − net discount, credit 2500 | Gross discount − net discount, debit 3500 |
| Net effect | Credit 5880, expense reduction | Debit 4410, revenue reduction |
| Bank | Pay gross invoice less gross discount | Receive gross invoice less gross discount |

[INFO] The book shows payment and discount correction separately. The compound entries below combine those steps. The effect on profit is the net discount, not the VAT correction or gross discount.

[DIAGRAM SUGGESTION: Split a gross invoice into bank payment and gross discount. Split the discount into net amount and VAT correction. Show buyer and seller mirrors.]

- **Ü 1.21, supplier invoice.** Gross 3.120,00; discount 93,60; bank payment 3.026,40. Net discount 78,00; input VAT correction 15,60.
  3300 Lieferverbindlichkeiten 3.120,00 / 2800 Bank 3.026,40 + 5880 Lieferantenskonti auf Wareneinkauf (Materialaufwand) 20 % 78,00 + 2500 Vorsteuer 15,60.
  Effect on profit: +78,00 through lower expense. Effect on liquidity: bank −3.026,40.
  Second invoice: 2.592,00 × 3 % = 77,76 gross discount. Net discount 64,80; VAT correction 12,96; bank payment 2.514,24.
  3300 Lieferverbindlichkeiten 2.592,00 / 2800 Bank 2.514,24 + 5880 Lieferantenskonti auf Wareneinkauf (Materialaufwand) 20 % 64,80 + 2500 Vorsteuer 12,96.
  Effect on profit: +64,80 through lower expense. Effect on liquidity: bank −2.514,24.
- **Ü 1.22, customer invoice.** Gross 2.400,00; discount 72,00; bank receipt 2.328,00. Net discount 60,00; output VAT correction 12,00.
  2800 Bank 2.328,00 + 4410 Kundenskonti 20 % 60,00 + 3500 Umsatzsteuer 12,00 / 2000 Lieferforderungen 2.400,00.
  Effect on profit: −60,00 through lower revenue. Effect on liquidity: bank +2.328,00.
  Second invoice: 4.800,00 × 3 % = 144,00 gross discount. Net 120,00; VAT correction 24,00; bank receipt 4.656,00.
  2800 Bank 4.656,00 + 4410 Kundenskonti 20 % 120,00 + 3500 Umsatzsteuer 24,00 / 2000 Lieferforderungen 4.800,00.
  Effect on profit: −120,00 through lower revenue. Effect on liquidity: bank +4.656,00.
- **Ü 2.14, debit card settlement.** The earlier spare-parts receipt was 428,40 gross. Assume the bank statement now debits that exact amount.
  3190 Verbindlichkeiten Debitkarten 428,40 / 2800 Bank 428,40.
  Effect on profit: 0,00. Effect on liquidity: bank −428,40. The assumption is the timing of the bank debit; the book supplies the purchase amount.

[TIP] If a net discount is already deducted on the original invoice, calculate VAT on the reduced net price. Do not post the same discount again on payment.

#### Bank interest, charges and cash transfers / Bankzinsen, Spesen und Barverkehr

[DEFINITION] A bank statement (Kontoauszug) records movements on the bank account. Bank credit interest is income. Debit interest and bank charges are expenses. For the sole trader example in the book, capital income tax is posted to 9600 Privat, not as a business expense.

[INFO] 2800 Bank is a positive bank balance. The chart also has 3120 Bank for a bank liability. Follow the account used in the exercise and the balance situation. The book's examples use 2800 for the payment lines.

[DIAGRAM SUGGESTION: Annotated bank statement with debit, credit, interest, KESt and bank charge. Connect each line to its account and liquidity direction.]

- **Ü 2.3, bank closing items.** Interest received 12,32; KESt 3,08; charges 64,62 + 173,50 = 238,12.
  2800 Bank 12,32 / 8050 Zinsenerträge aus Bankguthaben 12,32.
  Effect on profit: +12,32 income. Effect on liquidity: bank +12,32.
  9600 Privat 3,08 / 2800 Bank 3,08.
  Effect on profit: 0,00. Effect on liquidity: bank −3,08.
  7790 Spesen des Geldverkehrs 238,12 / 2800 Bank 238,12.
  Effect on profit: −238,12 expense. Effect on liquidity: bank −238,12.
  The other statement shows debit interest 1.516,93 on an overdrawn account. Use the chart's bank liability account.
  8310 Zinsenaufwand für Bankkredite 1.516,93 / 3120 Bank (Bankschuld, Verbindlichkeiten gegenüber Kreditinstituten) 1.516,93.
  Effect on profit: −1.516,93 expense. Effect on liquidity: bank −1.516,93.
- **L 2.1, withdraw 500,00.** The cash document and bank statement may arrive separately. 2870 is the transit account.
  2700 Kassa 500,00 / 2870 Barverkehr mit Banken 500,00.
  Effect on profit: 0,00. Effect on liquidity: cash +500,00; bank not yet posted.
  2870 Barverkehr mit Banken 500,00 / 2800 Bank 500,00.
  Effect on profit: 0,00. Effect on liquidity: bank −500,00. Both entries together: total cash and bank 0,00.
- **L 2.2, deposit 1.500,00.**
  2870 Barverkehr mit Banken 1.500,00 / 2700 Kassa 1.500,00.
  Effect on profit: 0,00. Effect on liquidity: cash −1.500,00; bank not yet posted.
  2800 Bank 1.500,00 / 2870 Barverkehr mit Banken 1.500,00.
  Effect on profit: 0,00. Effect on liquidity: bank +1.500,00. Both entries together: total cash and bank 0,00.

[TIP] 2870 is cleared after both documents are posted. It is a transit account, not physical cash. Do not count the temporary intermediate balance as a second cash inflow or outflow.

#### Tax and chamber levy / Steuern und Kammerumlage

[DEFINITION] VAT payable (USt-Zahllast) is the amount owed to the tax office after offsetting output VAT and deductible input VAT. The chamber levy (Kammerumlage) is a business expense. The bank payment of an already recorded tax liability is not a second expense.

- **Ü 2.15, VAT payment.**
  3520 USt-Zahllast 3.246,00 / 2800 Bank 3.246,00.
  Effect on profit: 0,00. Effect on liquidity: bank −3.246,00.
- **Ü 2.6, fourth-quarter levy and payment.**
  7780 Kammerumlage 420,00 / 3540 Verbindlichkeiten Finanzamt 420,00.
  Effect on profit: −420,00 expense. Effect on liquidity: 0,00.
  3540 Verbindlichkeiten Finanzamt 420,00 / 2800 Bank 420,00.
  Effect on profit: 0,00. Effect on liquidity: bank −420,00.
  First-quarter levy paid directly: 7780 Kammerumlage 312,00 / 2800 Bank 312,00.
  Effect on profit: −312,00 expense. Effect on liquidity: bank −312,00.

[TIP] Distinguish the tax liability from the expense. VAT payable and the payment of a previously accrued levy do not reduce profit again.

### III. Stock accounts – Inventory & Expense Accounts / Vorrats- und Verbrauchskonten

#### Calculating the increase or decrease in stocks, necessary postings and entries in the accounts / Bestandsveränderung berechnen und buchen

[DEFINITION] Inventory (Vorrat) is material or goods still on hand. Physical inventory at year-end provides the closing stock (Endbestand). Closing stock − opening stock = stock change. Positive means an increase. Negative means a decrease.

[DEFINITION] Under the book's expense method, actual consumption = opening stock + net purchases − closing stock. A stock increase reduces expense. A stock decrease adds to expense. No VAT is posted on the internal stock adjustment.

| Pair | Increase in stock | Decrease in stock |
|---|---|---|
| Goods for resale | 1600 Handelswarenvorrat / 5000 Handelswareneinsatz 20 % | 5000 Handelswareneinsatz 20 % / 1600 Handelswarenvorrat |
| Raw materials | 1100 Rohstoffvorrat / 5100 Rohstoffverbrauch (-einsatz) | 5100 Rohstoffverbrauch (-einsatz) / 1100 Rohstoffvorrat |
| Packaging | 1340 Vorrat Verpackungsmaterial / 5340 Verpackungsmaterialverbrauch | 5340 Verpackungsmaterialverbrauch / 1340 Vorrat Verpackungsmaterial |
| Heating oil | 1360 Vorrat Heizöl / 7240 Heizölverbrauch | 7240 Heizölverbrauch / 1360 Vorrat Heizöl |
| Cleaning materials | 1370 Vorrat Reinigungsmaterial / 5450 Reinigungsmaterialverbrauch | 5450 Reinigungsmaterialverbrauch / 1370 Vorrat Reinigungsmaterial |

[INFO] Finished and unfinished products below follow standard Austrian school accounting practice. The supplied book pages do not cover these adjustments.

| Products | Increase in stock | Decrease in stock |
|---|---|---|
| Finished | 1500 Fertige Erzeugnisse / 4500 Bestandsveränderungen | 4500 Bestandsveränderungen / 1500 Fertige Erzeugnisse |
| Unfinished | 1400 Unfertige Erzeugnisse / 4500 Bestandsveränderungen | 4500 Bestandsveränderungen / 1400 Unfertige Erzeugnisse |

[INFO] A credit to 4500 increases profit; a debit reduces profit. No cash, bank or VAT account is involved. The increase reflects production held in stock rather than a sale.

- **L 2.7, packaging.** Opening 1.670,00; closing 2.210,00. Increase = 540,00.
  1340 Vorrat Verpackungsmaterial 540,00 / 5340 Verpackungsmaterialverbrauch 540,00.
  Effect on profit: +540,00 through lower expense. Effect on liquidity: 0,00.
- **L 2.8, raw materials.** Opening 90.000,00; closing 62.000,00. Change = −28.000,00.
  5100 Rohstoffverbrauch (-einsatz) 28.000,00 / 1100 Rohstoffvorrat 28.000,00.
  Effect on profit: −28.000,00 expense. Effect on liquidity: 0,00.
- **Ü 2.12, packaging and heating oil.** Packaging: 1.810,00 − 2.160,00 = −350,00.
  5340 Verpackungsmaterialverbrauch 350,00 / 1340 Vorrat Verpackungsmaterial 350,00.
  Effect on profit: −350,00 expense. Effect on liquidity: 0,00.
  Heating oil: 3.200,00 − 2.590,00 = +610,00.
  1360 Vorrat Heizöl 610,00 / 7240 Heizölverbrauch 610,00.
  Effect on profit: +610,00 through lower expense. Effect on liquidity: 0,00.
- **Made-up practice, goods for resale.** Opening 8.000,00; closing 9.500,00. Increase 1.500,00.
  1600 Handelswarenvorrat 1.500,00 / 5000 Handelswareneinsatz 20 % 1.500,00.
  Effect on profit: +1.500,00 through lower expense. Effect on liquidity: 0,00.
- **Made-up practice, finished products.** Opening 4.000,00; closing 5.000,00. Increase 1.000,00.
  1500 Fertige Erzeugnisse 1.000,00 / 4500 Bestandsveränderungen 1.000,00.
  Effect on profit: +1.000,00. Effect on liquidity: 0,00.
  Unfinished products fall from 3.000,00 to 2.500,00.
  4500 Bestandsveränderungen 500,00 / 1400 Unfertige Erzeugnisse 500,00.
  Effect on profit: −500,00. Effect on liquidity: 0,00.

[TIP] Always subtract opening from closing. For class 5 materials, an increase credits the expense account. For finished and unfinished products use 4500, not a material expense account.

#### Entries and closing of accounts of inventory & expense accounts / Bestands- und Aufwandskonten eröffnen und abschließen

[DEFINITION] An asset account (aktives Bestandskonto) shows a stock at a date. It opens on the debit side and closes to 9850 Schlussbilanzkonto (SBK). An expense account (Aufwandskonto) collects expenses for a period. It normally closes to 9890 Gewinn- und Verlustkonto (GuV).

| Feature | Inventory account | Expense account |
|---|---|---|
| Measures | Value held on a date | Expense during the year |
| Opening | Debit from 9800 Eröffnungsbilanzkonto | No opening balance |
| Increase | Debit | Expense usually debit |
| Decrease or correction | Credit | Reduction of expense on credit |
| Closing | Balance to 9850 Schlussbilanzkonto | Balance to 9890 Gewinn- und Verlustkonto |

[DEFINITION] A trial balance (Summen- und Saldenbilanz) lists each account's debit and credit totals and balances. Total debits equal total credits. Equality checks arithmetic, not whether every account choice is correct.

[DIAGRAM SUGGESTION: T-account for packaging stock. Opening balance and increase on debit, closing balance on credit to SBK. Link the adjustment to the credit of packaging expense.]

- **L 2.7, full English account example.** Opening inventory is 1.670,00. Purchases are 4.200,00 and 1.360,00 net. Closing inventory is 2.210,00.
  Opening: 1340 Vorrat Verpackungsmaterial 1.670,00 / 9800 Eröffnungsbilanzkonto (EBK) 1.670,00.
  Effect on profit: 0,00. Effect on liquidity: 0,00.
  Purchase: 5340 Verpackungsmaterialverbrauch 4.200,00 + 2500 Vorsteuer 840,00 / 33053 Schneider OG 5.040,00.
  Effect on profit: −4.200,00 expense. Effect on liquidity: 0,00.
  Purchase: 5340 Verpackungsmaterialverbrauch 1.360,00 + 2500 Vorsteuer 272,00 / 33114 Tom Junger e. U. 1.632,00.
  Effect on profit: −1.360,00 expense. Effect on liquidity: 0,00.
  Closing adjustment: 1340 Vorrat Verpackungsmaterial 540,00 / 5340 Verpackungsmaterialverbrauch 540,00.
  Effect on profit: +540,00 through lower expense. Effect on liquidity: 0,00.
  Closing inventory: 9850 Schlussbilanzkonto (SBK) 2.210,00 / 1340 Vorrat Verpackungsmaterial 2.210,00.
  Effect on profit: 0,00. Effect on liquidity: 0,00.
  Close expense: 9890 Gewinn- und Verlustkonto (GuV) 5.020,00 / 5340 Verpackungsmaterialverbrauch 5.020,00.
  Effect on profit: 0,00 additional effect. The expense has already affected profit through the purchases and adjustment. Effect on liquidity: 0,00.

| 1340 inventory account: debit | Amount | 1340 inventory account: credit | Amount |
|---|---:|---|---:|
| Opening balance from EBK | 1.670,00 | Closing balance to SBK | 2.210,00 |
| Stock increase | 540,00 | | |
| Total | 2.210,00 | Total | 2.210,00 |

| 5340 expense account: debit | Amount | 5340 expense account: credit | Amount |
|---|---:|---|---:|
| Purchase 1 | 4.200,00 | Stock increase | 540,00 |
| Purchase 2 | 1.360,00 | Expense balance to GuV | 5.020,00 |
| Total | 5.560,00 | Total | 5.560,00 |

[INFO] Before closing, the 1340 debit balance is 2.210,00. The 5340 debit balance is 5.020,00. Check: 1.670,00 + 5.560,00 − 2.210,00 = 5.020,00. A full trial balance includes all accounts, including supplier and VAT accounts. These two tables alone are not a full trial balance.

- **Ü 2.15, raw materials adjustment.** 34.130,00 − 38.750,00 = −4.620,00.
  5100 Rohstoffverbrauch (-einsatz) 4.620,00 / 1100 Rohstoffvorrat 4.620,00.
  Effect on profit: −4.620,00 expense. Effect on liquidity: 0,00.
  Close the stock: 9850 Schlussbilanzkonto (SBK) 34.130,00 / 1100 Rohstoffvorrat 34.130,00.
  Effect on profit: 0,00. Effect on liquidity: 0,00.

[TIP] The closing entry transfers an already calculated balance. Do not count that transfer as a second expense or second income.

### IV. Company cars and trucks / Firmen-Pkw und Firmen-Lkw

#### Input VAT and invoice amounts / Vorsteuerabzug und Rechnungsbeträge

[DEFINITION] Input VAT deduction (Vorsteuerabzug) lets an eligible business record deductible VAT separately as 2500 Vorsteuer. Without the deduction, record the full invoice amount as expense or acquisition cost. This assumes a valid invoice and business use.

| Vehicle | Input VAT treatment in the book |
|---|---|
| Lkw, Kastenwagen, Pritschenwagen, qualifying Kleinbus | Generally deductible |
| Fiskal-Lkw | Deductible where the vehicle qualifies as a tax-recognised truck |
| Ordinary Pkw, Kombi, Motorrad | Generally not deductible |
| Business electric Pkw or electric Kombi | Deduction is possible under the applicable conditions |

[INFO] The supplied pages state that electric cars can qualify. They do not give acquisition-cost thresholds. Do not assume that every vehicle marketed as electric or every van qualifies automatically. Vehicle classification and business use matter.

[DEFINITION] “zuzüglich USt” or “+ USt” means the given amount is net. Add VAT to get gross. “inkl. USt” means the amount is gross. At 20 %, gross = net × 1,20; net = gross ÷ 1,20; VAT = gross − net. At 20 %, VAT is one sixth of gross.

[DIAGRAM SUGGESTION: Vehicle decision tree. Classify truck or passenger car, check electric exception and eligible input VAT, then split net and VAT or post gross.]

[TIP] A gross receipt still contains VAT even where deduction is forbidden. Do not post it separately to 2500 in that case. Registration fees in the book have no VAT and form part of the vehicle's acquisition cost.

#### Fuel, service, purchase and registration / Tanken, Service, Kauf und Anmeldung

[DEFINITION] Vehicle running costs (Kfz-Betriebskosten) include fuel and repairs. The book usually uses 7330 for trucks and 7320 for cars. A vehicle purchase and registration increase the fixed asset account, 0640 or 0630, rather than immediate running expenses.

- **Ü 2.10, truck purchase and registration.** Net 23.550,00; input VAT 4.710,00; gross 28.260,00.
  0640 Lkw 23.550,00 + 2500 Vorsteuer 4.710,00 / 33995 Autohaus Knoll KG 28.260,00.
  Effect on profit: 0,00 immediately. Effect on liquidity: 0,00.
  Partial payment: 33995 Autohaus Knoll KG 15.000,00 / 2800 Bank 15.000,00.
  Effect on profit: 0,00. Effect on liquidity: bank −15.000,00. Remaining liability 13.260,00.
  Registration: 0640 Lkw 193,50 / 2700 Kassa 193,50.
  Effect on profit: 0,00 immediately. Effect on liquidity: cash −193,50.
- **Ü 2.10, electric car service.** Net 231,00; input VAT 46,20; debit-card liability 277,20.
  7320 Pkw- und Kombi-Betriebsaufwand 231,00 + 2500 Vorsteuer 46,20 / 3190 Verbindlichkeiten Debitkarten 277,20.
  Effect on profit: −231,00 expense. Effect on liquidity: 0,00 until the bank debit.
  Truck fuel receipt 50,53 gross: net 42,11; VAT 8,42, rounded to cents.
  7330 Lkw-Betriebsaufwand 42,11 + 2500 Vorsteuer 8,42 / 2700 Kassa 50,53.
  Effect on profit: −42,11 expense. Effect on liquidity: cash −50,53.
- **Ü 2.9, conventional car.** A Kombi costs 22.512,00 including VAT and NoVA. No input VAT is deducted.
  0630 Pkw und Kombis 22.512,00 / 33998 Opel-Huber-Gesellschaft mbH 22.512,00.
  Effect on profit: 0,00 immediately. Effect on liquidity: 0,00.
  Fuel paid in cash: 7320 Pkw- und Kombi-Betriebsaufwand 44,70 / 2700 Kassa 44,70.
  Effect on profit: −44,70 expense. Effect on liquidity: cash −44,70.
  Electric car repair 336,00 gross by credit card: net 280,00; input VAT 56,00.
  7320 Pkw- und Kombi-Betriebsaufwand 280,00 + 2500 Vorsteuer 56,00 / 3180 Verbindlichkeiten Kreditkartenunternehmen 336,00.
  Effect on profit: −280,00 expense. Effect on liquidity: 0,00 until the bank debit.
- **Made-up practice, qualifying electric car purchase and registration.** Assume the full input VAT is deductible. Purchase price 30.000,00 net, VAT 6.000,00, gross 36.000,00, payable later.
  0630 Pkw und Kombis 30.000,00 + 2500 Vorsteuer 6.000,00 / 3300 Lieferverbindlichkeiten 36.000,00.
  Effect on profit: 0,00 immediately. Effect on liquidity: 0,00.
  Registration fee 200,00 paid in cash, no VAT: 0630 Pkw und Kombis 200,00 / 2700 Kassa 200,00.
  Effect on profit: 0,00 immediately. Effect on liquidity: cash −200,00.
- **Extra comparison, same service bill.** Invoice 1.200,00 gross, payable later. Without deduction, conventional car:
  7320 Pkw- und Kombi-Betriebsaufwand 1.200,00 / 3300 Lieferverbindlichkeiten 1.200,00.
  Effect on profit: −1.200,00 expense. Effect on liquidity: 0,00.
  With deduction, eligible electric car:
  7320 Pkw- und Kombi-Betriebsaufwand 1.000,00 + 2500 Vorsteuer 200,00 / 3300 Lieferverbindlichkeiten 1.200,00.
  Effect on profit: −1.000,00 expense. Effect on liquidity: 0,00.

## [Deutsch]

### 0. Booking documents, profit and liquidity / Belege, Erfolg und Liquidität

#### Documents and booking lines / Belege und Buchungszeilen

[DEFINITION] Ein Beleg weist einen Geschäftsfall nach. Ein Buchungssatz nennt Konten und Beträge. Links vom Schrägstrich steht das Sollkonto, rechts das Habenkonto. Die Summe im Soll muss der Summe im Haben entsprechen.

| Zeichen | Belegart | Typischer Fall |
|---|---|---|
| ER oder E | Eingangsrechnung | Einkauf auf Ziel |
| AR oder A | Ausgangsrechnung | Verkauf auf Ziel |
| B | Bankbeleg | Kontoauszug, Überweisung |
| K | Kassabeleg | Barzahlung oder Bareinnahme |
| S | Sonstiger Beleg | Kartenbeleg, Gutschrift, Zinsenmitteilung |
| U | Umbuchungsbeleg | Umbuchung zum Jahresende |
| EB | Eröffnungsbeleg | Anfangsbestand eines Kontos |

[INFO] Das Buch schreibt Soll und Haben manchmal untereinander und verwendet „an“. Hier steht der Schrägstrich für dasselbe. Ein Plus verbindet Konten auf derselben Seite. Die Beträge stehen jeweils beim Konto. Nummern wie 20112 und 33442 bezeichnen persönliche Kunden- und Lieferantenkonten.

[TIP] Lies zuerst den Beleg. Frage, welche Konten sich ändern. Schreibe Soll links und Haben rechts. Prüfe die Summen.

#### Profit and liquidity / Erfolg und Liquidität

[DEFINITION] Erfolgswirksamkeit bedeutet, dass ein Aufwand oder Ertrag den Erfolg und das Eigenkapital verändert. Liquiditätswirksamkeit bedeutet, dass sich verfügbare Kassen- oder Bankmittel ändern. Prüfe beide Fragen getrennt.

| Buchung | Erfolgswirkung | Liquiditätswirkung |
|---|---|---|
| Aufwand auf Ziel, Vorsteuer abziehbar | Erfolg sinkt um den Nettoaufwand | Noch keine |
| Ertrag auf Ziel | Erfolg steigt um den Nettoertrag | Noch keine |
| Bar bezahlter Aufwand mit Vorsteuerabzug | Erfolg sinkt um den Nettobetrag | Kassa sinkt um den Bruttobetrag |
| Bar bezahlter Aufwand ohne Vorsteuerabzug | Erfolg sinkt um den Bruttobetrag | Kassa sinkt um den Bruttobetrag |
| Lieferantenrechnung ohne Skonto bezahlen | Keine | Bank sinkt um die Bruttozahlung |
| Kundenrechnung ohne Skonto erhalten | Keine | Bank steigt um die Bruttozahlung |
| Anlagegut auf Ziel kaufen | Zunächst keine | Noch keine |
| Zwischen Bank und Kassa umbuchen | Keine | Einzelne Mittel ändern sich. Insgesamt keine Änderung |
| Vorrat anpassen | Erfolg steigt oder sinkt um die Differenz | Keine |
| Vorsteuer oder Umsatzsteuer | In diesen Beispielen selbst kein Aufwand oder Ertrag | Erst die zugehörige Zahlung ändert die Liquidität |

[INFO] Ohne Vorsteuerabzug gehört die Steuer zum Aufwand oder zum Anschaffungswert. Als Teil eines Aufwands wirkt sie auf den Erfolg. Sie wird nicht getrennt auf 2500 Vorsteuer gebucht. Der Kauf eines Fahrzeugs ist zunächst ein Vermögenswert. Eine spätere Abschreibung wird hier nicht behandelt.

[TIP] Erfolg und Bankbewegung sind nicht dasselbe. Bei Skonto wirken die Nettoermäßigung auf den Erfolg und die tatsächliche Zahlung auf die Liquidität. Bei einem Transfer zwischen 2700 Kassa und 2800 Bank bleibt die gesamte Liquidität gleich.

- **Übung A, Einkauf auf Ziel.** Netto 1.000,00; Vorsteuer 200,00; Rechnung 1.200,00.
  5100 Rohstoffverbrauch (-einsatz) 1.000,00 + 2500 Vorsteuer 200,00 / 3300 Lieferverbindlichkeiten 1.200,00.
  Erfolgswirksamkeit: −1.000,00 Aufwand. Liquiditätswirksamkeit: 0,00.
- **Übung B, Zahlung der Rechnung.**
  3300 Lieferverbindlichkeiten 1.200,00 / 2800 Bank 1.200,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Bank −1.200,00.
- **Übung C, Barverkauf eigener Erzeugnisse.** Netto 500,00; Umsatzsteuer 100,00; brutto 600,00.
  2700 Kassa 600,00 / 4100 Fertigerzeugniserlöse 20 % 500,00 + 3500 Umsatzsteuer 100,00.
  Erfolgswirksamkeit: +500,00 Ertrag. Liquiditätswirksamkeit: Kassa +600,00.

### I. Procurement and sales / Beschaffungs- und Absatzprozess

#### Postings for purchase of miscellaneous materials in account class 5 / Einkäufe verschiedener Materialien in Kontenklasse 5

[DEFINITION] Materialaufwand wird nach der Methode des Buchs beim Einkauf in Klasse 5 erfasst. Abziehbare Vorsteuer steht auf 2500 Vorsteuer. Der Bruttobetrag der Rechnung wird zur Lieferverbindlichkeit.

| Material | Aufwandskonto | Beispiele |
|---|---|---|
| Handelswaren | 5000 Handelswareneinsatz 20 % | Möbel zum Weiterverkauf |
| Rohstoffe | 5100 Rohstoffverbrauch (-einsatz) | Holz, Leder, Kunststoff |
| Bezogene Teile | 5200 Verbrauch von bezogenen Teilen | Schuhsohlen |
| Hilfsstoffe | 5300 Hilfsstoffverbrauch | Schrauben, Härtezusätze |
| Verpackung | 5340 Verpackungsmaterialverbrauch | Kartons, Packpapier |
| Betriebsstoffe | 5400 Betriebsstoffverbrauch | Materialien für den Betrieb |
| Schmiermittel | 5410 Schmiermittelverbrauch | Schmiermittel für Produktionsanlagen |
| Ersatzteile | 5510 Ersatzteileverbrauch | Maschinenersatzteile |
| Reinigungsmaterial | 5450 Reinigungsmaterialverbrauch | Reinigungsmittel |

[INFO] Das Buch erfasst Einkäufe während des Jahres direkt als Aufwand. Am Jahresende wird der Vorrat angepasst. Buche denselben Einkauf nicht zusätzlich auf das Vorratskonto.

[DIAGRAM SUGGESTION: Lieferant → Eingangsrechnung und Aufwand Klasse 5 → Erzeugung → Ausgangsrechnung und Ertrag 4100. Bezugs- und Versandkosten getrennt darstellen.]

- **Ü 2.14, Einkäufe und Verkauf.** Der Rabatt wird vor der Umsatzsteuer abgezogen.
  Kunststoff: 32.000,00 − 6.400,00 = 25.600,00; USt 5.120,00; brutto 30.720,00.
  5100 Rohstoffverbrauch (-einsatz) 25.600,00 + 2500 Vorsteuer 5.120,00 / 33442 Marian Nowak KG 30.720,00.
  Erfolgswirksamkeit: −25.600,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  Eigene Erzeugnisse: 3.600,00 − 900,00 = 2.700,00; USt 540,00; brutto 3.240,00.
  20112 Victoria Mayr 3.240,00 / 4100 Fertigerzeugniserlöse 20 % 2.700,00 + 3500 Umsatzsteuer 540,00.
  Erfolgswirksamkeit: +2.700,00 Ertrag. Liquiditätswirksamkeit: 0,00.
  Härtezusätze auf Ziel: 5300 Hilfsstoffverbrauch 1.200,00 + 2500 Vorsteuer 240,00 / 33263 Rudolf Eisinger e. U. 1.440,00.
  Erfolgswirksamkeit: −1.200,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  Ersatzteile mit Debitkarte: 5510 Ersatzteileverbrauch 357,00 + 2500 Vorsteuer 71,40 / 3190 Verbindlichkeiten Debitkarten 428,40.
  Erfolgswirksamkeit: −357,00 Aufwand. Liquiditätswirksamkeit: 0,00 beim Kartenbeleg. Erst die Bankabbuchung ändert die Liquidität.
- **Ü 2.15, Ledereinkauf.** USt 24.370,00 × 20 % = 4.874,00. Brutto 29.244,00.
  5100 Rohstoffverbrauch (-einsatz) 24.370,00 + 2500 Vorsteuer 4.874,00 / 33037 Leder-Import KG 29.244,00.
  Erfolgswirksamkeit: −24.370,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  Zahlung: 33037 Leder-Import KG 29.244,00 / 2800 Bank 29.244,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Bank −29.244,00.

#### Incoming and outgoing freight / Bezugs- und Versandkosten

[DEFINITION] Bezugskosten entstehen beim Einkauf. Versandkosten entstehen beim Versand an Kunden. Der Vertrag bestimmt, wer den Transport bezahlt. Der Einstandspreis umfasst den Nettoeinkaufspreis und die Netto-Bezugskosten.

[INFO] Der Kontenplan nennt 5600 Bezugskosten. Das Buch erlaubt bei Handelswaren auch die Buchung auf 5000 Handelswareneinsatz 20 %. Für Ausgangsfrachten dient 7300 Ausgangsfrachten 20 %. Das Buch unterscheidet 7310 Paketgebühren 20 % und 7311 Paketgebühren 0 %.

- **Ü 1.9, Bezugskosten.** 235,20 brutto ÷ 1,20 = 196,00 netto; Vorsteuer 39,20.
  5600 Bezugskosten 196,00 + 2500 Vorsteuer 39,20 / 33115 Schenker & Co AG 235,20.
  Erfolgswirksamkeit: −196,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  Transport einer weiteren Lieferung: 5600 Bezugskosten 134,00 + 2500 Vorsteuer 26,80 / 33108 Quehenberger GmbH 160,80.
  Erfolgswirksamkeit: −134,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  Möbelrechnung 17.820,00 brutto entspricht 14.850,00 netto. Nach Retoure von 5.300,00 netto verbleiben 9.550,00. Dazu kommen 196,00 Bezugskosten. Einstandspreis: 9.746,00.
- **Ü 1.10, Versandkosten.** Erster Postbeleg 8,81 mit 0 % USt.
  7311 Paketgebühren 0 % 8,81 / 2700 Kassa 8,81.
  Erfolgswirksamkeit: −8,81 Aufwand. Liquiditätswirksamkeit: Kassa −8,81.
  Zweiter Postbeleg 15,91 brutto, davon 2,65 USt. Netto 13,26.
  7310 Paketgebühren 20 % 13,26 + 2500 Vorsteuer 2,65 / 2700 Kassa 15,91.
  Erfolgswirksamkeit: −13,26 Aufwand. Liquiditätswirksamkeit: Kassa −15,91.
  Frachtrechnung: 7300 Ausgangsfrachten 20 % 325,00 + 2500 Vorsteuer 65,00 / 33044 Gebrüder Weiss GmbH 390,00.
  Erfolgswirksamkeit: −325,00 Aufwand. Liquiditätswirksamkeit: 0,00.

[TIP] Bezugskosten betreffen den Einkauf. Versandkosten betreffen den Verkauf durch den zahlenden Verkäufer. Den Steuersatz liest du am Beleg ab.

#### Late payment charges / Mahnspesen und Verzugszinsen

[DEFINITION] Verzugszinsen und Mahnspesen können bei verspäteter Zahlung entstehen. Das Buch behandelt diese Beträge ohne Umsatzsteuer. Buche sie bei der Belastung und nicht nochmals bei der Zahlung der erhöhten Schuld.

- **Ü 1.18, Käuferseite.** Der Lieferant verrechnet 15,00 Verzugszinsen und 10,00 Mahnspesen.
  8320 Verzugszinsenaufwand 15,00 + 8321 Mahnspesen 10,00 / 33077 Johann Krammer GmbH 25,00.
  Erfolgswirksamkeit: −25,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  Rechnung 540,00 plus Spesen 25,00 ergibt 565,00.
  33077 Johann Krammer GmbH 565,00 / 2800 Bank 565,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Bank −565,00.
- **Ü 1.18, Verkäuferseite.** Der Kunde schuldet 1.420,00 und wird mit 20,00 Zinsen belastet.
  20421 Jürgen Rabenberger e. U. 20,00 / 8055 Verzugszinsenerträge 20,00.
  Erfolgswirksamkeit: +20,00 Ertrag. Liquiditätswirksamkeit: 0,00.
  2800 Bank 1.440,00 / 20421 Jürgen Rabenberger e. U. 1.440,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Bank +1.440,00.
- **Zusatzübung, Verkäuferseite.** Einem Kunden werden 10,00 Mahnspesen verrechnet.
  2000 Lieferforderungen 10,00 / 4890 Mahnspesenvergütungen 10,00.
  Erfolgswirksamkeit: +10,00 Ertrag. Liquiditätswirksamkeit: 0,00.

### II. Bank statements / Bankbelege und Kontoauszug

#### Cash discounts and debit cards / Skonto und Debitkarten

[DEFINITION] Skonto ist ein Preisabzug bei Zahlung innerhalb der vereinbarten Frist. Berechne ihn vom Bruttorechnungsbetrag. Teile ihn in Nettoskonto und Steuerkorrektur. Die ursprüngliche Forderung oder Schuld wird vollständig ausgeglichen.

| Schritt | Eingangsrechnung | Ausgangsrechnung |
|---|---|---|
| Bruttoskonto | Bruttorechnung × Skontosatz | Bruttorechnung × Skontosatz |
| Nettoskonto bei 20 % | Bruttoskonto ÷ 1,20 | Bruttoskonto ÷ 1,20 |
| Steuerkorrektur | Brutto minus netto, 2500 im Haben | Brutto minus netto, 3500 im Soll |
| Nettowirkung | 5880 im Haben, Aufwand sinkt | 4410 im Soll, Erlös sinkt |
| Bank | Bruttorechnung minus Bruttoskonto zahlen | Bruttorechnung minus Bruttoskonto erhalten |

[INFO] Das Buch zeigt Zahlung und Skontokorrektur getrennt. Die folgenden zusammengesetzten Buchungssätze verbinden beide Schritte. Erfolgswirksam ist der Nettoskonto, nicht die Steuerkorrektur und nicht der Bruttoskonto.

[DIAGRAM SUGGESTION: Bruttorechnung in Bankzahlung und Bruttoskonto teilen. Skonto in Nettobetrag und Steuerkorrektur teilen. Käufer- und Verkäuferseite spiegeln.]

- **Ü 1.21, Lieferantenskonto.** Brutto 3.120,00; Skonto 93,60; Bankzahlung 3.026,40. Nettoskonto 78,00; Vorsteuerkorrektur 15,60.
  3300 Lieferverbindlichkeiten 3.120,00 / 2800 Bank 3.026,40 + 5880 Lieferantenskonti auf Wareneinkauf (Materialaufwand) 20 % 78,00 + 2500 Vorsteuer 15,60.
  Erfolgswirksamkeit: +78,00 durch Aufwandminderung. Liquiditätswirksamkeit: Bank −3.026,40.
  Zweite Rechnung: 2.592,00 × 3 % = 77,76 Bruttoskonto. Netto 64,80; Vorsteuer 12,96; Bankzahlung 2.514,24.
  3300 Lieferverbindlichkeiten 2.592,00 / 2800 Bank 2.514,24 + 5880 Lieferantenskonti auf Wareneinkauf (Materialaufwand) 20 % 64,80 + 2500 Vorsteuer 12,96.
  Erfolgswirksamkeit: +64,80 durch Aufwandminderung. Liquiditätswirksamkeit: Bank −2.514,24.
- **Ü 1.22, Kundenskonto.** Brutto 2.400,00; Skonto 72,00; Bankeingang 2.328,00. Nettoskonto 60,00; USt-Korrektur 12,00.
  2800 Bank 2.328,00 + 4410 Kundenskonti 20 % 60,00 + 3500 Umsatzsteuer 12,00 / 2000 Lieferforderungen 2.400,00.
  Erfolgswirksamkeit: −60,00 durch Erlösminderung. Liquiditätswirksamkeit: Bank +2.328,00.
  Zweite Rechnung: 4.800,00 × 3 % = 144,00 Bruttoskonto. Netto 120,00; USt 24,00; Bankeingang 4.656,00.
  2800 Bank 4.656,00 + 4410 Kundenskonti 20 % 120,00 + 3500 Umsatzsteuer 24,00 / 2000 Lieferforderungen 4.800,00.
  Erfolgswirksamkeit: −120,00 durch Erlösminderung. Liquiditätswirksamkeit: Bank +4.656,00.
- **Ü 2.14, Debitkartenabrechnung.** Der frühere Ersatzteilbeleg beträgt 428,40 brutto. Für diese Zusatzfrage nehmen wir eine Bankabbuchung genau dieses Betrags an.
  3190 Verbindlichkeiten Debitkarten 428,40 / 2800 Bank 428,40.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Bank −428,40. Der Kaufbetrag stammt aus dem Buch. Der Zeitpunkt der Abbuchung ist angenommen.

[TIP] Ist der Nettoskonto schon auf der ursprünglichen Rechnung abgezogen, berechne die USt vom verminderten Nettopreis. Buche den Skonto bei der Zahlung nicht nochmals.

#### Bank interest, charges and cash transfers / Bankzinsen, Spesen und Barverkehr

[DEFINITION] Der Kontoauszug zeigt die Bewegungen auf dem Bankkonto. Habenzinsen sind Ertrag. Sollzinsen und Bankspesen sind Aufwand. Die Kapitalertragsteuer steht im Einzelunternehmerbeispiel des Buchs auf 9600 Privat und ist dort kein betrieblicher Aufwand.

[INFO] 2800 Bank bezeichnet ein Bankguthaben. Der Kontenplan enthält auch 3120 Bank für eine Bankschuld. Beachte das Konto der Aufgabe und den Kontostand. Das Buch verwendet in seinen Zahlungsbeispielen 2800.

[DIAGRAM SUGGESTION: Kontoauszug mit Belastung, Gutschrift, Zinsen, KESt und Bankspesen. Jede Zeile mit Konto und Liquiditätsrichtung verbinden.]

- **Ü 2.3, Bankabschluss.** Habenzinsen 12,32; KESt 3,08; Spesen 64,62 + 173,50 = 238,12.
  2800 Bank 12,32 / 8050 Zinsenerträge aus Bankguthaben 12,32.
  Erfolgswirksamkeit: +12,32 Ertrag. Liquiditätswirksamkeit: Bank +12,32.
  9600 Privat 3,08 / 2800 Bank 3,08.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Bank −3,08.
  7790 Spesen des Geldverkehrs 238,12 / 2800 Bank 238,12.
  Erfolgswirksamkeit: −238,12 Aufwand. Liquiditätswirksamkeit: Bank −238,12.
  Der zweite Auszug zeigt Sollzinsen von 1.516,93 bei einem überzogenen Konto. Hier wird das Bankschuldkonto des Kontenplans verwendet.
  8310 Zinsenaufwand für Bankkredite 1.516,93 / 3120 Bank (Bankschuld, Verbindlichkeiten gegenüber Kreditinstituten) 1.516,93.
  Erfolgswirksamkeit: −1.516,93 Aufwand. Liquiditätswirksamkeit: Bank −1.516,93.
- **L 2.1, 500,00 abheben.** Kassabeleg und Kontoauszug können getrennt eintreffen. 2870 ist das Zwischenkonto.
  2700 Kassa 500,00 / 2870 Barverkehr mit Banken 500,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Kassa +500,00; Bank noch nicht gebucht.
  2870 Barverkehr mit Banken 500,00 / 2800 Bank 500,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Bank −500,00. Beide Buchungen zusammen: Kassa und Bank insgesamt 0,00.
- **L 2.2, 1.500,00 einzahlen.**
  2870 Barverkehr mit Banken 1.500,00 / 2700 Kassa 1.500,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Kassa −1.500,00; Bank noch nicht gebucht.
  2800 Bank 1.500,00 / 2870 Barverkehr mit Banken 1.500,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Bank +1.500,00. Beide Buchungen zusammen: Kassa und Bank insgesamt 0,00.

[TIP] Nach beiden Belegen ist 2870 ausgeglichen. Es ist ein Zwischenkonto und nicht die Kassa. Zähle den vorübergehenden Zwischenstand nicht als zweiten Geldfluss.

#### Tax and chamber levy / Steuern und Kammerumlage

[DEFINITION] Die USt-Zahllast ist die nach Verrechnung von Umsatzsteuer und abzugsfähiger Vorsteuer an das Finanzamt geschuldete Steuer. Die Kammerumlage ist betrieblicher Aufwand. Die Zahlung einer bereits gebuchten Verbindlichkeit ist kein zweiter Aufwand.

- **Ü 2.15, Zahlung der USt-Zahllast.**
  3520 USt-Zahllast 3.246,00 / 2800 Bank 3.246,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Bank −3.246,00.
- **Ü 2.6, Kammerumlage des vierten Quartals und Zahlung.**
  7780 Kammerumlage 420,00 / 3540 Verbindlichkeiten Finanzamt 420,00.
  Erfolgswirksamkeit: −420,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  3540 Verbindlichkeiten Finanzamt 420,00 / 2800 Bank 420,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Bank −420,00.
  Direkt bezahlte Kammerumlage des ersten Quartals: 7780 Kammerumlage 312,00 / 2800 Bank 312,00.
  Erfolgswirksamkeit: −312,00 Aufwand. Liquiditätswirksamkeit: Bank −312,00.

[TIP] Unterscheide Steuerschuld und Aufwand. Die USt-Zahllast und die Zahlung einer bereits gebuchten Kammerumlage vermindern den Erfolg nicht nochmals.

### III. Stock accounts – Inventory & Expense Accounts / Vorrats- und Verbrauchskonten

#### Calculating the increase or decrease in stocks, necessary postings and entries in the accounts / Bestandsveränderung berechnen und buchen

[DEFINITION] Vorräte sind noch vorhandene Materialien oder Waren. Die Inventur liefert den Endbestand. Endbestand − Anfangsbestand = Bestandsveränderung. Ein positives Ergebnis ist eine Vermehrung. Ein negatives Ergebnis ist eine Verminderung.

[DEFINITION] Nach der Aufwandsmethode des Buchs gilt: Verbrauch = Anfangsbestand + Nettozukäufe − Endbestand. Eine Bestandsvermehrung vermindert den Aufwand. Eine Bestandsverminderung erhöht den Aufwand. Auf die interne Bestandsanpassung fällt keine USt an.

| Kontenpaar | Bestandsvermehrung | Bestandsverminderung |
|---|---|---|
| Handelswaren | 1600 Handelswarenvorrat / 5000 Handelswareneinsatz 20 % | 5000 Handelswareneinsatz 20 % / 1600 Handelswarenvorrat |
| Rohstoffe | 1100 Rohstoffvorrat / 5100 Rohstoffverbrauch (-einsatz) | 5100 Rohstoffverbrauch (-einsatz) / 1100 Rohstoffvorrat |
| Verpackung | 1340 Vorrat Verpackungsmaterial / 5340 Verpackungsmaterialverbrauch | 5340 Verpackungsmaterialverbrauch / 1340 Vorrat Verpackungsmaterial |
| Heizöl | 1360 Vorrat Heizöl / 7240 Heizölverbrauch | 7240 Heizölverbrauch / 1360 Vorrat Heizöl |
| Reinigungsmaterial | 1370 Vorrat Reinigungsmaterial / 5450 Reinigungsmaterialverbrauch | 5450 Reinigungsmaterialverbrauch / 1370 Vorrat Reinigungsmaterial |

[INFO] Die folgenden Buchungen zu fertigen und unfertigen Erzeugnissen entsprechen der üblichen österreichischen HAK-Praxis. Die vorliegenden Buchseiten behandeln sie nicht.

| Erzeugnisse | Bestandsvermehrung | Bestandsverminderung |
|---|---|---|
| Fertig | 1500 Fertige Erzeugnisse / 4500 Bestandsveränderungen | 4500 Bestandsveränderungen / 1500 Fertige Erzeugnisse |
| Unfertig | 1400 Unfertige Erzeugnisse / 4500 Bestandsveränderungen | 4500 Bestandsveränderungen / 1400 Unfertige Erzeugnisse |

[INFO] Eine Habenbuchung auf 4500 erhöht den Erfolg. Eine Sollbuchung vermindert ihn. Kassa, Bank und USt sind nicht betroffen. Die Bestandsvermehrung zeigt hergestellte und eingelagerte Produkte, keinen Verkauf.

- **L 2.7, Verpackung.** Anfang 1.670,00; Ende 2.210,00. Vermehrung 540,00.
  1340 Vorrat Verpackungsmaterial 540,00 / 5340 Verpackungsmaterialverbrauch 540,00.
  Erfolgswirksamkeit: +540,00 durch Aufwandminderung. Liquiditätswirksamkeit: 0,00.
- **L 2.8, Rohstoffe.** Anfang 90.000,00; Ende 62.000,00. Veränderung −28.000,00.
  5100 Rohstoffverbrauch (-einsatz) 28.000,00 / 1100 Rohstoffvorrat 28.000,00.
  Erfolgswirksamkeit: −28.000,00 Aufwand. Liquiditätswirksamkeit: 0,00.
- **Ü 2.12, Verpackung und Heizöl.** Verpackung: 1.810,00 − 2.160,00 = −350,00.
  5340 Verpackungsmaterialverbrauch 350,00 / 1340 Vorrat Verpackungsmaterial 350,00.
  Erfolgswirksamkeit: −350,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  Heizöl: 3.200,00 − 2.590,00 = +610,00.
  1360 Vorrat Heizöl 610,00 / 7240 Heizölverbrauch 610,00.
  Erfolgswirksamkeit: +610,00 durch Aufwandminderung. Liquiditätswirksamkeit: 0,00.
- **Erfundenes Beispiel, Handelswaren.** Anfang 8.000,00; Ende 9.500,00. Vermehrung 1.500,00.
  1600 Handelswarenvorrat 1.500,00 / 5000 Handelswareneinsatz 20 % 1.500,00.
  Erfolgswirksamkeit: +1.500,00 durch Aufwandminderung. Liquiditätswirksamkeit: 0,00.
- **Erfundenes Beispiel, fertige Erzeugnisse.** Anfang 4.000,00; Ende 5.000,00. Vermehrung 1.000,00.
  1500 Fertige Erzeugnisse 1.000,00 / 4500 Bestandsveränderungen 1.000,00.
  Erfolgswirksamkeit: +1.000,00. Liquiditätswirksamkeit: 0,00.
  Unfertige Erzeugnisse sinken von 3.000,00 auf 2.500,00.
  4500 Bestandsveränderungen 500,00 / 1400 Unfertige Erzeugnisse 500,00.
  Erfolgswirksamkeit: −500,00. Liquiditätswirksamkeit: 0,00.

[TIP] Rechne immer Endbestand minus Anfangsbestand. Bei Material steht die Vermehrung im Haben des Aufwandskontos. Bei fertigen und unfertigen Erzeugnissen verwende 4500, nicht ein Materialaufwandskonto.

#### Entries and closing of accounts of inventory & expense accounts / Bestands- und Aufwandskonten eröffnen und abschließen

[DEFINITION] Ein aktives Bestandskonto zeigt einen Bestand zu einem Stichtag. Es wird im Soll eröffnet und über 9850 Schlussbilanzkonto (SBK) abgeschlossen. Ein Aufwandskonto sammelt Aufwände einer Periode. Es wird normalerweise über 9890 Gewinn- und Verlustkonto (GuV) abgeschlossen.

| Merkmal | Vorratskonto | Aufwandskonto |
|---|---|---|
| Zeigt | Wert am Stichtag | Aufwand im Geschäftsjahr |
| Eröffnung | Im Soll über 9800 Eröffnungsbilanzkonto | Kein Anfangsbestand |
| Zunahme | Im Soll | Aufwand meist im Soll |
| Abnahme oder Korrektur | Im Haben | Aufwandminderung im Haben |
| Abschluss | Saldo an 9850 Schlussbilanzkonto | Saldo an 9890 Gewinn- und Verlustkonto |

[DEFINITION] Die Summen- und Saldenbilanz zeigt für jedes Konto die Soll- und Habensummen und den Saldo. Die gesamten Sollsummen und Habensummen müssen gleich sein. Diese Gleichheit prüft die Rechnung, nicht die sachliche Richtigkeit jeder Kontenwahl.

[DIAGRAM SUGGESTION: T-Konto für Verpackungsvorrat. Anfangsbestand und Vermehrung im Soll, Endbestand im Haben zum SBK. Verbindung zum Haben des Verbrauchskontos.]

- **L 2.7, vollständiges Kontenbeispiel.** Anfangsbestand 1.670,00. Nettozukäufe 4.200,00 und 1.360,00. Endbestand 2.210,00.
  Eröffnung: 1340 Vorrat Verpackungsmaterial 1.670,00 / 9800 Eröffnungsbilanzkonto (EBK) 1.670,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: 0,00.
  Einkauf: 5340 Verpackungsmaterialverbrauch 4.200,00 + 2500 Vorsteuer 840,00 / 33053 Schneider OG 5.040,00.
  Erfolgswirksamkeit: −4.200,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  Einkauf: 5340 Verpackungsmaterialverbrauch 1.360,00 + 2500 Vorsteuer 272,00 / 33114 Tom Junger e. U. 1.632,00.
  Erfolgswirksamkeit: −1.360,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  Bestandsanpassung: 1340 Vorrat Verpackungsmaterial 540,00 / 5340 Verpackungsmaterialverbrauch 540,00.
  Erfolgswirksamkeit: +540,00 durch Aufwandminderung. Liquiditätswirksamkeit: 0,00.
  Abschluss Vorrat: 9850 Schlussbilanzkonto (SBK) 2.210,00 / 1340 Vorrat Verpackungsmaterial 2.210,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: 0,00.
  Abschluss Aufwand: 9890 Gewinn- und Verlustkonto (GuV) 5.020,00 / 5340 Verpackungsmaterialverbrauch 5.020,00.
  Erfolgswirksamkeit: keine zusätzliche Wirkung. Einkäufe und Anpassung haben den Erfolg bereits beeinflusst. Liquiditätswirksamkeit: 0,00.

| 1340 Vorratskonto Soll | Betrag | 1340 Vorratskonto Haben | Betrag |
|---|---:|---|---:|
| Anfangsbestand vom EBK | 1.670,00 | Endbestand an SBK | 2.210,00 |
| Bestandsvermehrung | 540,00 | | |
| Summe | 2.210,00 | Summe | 2.210,00 |

| 5340 Aufwandskonto Soll | Betrag | 5340 Aufwandskonto Haben | Betrag |
|---|---:|---|---:|
| Einkauf 1 | 4.200,00 | Bestandsvermehrung | 540,00 |
| Einkauf 2 | 1.360,00 | Aufwandssaldo an GuV | 5.020,00 |
| Summe | 5.560,00 | Summe | 5.560,00 |

[INFO] Vor dem Abschluss beträgt der Sollsaldo von 1340 genau 2.210,00. Der Sollsaldo von 5340 beträgt 5.020,00. Probe: 1.670,00 + 5.560,00 − 2.210,00 = 5.020,00. Eine vollständige Summen- und Saldenbilanz enthält alle Konten, auch Lieferanten und Vorsteuer. Die beiden Tabellen allein sind keine vollständige Summen- und Saldenbilanz.

- **Ü 2.15, Rohstoffanpassung.** 34.130,00 − 38.750,00 = −4.620,00.
  5100 Rohstoffverbrauch (-einsatz) 4.620,00 / 1100 Rohstoffvorrat 4.620,00.
  Erfolgswirksamkeit: −4.620,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  Vorrat abschließen: 9850 Schlussbilanzkonto (SBK) 34.130,00 / 1100 Rohstoffvorrat 34.130,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: 0,00.

[TIP] Der Abschluss überträgt einen bereits ermittelten Saldo. Zähle die Übertragung nicht als zweiten Aufwand oder Ertrag.

### IV. Company cars and trucks / Firmen-Pkw und Firmen-Lkw

#### Input VAT and invoice amounts / Vorsteuerabzug und Rechnungsbeträge

[DEFINITION] Der Vorsteuerabzug erlaubt einem berechtigten Unternehmen, abziehbare Umsatzsteuer getrennt auf 2500 Vorsteuer zu buchen. Ohne Vorsteuerabzug gehört der gesamte Rechnungsbetrag zum Aufwand oder Anschaffungswert. Voraussetzung für den Abzug sind unter anderem ein geeigneter Beleg und betriebliche Verwendung.

| Fahrzeug | Behandlung laut Buch |
|---|---|
| Lkw, Kastenwagen, Pritschenwagen, berechtigter Kleinbus | Grundsätzlich Vorsteuerabzug |
| Fiskal-Lkw | Vorsteuerabzug bei steuerlicher Einstufung als berechtigter Lkw |
| Gewöhnlicher Pkw, Kombi, Motorrad | Grundsätzlich kein Vorsteuerabzug |
| Betrieblicher Elektro-Pkw oder Elektro-Kombi | Vorsteuerabzug unter den geltenden Voraussetzungen möglich |

[INFO] Die vorliegenden Buchseiten nennen die Möglichkeit des Vorsteuerabzugs für Elektroautos. Anschaffungskosten-Grenzen nennen sie nicht. Nicht jedes als elektrisch oder als Kastenwagen bezeichnete Fahrzeug ist automatisch berechtigt. Einstufung und betriebliche Nutzung sind wichtig.

[DEFINITION] „Zuzüglich USt“ oder „+ USt“ bedeutet: Der Betrag ist netto. Die USt kommt dazu. „Inkl. USt“ bedeutet: Der Betrag ist brutto. Bei 20 % gilt: Brutto = netto × 1,20; netto = brutto ÷ 1,20; USt = brutto − netto. Die USt ist dann ein Sechstel des Bruttobetrags.

[DIAGRAM SUGGESTION: Entscheidungsbaum Fahrzeug. Lkw oder Pkw zuordnen, Elektro-Ausnahme und Berechtigung prüfen, dann netto und Vorsteuer trennen oder brutto buchen.]

[TIP] Auch ohne Vorsteuerabzug ist im Bruttobeleg Steuer enthalten. Buche sie dann nicht getrennt auf 2500. Die Anmeldegebühr im Buch enthält keine USt und gehört zum Anschaffungswert des Fahrzeugs.

#### Fuel, service, purchase and registration / Tanken, Service, Kauf und Anmeldung

[DEFINITION] Kfz-Betriebskosten umfassen unter anderem Treibstoff und Reparaturen. Das Buch verwendet meist 7330 für Lkw und 7320 für Pkw. Kauf und Anmeldung erhöhen das Anlagekonto 0640 oder 0630. Sie sind nicht sofort Betriebskosten.

- **Ü 2.10, Lkw-Kauf und Anmeldung.** Netto 23.550,00; Vorsteuer 4.710,00; brutto 28.260,00.
  0640 Lkw 23.550,00 + 2500 Vorsteuer 4.710,00 / 33995 Autohaus Knoll KG 28.260,00.
  Erfolgswirksamkeit: zunächst 0,00. Liquiditätswirksamkeit: 0,00.
  Teilzahlung: 33995 Autohaus Knoll KG 15.000,00 / 2800 Bank 15.000,00.
  Erfolgswirksamkeit: 0,00. Liquiditätswirksamkeit: Bank −15.000,00. Restschuld 13.260,00.
  Anmeldung: 0640 Lkw 193,50 / 2700 Kassa 193,50.
  Erfolgswirksamkeit: zunächst 0,00. Liquiditätswirksamkeit: Kassa −193,50.
- **Ü 2.10, Service Elektro-Pkw.** Netto 231,00; Vorsteuer 46,20; Debitkartenschuld 277,20.
  7320 Pkw- und Kombi-Betriebsaufwand 231,00 + 2500 Vorsteuer 46,20 / 3190 Verbindlichkeiten Debitkarten 277,20.
  Erfolgswirksamkeit: −231,00 Aufwand. Liquiditätswirksamkeit: 0,00 bis zur Bankabbuchung.
  Lkw-Tankbeleg 50,53 brutto: netto 42,11; USt 8,42, auf Cent gerundet.
  7330 Lkw-Betriebsaufwand 42,11 + 2500 Vorsteuer 8,42 / 2700 Kassa 50,53.
  Erfolgswirksamkeit: −42,11 Aufwand. Liquiditätswirksamkeit: Kassa −50,53.
- **Ü 2.9, gewöhnlicher Pkw.** Ein Kombi kostet 22.512,00 inklusive USt und NoVA. Es gibt keinen Vorsteuerabzug.
  0630 Pkw und Kombis 22.512,00 / 33998 Opel-Huber-Gesellschaft mbH 22.512,00.
  Erfolgswirksamkeit: zunächst 0,00. Liquiditätswirksamkeit: 0,00.
  Tankfüllung bar: 7320 Pkw- und Kombi-Betriebsaufwand 44,70 / 2700 Kassa 44,70.
  Erfolgswirksamkeit: −44,70 Aufwand. Liquiditätswirksamkeit: Kassa −44,70.
  Reparatur Elektro-Pkw 336,00 brutto mit Kreditkarte: netto 280,00; Vorsteuer 56,00.
  7320 Pkw- und Kombi-Betriebsaufwand 280,00 + 2500 Vorsteuer 56,00 / 3180 Verbindlichkeiten Kreditkartenunternehmen 336,00.
  Erfolgswirksamkeit: −280,00 Aufwand. Liquiditätswirksamkeit: 0,00 bis zur Bankabbuchung.
- **Erfundenes Beispiel, Kauf und Anmeldung eines berechtigten Elektro-Pkw.** Wir nehmen den vollen Vorsteuerabzug an. Kaufpreis 30.000,00 netto, USt 6.000,00, brutto 36.000,00, Zahlung später.
  0630 Pkw und Kombis 30.000,00 + 2500 Vorsteuer 6.000,00 / 3300 Lieferverbindlichkeiten 36.000,00.
  Erfolgswirksamkeit: zunächst 0,00. Liquiditätswirksamkeit: 0,00.
  Anmeldegebühr 200,00 bar, ohne USt: 0630 Pkw und Kombis 200,00 / 2700 Kassa 200,00.
  Erfolgswirksamkeit: zunächst 0,00. Liquiditätswirksamkeit: Kassa −200,00.
- **Zusatzvergleich, gleiche Servicerechnung.** Rechnung 1.200,00 brutto, Zahlung später. Ohne Abzug beim gewöhnlichen Pkw:
  7320 Pkw- und Kombi-Betriebsaufwand 1.200,00 / 3300 Lieferverbindlichkeiten 1.200,00.
  Erfolgswirksamkeit: −1.200,00 Aufwand. Liquiditätswirksamkeit: 0,00.
  Mit Abzug beim berechtigten Elektro-Pkw:
  7320 Pkw- und Kombi-Betriebsaufwand 1.000,00 + 2500 Vorsteuer 200,00 / 3300 Lieferverbindlichkeiten 1.200,00.
  Erfolgswirksamkeit: −1.000,00 Aufwand. Liquiditätswirksamkeit: 0,00.
