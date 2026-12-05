# United Enterprises App – Rebuild Prompt

Dec 5, 2026 · @Shoaib Hassan Sheikh

## Pehle yeh parhein

**Sab se aasaan tareeqa: code GitHub par hai.** App ka poora code GitHub repository **slrbltd94-commits/united-enterprises** mein hai (folder `src`). Nayi chat mein claude.ai ke Settings → Connectors se GitHub connect karein aur Claude ko yeh likhein:

> Repository slrbltd94-commits/united-enterprises clone karo. App ka source src/app.html hai, Firebase aur Drive wala hissa src/fb/ mein, libraries src/lib/ mein. Online version banane ke liye `python3 src/build.py` (index.html aur sw.js banata hai), desktop version ke liye `python3 src/build_desktop.py` (desktop/United\_Enterprises.html). Neeche wale prompt ke sections 11 aur 12 parh lo, phir jo main kahun woh badlo, test karo aur GitHub par push karo.

Yeh poora prompt sirf tab chahiye jab GitHub ka code bhi na rahe. Aap ka data Firebase mein hai, aur roz ki copy Google Drive ke **United\_Enterprises Backup** folder mein.

Neeche wala poora prompt ("The prompt" se aakhir tak) copy kar ke Claude ki nayi chat mein paste karein. Saath mein dono logo (United Enterprises aur Horeca Hub) ki images bhi attach karein.

- **Asal backup app ki file hai, prompt nahi.** Yeh prompt usi tarah ki app dobara banwa dega, lekin har button aur har chhoti detail bilkul same nahi hogi. App ko bilkul waisa hi rakhne ka tareeqa yeh hai ke **United\_Enterprises.html** aur **United Enterprises.exe** ki copy USB ya Google Drive mein sambhal kar rakhein.
- **Data prompt mein nahi hai.** Aap ka data Backup folder ki files mein hai (United\_Enterprises\_latest\_backup.json aur Full backup Excel). Nayi app banne ke baad Settings → Restore se yahi file dein. Prompt app ko isi format ko parhna sikhata hai.
- Itni bari app ek reply mein nahi banti. Claude ko kahein ke hisson mein banaye (pehle data aur Home, phir Customers, phir baaqi), aur har hisse ke baad test kare.
- Prompt English mein hai taake Claude theek samjhe. Aap Claude se Urdu mein baat karte rahein.

## The prompt

### 1. What to build

Build a complete bookkeeping and business app for my trading company, as ONE self-contained HTML file (HTML + CSS + JavaScript in one file). Build it in stages and test each stage before the next. All labels and buttons in plain English. Money in Pakistani Rupees (PKR), numbers with thousand separators, dates shown as DD/MM/YYYY.

**Company details (used on every PDF):**

- Name: United Enterprises & Co. (trading as Horeca Hub)
- Address: Office # 3, Federal B Area Block 21 Industrial Area, Karachi - Pakistan
- Email: unitedenterprises2026@outlook.com
- Phones: +92 334 9933889, +92 316 2451113, +92 345 8124223 (WhatsApp in invoice footer: +92 334 9933889)
- NTN: I767964-3 · Facebook: facebook.com/horecashub
- Bank: Askari, account title United Enterprises & Co., account no. 00940200000936
- Two logos are attached: United Enterprises (left of every PDF header, app icon, sidebar) and Horeca Hub (right of every PDF header). Embed them in the file as data URIs.
- All company details are editable in Settings.

**Business:** we buy food-service products (frozen fries, cheese, sauces, kulfi, cream, etc.) from vendors and sell them to caterers, clubs, stores and restaurants in Karachi. An item is sold either FROM STOCK (our godown) or DIRECTLY FROM A VENDOR (we order it from the vendor for that invoice; that creates a purchase order and a vendor bill). We also run a distribution business for Yelo Pakistan (kulfi).

### 2. Two versions from the same code

1. **Web version** (Claude artifact): data saved in the artifact's shared database (collection "ledger", one document per data key, each holding {items, part, of}; split large keys into parts under the size limit). PDF/Excel files saved through the artifact download capability.
2. **Desktop version** (offline): the same HTML with all libraries inlined, data in the browser's localStorage (key "ul\_\<key>"). It is opened by a small Windows launcher, "United Enterprises.exe" (written in C, with the company logo as its icon). The launcher starts a tiny web server on 127.0.0.1 port 47831 only and opens the app in Microsoft Edge app mode (--app=http://127.0.0.1:47831/), falling back to Chrome, then the default browser. Server routes: GET / (the HTML), GET /api/ping, GET /api/version, GET /api/latest (the latest backup JSON), POST /api/save?f=NAME (writes a file into the Backup folder next to the exe; names must start with United\_Enterprises and contain only letters, digits, \_ - .; write to a .tmp file then replace), GET /api/browsers (Chrome and Edge profiles found on the PC), GET /api/apps (installed web apps found in the Start menu and Desktop shortcuts, e.g. WhatsApp), GET /api/open (opens a WhatsApp link in the chosen browser profile or installed web app). Security: answer only when the Host header is 127.0.0.1:47831 or localhost:47831, and require header "X-UL: 1" on every /api call except ping and version. If the port is already in use by the same version, just open a new window; if by an older version, end that old process and start. Stop after 12 idle hours. Also provide "Open United Enterprises.bat" (starts the exe) and "Create desktop icon.vbs" (makes a Desktop shortcut with the logo).

Libraries (exact versions): jsPDF 2.5.1, jspdf-autotable 3.8.2, SheetJS xlsx 0.18.5 (reading Excel), ExcelJS 4.4.0 (writing styled Excel). Font: IBM Plex Sans.

### 3. Look and layout

- Dark theme by default with a Light option; accent green; clean cards with thin borders.
- Desktop (1000px and wider): left sidebar with the logo, company name, the signed-in user, a big "+ New entry" button and the menu: Home, Customers, Stock, Items, Vendors, Money, Team, Distribution, each with a simple line icon. Phone (under 1000px): a top bar with a ☰ button and the page name; ☰ slides in a side menu (same items as the desktop sidebar, including Distribution); at the bottom only a round green "+" for new entries.
- Every page: a refresh button in the header, a "back to top" button at the bottom right, search boxes with a Clear button, and a Clear filters button wherever there are filters.
- Popups for forms (one panel), and a full-screen preview for every PDF with buttons Save PDF, Save Excel, WhatsApp, Close.

### 4. Data (keep these exact names, because my backups use them)

All data is one object D with these arrays. Every record has a short random id.

| Key | What it holds | Main fields |
| --- | --- | --- |
| cust | Customers | name, code (FS-0001…), addr, phone, terms (credit days, 0 = cash), limit (credit limit) |
| vend | Vendors | name, code (FV-0001…), addr, phone, terms (days to pay) |
| items | Products | name, unit (KG, Piece, Pack…), prate (purchase rate), min (low-stock alert), ctn (carton name), per (qty in one carton), pk (inner pack name), pkq (qty in one inner pack) |
| lines | Sale lines; lines with the same inv form one invoice | inv (KHI/000 + number, e.g. KHI/0001107), date, cid, terms, po (customer PO), so (sales person), dby (delivered by), dlv (delivery date), item, pk (packing text), src ("S" stock or "V" vendor), vid, qty, cost, rate, disc (per unit), st (sales tax %), rv (revised date) |
| cpay | Customer payments | date, cid, inv, amount, method (Cash / Bank / Old = before books), txn (bank transaction ID), note |
| buy | Stock purchases (into godown) | grp (one purchase order), po (PO/ST-0001), date, vid, ref (vendor ref), item, qty, rate, imp (opening stock), exp (expiry date), free (free stock, no payment), odate |
| onord | Ordered, not received yet | grp, po, date, vid, ref, lines \[{id, item, qty, rate, exp}\] |
| vbill | Vendor bills without a PO, and adjustments | date, vid, amount, note (item), ref, qty, rate |
| vpay | Vendor payments | date, vid, amount, method, txn, ref (the bill it pays), note |
| exp | Expenses and stock given out | date, head (account head), part (particular), party (paid to), inv (invoice it belongs to), amount, method (Cash / Bank / Old / Stock), txn, item + qty + cost (for stock out), biz (distribution tag), ed (edit history) |
| man | Other money: income, capital, owner withdrawal, transfers, other in/out | date, acc (Cash / Bank), kind (Income, Capital in, Withdrawal, Transfer, Other in, Other out), dir (in / out), cap, amount, desc, head, inv, txn, grp (both legs of a transfer), biz |
| ret | Sales and purchase returns | type (s / p), no, date, invoice or bill key, items \[{lid, item, qty, val, cost, rate}\], toStock, note |
| draft | Money entries waiting to be posted | k (which key), items \[the records\], at, link |
| emp | Employees | code (EMP-001), every field of the application form, photo (small JPEG data URI), position, dept, joinDate, salary, allow, commPct, target, aka (other names used in invoices/expenses), status (active / left) |
| payroll | Salary slips | no (SAL-0001), eid, from, to, basic, allow, bonus, comm, ot, absN, absD, adv, oded, net, date, method, txn, xid (its expense) |
| att | Attendance | eid, date, st (P present, A absent, H half day, L paid leave) |
| adv | Staff advances | eid, date, amount, inst (cut per month), method, txn, note, xid |
| quote | Quotations | no (QT-0001), cid, date, valid (days), note, lines \[{item, qty, rate}\], inv (when converted) |
| biz | Distribution businesses | name, vids (linked vendors), kw (product-name keyword, e.g. Yelo), items (extra products) |
| meta | One settings record | seq (next invoice no), seqS, seqQ, seqE, seqP, start (books start date, 2026-08-28), msd (month starts on day 29), oinv (opening investment 1,016,000), eadj (extra expenses for the summary, -9,463.65), co (company details), heads (account heads), cc (cash count), bm (bank match), apin (amend PIN), users, hIgn (ignored checks), closed (closed days) |

Account heads for payments include Delivery, Loading, Fuel, Salary, Commission, Rent and utility, Income tax, Sales tax paid, Samples, Expenses, Owner withdrawal, plus any head the user adds. Money-in heads include Income, Capital.

### 5. Accounting rules

- **Months** run from day 29 to day 28 (setting msd = 29). The first month starts on the books start date. Label months like "Dec-26".
- **Sale amount** per line = qty × (rate − discount) + sales tax. Margin = sale excluding tax − qty × cost. Stock lines use the average cost of the stock; vendor lines use the cost typed in.
- **Stock** = stock purchases (plus opening stock and free stock at zero cost) − stock sales − stock given out ± returns. Average cost = total purchase value ÷ total qty bought.
- **Vendor bills** come from three places: stock purchase orders (buy, grouped by grp, except free stock), invoice lines sold directly from a vendor (one PO per invoice per vendor, labelled PO/\<invoice digits>-1), and vbill records. Vendor payments pay their linked bill first; unlinked payments pay the oldest bills first (FIFO). A bill is due on its date + the vendor's credit days.
- **Invoice due** = date + customer credit days; late after that.
- **Cash and Bank balances** = every posted money movement in that account. Money entries are first saved as drafts ("Waiting to be posted"); only the owner posts them. "Old" method = before the books started; it does not touch cash or bank.
- **Closed months are locked.** Entries dated before the current month cannot be changed unless amending is turned on with the PIN; every amended entry keeps a note of what it was before.
- **Current profit** (Home and Daily summary): opening investment + gross profit of closed months = net investment; then less pending customer balances, less liquid cash (cash + bank + stock value), less accumulated expenses of closed months (plus eadj), add vendor credit, add samples given out. It must equal this month's net profit (this month's gross profit − this month's expenses); show the difference to check, or "0 (matched)". Sales booked today count at once, before payment.

### 6. Screens

**Home (dashboard)**

- Books check card at the top: lists problems with a Go and fix button and, for warnings, an Ignore button that is remembered for good (the ignore key ignores counts in the title, so "5 payments…" and "6 payments…" are the same check). Checks: cash count vs cash book, bank statement vs bank book, negative balances, one invoice number with two customers (exact number match only), overpaid invoices, zero qty or rate, missing or below-cost cost, duplicates, payments to missing invoices, vendors overpaid, duplicate bills, bank entries without transaction ID (grouped), one-sided transfers, money without a head, future dates, negative stock, drafts waiting, low stock, over credit limit, vendor payments due (grouped per vendor), stock expiring within 15 days, profit mismatch with hints. Profit and cash differences offer "Record difference as adjustment" (cash: an Adjustment money entry; profit: an Adjustment expense with method Old so cash is untouched).
- Cards: cash and bank today, customers owe you, you owe vendors, profit to date (since start, this month), stock in hand, next 30 days cash-flow (opens a Cash-flow page with weekly in/out bars and lists, and a PDF), performance for This month / Last month / 3 / 12 months / All time (sales, gross profit, expenses, net profit, orders, customers who ordered), sales by month chart, expenses by head, top-selling items, customers paying on time vs slow, most frequent customers, customers who have not ordered this month.
- **Customers likely to reorder**: from each customer's order history per item (median of the last 3 gaps between orders), show customers whose stock should be running out now. Each item has a tick box (only ticked items go in the message). Buttons: WhatsApp, SMS (if phone saved), Copy, Ignore (Ignore lasts until the app is reopened). Message:

  "Assalam o Alaikum {customer}," blank line, "Based on your reordering history, apka {item1, item2 aur item3} soon khatam hony wala hai." new line "Apka order place kardy? Just reply with the quantity." two blank lines, "– Horeca Hub, United Enterprises & Co."
- Today card (collect from customers, pay to vendors, with Mark paid), pending invoices grouped by customer with Remind and Statement. Bottom buttons: Close the day (checklist: entries posted, cash counted, bank matched, no problems, then opens the report pack), Report pack for boss, Daily summary, Full backup.

**Customers**

- Search (invoice no, customer, item, date) with Clear. Receive-payment form. Totals: customers owe you, unpaid invoices, late count.
- **Customer folders**: one card per customer (sorted A–Z by name; vendor folders too) showing total business, earned (sale − purchase − expenses − income tax cut), this month, last month, expenses, tax cut, due, late/unpaid tag. Tap opens the folder: stat cards (total business, this month, last month, sales, purchase cost, gross profit, expenses on invoices, income tax cut by customer, we earned with %, due), buttons Statement (follows the filter: All = paid and unpaid with status column, Unpaid, Paid with PAID stamp), Remind, Invoice profit report, Edit customer, and the invoices with an All / Unpaid / Paid filter.
- Invoice card: customer, number, date, terms, total, balance, margin, received, expenses and tax cut, net earned, status tag (Paid, Pending, Late Nd), buttons Mark paid, Remind, View invoice, Deliver (or the rider's name), Edit / Amend, View PO, delete.
- **Mark paid / Receive payment**: amount, optional tax deducted by the customer (% or amount, head Income tax) which records the gross payment plus a linked tax expense; Cash or Bank (bank needs a transaction ID).
- **Deliver**: rider (employee list), date, optional delivery charge (becomes a Delivery expense linked to the invoice), and an "out for delivery" WhatsApp to the customer.
- **Quotations**: list with View, Convert to invoice (copies items into a new sale), Edit, delete; PDF with validity date.
- **Invoice profit report** (PDF/Excel, by customer and period): per invoice date, number, customer, sale, purchase, gross profit, expenses, after expenses, tax cut, net earned, %, due, with totals. Expenses count against an invoice when their Invoice # is filled, or when an invoice number like KHI/0001062 is written in their text; an income tax entry naming the customer near a payment date is split across that day's paid invoices.

**New sale (invoice form)**

- Customer (with + add new), address, date, customer PO, sales person and delivered by (lists include employees), payment terms (Cash, 7/10/15/20/30 days), items: Item, From (stock or a vendor), Qty, Packing (filled automatically from the item's carton setting, e.g. "3 CTNs" or "1 CTN (5 Packs)", editable, e.g. "1 KG Bag"), Cost, Rate, Discount, S.T. %. Under each item: "Last sold to this customer: rate on date" and the rate is pre-filled. Received now + Cash/Bank. Warn when stock is short or the credit limit is crossed. Editing an invoice keeps payments linked and marks it revised.

**Stock**

- Search, stock value, items in stock, alerts for low stock and expiring stock (30 days), "Ordered, not received yet" with Stock received.
- Purchased and sold: period and item filters, purchased qty and value, sold qty and value, profit, list of purchases and sales, report. When one item is selected, show its **Item history**: first in, last in, last out, total in/out, in hand, average days in inventory (FIFO), oldest stock in hand, and every IN/OUT with date, balance and how many days it stayed.
- Top sellers (last 30 days, all sales, value and invoices), Stock age (every item in hand, days held, Fast / Slow / New).
- All items: in hand, packing (e.g. 4 CTNs), value, buttons Packing (edit the item's carton and inner pack), Generate PO; open for the item ledger.
- **Stock purchase form**: vendor (or opening stock), vendor ref, date, items with Qty, Rate, optional Expiry date; Pay now / Pay later (creates an order waiting for "Stock received") / Part payment. PO number auto PO/ST-0001.

**Items**: list, add, edit (rename updates all records; merge duplicates), unit, purchase rate, min stock, carton name, qty in one carton, inner pack name and qty.

**Vendors**

- Search, you owe vendors, pending bills, orders not received.
- **Vendor folders**: total purchases, paid, this month, last month, we owe, overdue tag. Folder: stat cards, Pay all, Statement (All / Unpaid / Paid like customers), Payments list (with payment advice and edit), Edit vendor, bills with All / Unpaid / Paid and due-date tags (Due date · N days late).
- Bill card buttons: Mark paid, View bill / PO, Edit (amend if paid), Payment advice. **Payment advice** PDF lists the bills it paid with Qty and Rate (for old bills without qty, find the matching sale line on the same date or use the item's purchase rate). Bills and POs get a PAID or PART PAID stamp.
- Vendor bill form: vendor, date, ref, description, optional Qty and Rate (amount = qty × rate), Pay now / later / part.
- Recent purchases and payments, stock in hand.

**Money**

- Cash and Bank ledgers, Transactions (filters by period, account, head, with Clear), Waiting to be posted (Edit, Post, Post all, delete).
- New entry: Payment (account head, particular, paid to, invoice #, **Business tag** for distribution), Money in (head, received from, business tag), Transfer (cash ↔ bank). Bank needs a transaction ID. After posting a payment, open its receipt / voucher with a PAID stamp.
- **Cash count**: notes 5000, 1000, 500, 100, 50, 20, 10 and cash in apps (Easypaisa, JazzCash…). Each app row has Total in app and Company's share; "Yours" = total − company's is shown and only the company's share counts as cash. Show what the books say the company should have in apps. Compare with the cash book.
- **Bank match**: statement balance vs bank book.

**Team**

- Employees: cards with photo, code, position, mobile, joining date, salary; buttons Edit, Application form, Salary slips, Advance. Employee form = every field of my Employee Application Form (job, personal, contact, emergency contact, 3 education rows, 3 work rows, skills, 2 references, office use) plus salary, allowance, commission %, monthly target, other names, status, and a photo (crop to passport size, JPEG about 300×380).
- Application form PDF (filled or blank) with both logos, a photo box, 8 sections and signature lines for applicant and employer.
- Attendance: date, Present / Absent / Half day / Paid leave per employee, Mark all present, monthly summary and sheet.
- Payroll: month list, per employee Make slip / Salary slip / Edit / delete. Slip form fills itself: basic, allowance, commission (% of own sales), absent days and deduction (basic ÷ 30 per day, half day = 0.5), advance instalment; net pay; option to record the payment as a Salary expense (unticked if salary was already paid as an expense that month). Salary slip PDF with net pay in words (lakh/crore), PAID stamp, employee and employer signatures. Payroll sheet and all slips of a month. Salary history PDF per employee.
- Advances: give advance (becomes a Salary expense "Salary advance"), instalment per month, still to recover.
- KPI: per employee invoices sold, sales, margin, target % bar, deliveries (from Delivered by and from delivery/loading/fuel expenses naming the person, e.g. "Haseeb (KHI/0001062)"), delivered value, delivery expenses, salary paid, commission; KPI report.

**Distribution** (desktop sidebar; Home card on phone)

- Folders per business (e.g. Yelo Pakistan, linked to the vendor Yelo Pakistan; offer a one-tap "Create Yelo Pakistan folder"). Its products = items bought from the linked vendor(s) + items whose name contains the keyword + extra products.
- Folder: period filter, cards for stock bought, paid to vendor (still owe), sold, cost of sold, gross profit, expenses, salary, tax paid, other income, net profit, stock in hand (value and pieces), free stock received. Button "+ Free stock received" (zero-cost stock, no vendor bill). Products sold with date range, "Sold by date" box (Today / Yesterday / This month / Last month / Custom: date, product, qty, amount, total, own report), tagged money entries. Distribution report PDF/Excel.

**Settings**: company details, theme, month start day, books start date, opening investment, amend PIN (Advanced), users with PIN, Gmail and per-user rights (section 12; every entry records who made it), WhatsApp choice, saving choice, backup and restore, data import/export, auto-backup folder (desktop).

### 7. PDF and Excel reports

- **One shared report style** for every PDF: A4 portrait; header with the United Enterprises logo left, company name in navy (#0f2a5c) bold capitals, address, email and phones, Horeca Hub logo right; a gold line (#c9a227) and a navy line under it; the report title large in navy at left and the date or reference at right; two information boxes side by side (e.g. Customer / Statement); a table with a navy header row, light zebra rows and right-aligned numbers; bold total rows; bank details box where money is due; signature lines (Prepared By, Approved / Received By); page numbers. Optional PAID / PART PAID stamp (red rounded rectangle, rotated, with date and method under it).
- **The Excel version of every report** looks the same: logos, title, boxes, a styled table with the same columns, numbers formatted, totals in bold, first column wide. Several reports in one Excel = one sheet each.
- Reports: invoice (with Packing after the item name, e.g. "Fries Crinkle (7 CTNs)"), purchase orders (with packing), vendor bill, payment advice, payment receipt / voucher, customer statement (All / Unpaid / Paid), vendor statement, pending invoices, vendor payables, daily summary (current position, inventory in hand with a Packing column, current profit, profit by month, expenses by head), profit report, sales by sales person, invoice profit report, stock ledger, stock movement, purchased and sold, cash and bank ledgers, transactions, salary slip, payroll sheet, attendance sheet, salary history, KPI, quotation, cash-flow forecast, tax summary (sales tax and income tax cut by customers, for tax certificates), distribution report, sold by date, application form.
- **Report pack for boss** = daily summary + profit this month + sales by sales person + pending invoices + vendor payables + each distribution business, in one PDF and one Excel.
- **Saving files**: on the computer, every PDF and Excel opens a Save As window (folder and name chosen by the user; remembers the last folder per file type). Setting "Save to Downloads" turns this off.

### 8. WhatsApp

- Every report preview has a WhatsApp button: on a phone, share the PDF or Excel file; on a computer, save it and open WhatsApp with a ready message (attach the file). Reminder message lists the customer's pending invoices, days late and the bank details.
- Setting "WhatsApp": WhatsApp Web (web.whatsapp.com/send?phone=&text=, same tab each time) or the WhatsApp app (wa.me). On the desktop version, a "Choose which WhatsApp to open" button lists the installed WhatsApp web apps and every Chrome / Edge profile; the choice is remembered and the launcher opens that one.
- Pakistani numbers: 03xx… becomes 923xx….

### 9. Backup and restore (very important; keep the format)

- **Full backup (Excel)**: a working workbook with sheets Summary (formulas), Invoices, Sales, Customer payments, Customers, Vendors, Stock purchases, Vendor bills, Vendor payments, Items, Stock out, Expenses, Money in, Transfers, Other money entries, Returns, Team (view only), Backup info (record counts of every key), and a hidden sheet "\_backup" holding JSON {app:"united-ledger", v, at, data:{every key}} split into 30,000-character cells. White columns are data, blue "(auto)" columns are formulas. The header row starts with ID.
- **Restore** from that file: read "\_backup" and replace everything, then apply any rows the user changed, deleted or added in the visible sheets (match by ID; new rows have an empty ID). Ask twice before replacing.
- **Desktop auto backup**: on every change (about 1 second later), every 5 minutes, and when the window is hidden or closed, write ONE sync file, Backup/United\_Enterprises\_latest\_backup.json, and the day copies Backup/Daily/United\_Enterprises\_backup\_YYYY-MM-DD.json and Backup/Daily/United\_Enterprises\_Backup\_YYYY-MM-DD.xlsx (launcher route /api/save?f=NAME&d=1 writes into Daily), with no questions (details in section 11). Never write a backup when the app has no data. If the app opens with no data, load United\_Enterprises\_latest\_backup.json automatically. Show "Auto backup on · last saved …" at the top.
- Data import / export of chosen sections and a blank data-entry template.

### 10. How to build and check

1. Build in stages: data layer and save/load; Home; Customers and sales; Stock and Items; Vendors; Money; reports; Team; Distribution; backup and the desktop launcher.
2. After each stage, check the JavaScript for errors and test the main flows in a browser.
3. Finally restore my backup file (I will attach it) and check that the totals, Current profit and the books check match.

### 11. Online version (the main version since 5 Dec 2026)

The same source also builds an online app that works on phone and computer, shares one live database, and keeps working offline.

- **Hosting:** GitHub Pages, public repository slrbltd94-commits/united-enterprises, branch main, root folder. Link: https://slrbltd94-commits.github.io/united-enterprises/. The repository holds only app code: index.html (all libraries inlined), sw.js, manifest.webmanifest, icon-192.png, icon-512.png, src/ (app.html = the source, fb/ = Firebase, Drive and desktop storage code, lib/ = libraries, build.py, build\_desktop.py) and desktop/United\_Enterprises.html. Never put data or backups in it.
- **Firebase project** united-enterprises-27263 (free Spark plan). Web config: apiKey "AIzaSyC7CkTpixeYuL8epr5neyb\_3ibQnF66XcE", authDomain "united-enterprises-27263.firebaseapp.com", projectId "united-enterprises-27263", storageBucket "united-enterprises-27263.firebasestorage.app", messagingSenderId "364667831113", appId "1:364667831113:web:58fa769c23ff8ed738d098". Firebase compat SDK 11.10.0 (app, auth, firestore).
- **Database:** Firestore (asia-south1), collection "recs", one document per record: id "\<key>\_\_\<record id>" (meta = "meta\_\_0"; records without id use grp or a hash), fields k (the data key), o (sort order number, so the arrays keep their order), j (the record as JSON text), t (server timestamp). A deleted record is written as {k, del:true, t}. On start read the device cache first, then listen only to documents with t newer than the newest cached t minus 2 minutes. Offline persistence on (synchronizeTabs). Each save compares the arrays with the last known version and writes only changed records in batches of 450.
- **Login:** Google sign-in popup (redirect if popups are blocked). Firebase Authentication authorized domain: slrbltd94-commits.github.io. Then the app's own user + PIN screen (section 12).
- **Security rules** (admin = slrbltd94@gmail.com; other Gmails come from access/list, which the admin's app writes from the users' Gmail fields):

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    function isAdmin() {
      return request.auth != null && request.auth.token.email == 'slrbltd94@gmail.com';
    }
    function isMember() {
      return request.auth != null && request.auth.token.email_verified == true
        && (isAdmin() || request.auth.token.email.lower() in
            get(/databases/$(database)/documents/access/list).data.emails);
    }
    match /recs/{id} { allow read, write: if isMember(); }
    match /access/list { allow read: if request.auth != null; allow write: if isAdmin(); }
  }
}
```

- **Status line** at the top of every page: "Online · saved", "Uploading…" or "Offline · entries are saved on this device and upload when the internet is back · waiting to upload", the signed-in Gmail, and the Drive backup time.
- **Installable app (PWA):** manifest (standalone, theme #0f1a1c) and a service worker: index.html network-first with cache fallback, other files cache-first. Installs from Chrome/Edge on the PC and "Add to Home screen" on the phone; opens offline after the first sign-in.
- **Google Drive backup** (only for the admin account): Google Identity Services token client, scope drive.file, OAuth Web client ID 364667831113-ucr2panqt5mumk930ndtmjgadi39k428.apps.googleusercontent.com (authorized JavaScript origin https://slrbltd94-commits.github.io; Google Drive API enabled; consent screen In production). Folder My Drive/United\_Enterprises Backup: United\_Enterprises\_latest\_backup.json ({app:"united-ledger", v:2, src:"online", at, data}) about 4 seconds after every change, United\_Enterprises\_Backup\_LATEST.xlsx at most every 10 minutes, and Daily/United\_Enterprises\_backup\_YYYY-MM-DD.json + .xlsx. A "Connect Drive backup" button gives consent once per device; when the 1-hour token ends, the next tap renews it.
- **First run:** an empty database shows "First time here: bring in your data"; Restore accepts the JSON backup file as well as the Full backup Excel.
- **Desktop copy:** desktop/United\_Enterprises.html (same source, local storage) still runs with United Enterprises.exe. Its Backup folder holds only the sync file United\_Enterprises\_latest\_backup.json, and day copies go to Backup/Daily. Two computers sharing that folder merge by record id, using per-record edit times (mt) and deletion marks (tomb) kept in the file. If the file in Backup came from the online app (src:"online"), the desktop app asks once and then replaces its data with it, so work continues where the online app stopped.

### 12. Features added after the first version of this prompt

**Layout**

- Every entry form (New sale, Sample, Stock purchase, Stock out, Sales return, Purchase return, Vendor bill, Quotation) has a "← Back" button left of its title; it asks before leaving and returns to the page it came from.

**Customers and vendors**

- Every invoice and bill card (paid or unpaid) has a tick box; "Select all shown" ticks the cards of the current All / Unpaid / Paid filter. A floating bar shows "N selected · Rs total · due X" with View, Mark paid and Clear. View = statement with items of the selected invoices or bills (one customer or one vendor at a time). Mark paid = one full-balance payment draft per unpaid item with one date, Cash/Bank and Txn. The bar hides when leaving Customers or Vendors. "Waiting to be posted" shows "Out −X · In +Y" beside Post all.
- "Invoice with balance" button on invoices that have a payment: under Total the rows "Less: received DD/MM/YYYY (method · Txn)", "Less: sales return", then "Balance receivable (PKR)" highlighted; Payment status Part paid / Paid; includes payments still waiting to be posted. The normal invoice stays plain.
- "Statement with items" for customers and vendors, following the All / Unpaid / Paid filter: a heading row per invoice or bill (number · date · status), item rows with Qty, Rate, Amount (vendor rows add packing), "Less: sales/purchase return", and a Total row with Received/Paid and Balance; summary boxes, PAID stamp for paid-only, bank details when money is due.
- **Sample (FOC):** a "+" menu entry opening the invoice form in sample mode: any number of items from stock or vendors, rates fixed at 0, no "Received now". Numbers FOC/00001 onward (meta.seqF), lines carry foc:1. The FOC invoice shows in the customer folder with the tag "FOC · sample" and Cost instead of Margin; its PDF title is "FOC INVOICE (SAMPLE)"; it can be viewed, delivered, edited and deleted like an invoice and is left out of the zero-rate check.

**Stock**

- **Damaged stock** (data key dmg: id, date, item, qty, vid, note, st = open / ret / rep / off, done, rno, eid, val). Buttons "Damaged stock" and "Damaged" per item. Damaged stock stays in the stock count; items show "Unsaleable N · Saleable M". A red card lists open damage with Purchase return (allocates to that vendor's stock bills, newest first; if none, at the last purchase rate as a vendor credit, and a return without a bill key counts as a payment towards that vendor's oldest bills), Vendor replaced (stock count unchanged; history shows out and in) and Write off (a "Stock loss" expense at average cost); each can take part of the qty. The daily summary and the stock movement report show unsaleable and saleable qty and value.
- New sales count only saleable stock. When qty is short, ask: OK = take what is in stock and put the rest on a PO line to the item's last vendor at the last purchase rate; Cancel = go back.
- Stock purchase rows have a Packing field (auto from the item's carton setting, editable), kept on the order, on receipt and on the purchase order PDF.
- Items page: a tick box on every item; ticking two or more shows "Merge selected", which asks for the name to keep and renames the item in every record (lines, purchases, orders, returns, expenses, quotations, distribution) and joins the item records. Already merged: the LT fries names into "Noom Noom Fries 12 mm" and the Sweet Corn names into "Sweet Corn".

**Money**

- The Business tag list starts with "United Enterprises & Co." (the main business, saved as no tag).

**Users and rights**

- A user has id, name, role (owner / staff / sales / view / custom), PIN (SHA-256), optional Gmail and optional rights (perms). After Google sign-in the login list shows users with no Gmail or with the signed-in Gmail; then the PIN.
- "Add user" opens the Rights window right away; each user row has a Rights button. The window has a tab per page with an on/off switch per right, and "Start from: Staff / Sales / View only / Everything / Nothing". Turning off a page's "Open" right turns off its other rights; turning on any right turns on that page.
- Rights: General (home, profit, cash, reports, backup); Customers (open, new sale, edit invoices, samples FOC, receive payments, sales returns, quotations, add/edit customers, delete); Vendors (open, stock purchases and POs, stock received, vendor bills, pay vendors, purchase returns, add/edit vendors, delete); Stock (open, stock out, damaged stock, import/export); Items (open, edit); Money (open, entries, post, cash count and bank); Team (open, employees and attendance, payroll and advances); Distribution (open, edit); Settings (open, change).
- Enforced in the menu, the "+" menu, every form (by form), every action button (by action) and on save (by data key); a refused change shows "You do not have the right for this" and reloads so nothing is saved. Without the profit right the books check, profit cards, performance, Earned and Margin are hidden; without the cash right the cash and bank card is hidden. Only the owner manages users and amends closed months.

**WhatsApp**

- On Android, Settings → WhatsApp → "On this phone, open": WhatsApp Business, WhatsApp or Ask every time (opens intent:// with package com.whatsapp.w4b or com.whatsapp). PDF sharing still uses the phone's share list.
