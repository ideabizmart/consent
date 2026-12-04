# Consent v2 leaflet: design brief and prompt (ISO B5, cover + 9 pages)

Give this file to a designer, or paste section 1 into a design tool and then the page
specs. The copy is final: use it as written.

The same content is on https://consent.ideamart.io (`index.html`). Pages 1 to 3 are
`#why`, `#how` and `#consent`, page 4 is `#forms` and page 5 is `#uses`. Pages 6 and 7
are `#results` (page 7 is its "Live on the big screen" part, `#live`). Page 8 is
`#portal`, page 9 is `#start` and `#contact`, and the optional FAQ page is `#faq`. If
you change a line here, change it on the page too.

---

## 1. Short prompt (for an AI design tool)

> Design a 10-page ISO B5 portrait leaflet (176 × 250 mm, 3 mm bleed): a cover and nine
> inner pages for "Consent v2", the new Web Widget from IdeaBiz and IdeaMart (Dialog
> Axiata, Sri Lanka). Concept: the customer journey drawn as a metro line, an indigo
> line with white stations ringed in teal: Detect, Verify, Collect, Agree, Pay, Result.
> The cover shows the whole line coming out of a phone and ending at a QR code with the
> address consent.ideamart.io. Inner pages: why Consent v2 (big numbers), how it works,
> the features by station, forms and pre-filled links, use cases, results in the
> portal, live results on a big screen, the management portal, and getting started
> with contact details. Palette: deep indigo-to-teal gradients (#312E81, #4338CA,
> #0F766E), ink #0B1733 for text, soft indigo #EEF2FF panels, white space, rounded
> cards, a clean sans serif (Inter). Graphic pages (cover, 2, 5, 7) alternate with
> detail pages (1, 3, 6, 8); page 4 mixes both and page 9 closes with a contact panel.
> Use the exact copy given, keep the marked screenshot frames as phone, laptop and TV
> mock-ups, and put the IdeaBiz and IdeaMart logos on the cover and the last page.
> Modern, confident and uncluttered. Use illustration and real product screenshots,
> not stock photos.

---

## 2. Format

| Item | Value |
|---|---|
| Size | ISO B5 portrait, 176 × 250 mm; 182 × 256 mm with 3 mm bleed |
| Safe area | 12 mm from the trim on every side; 15 mm on the spine side if bound |
| Pages | Cover + 9 inner pages = 10. A stapled booklet needs a multiple of 4 pages: add the optional FAQ page and the back cover (section 4) to make 12, or print loose or folded sheets |
| Images | 300 dpi at placed size; screenshots as in section 5 |
| Colour | CMYK for print. Convert the RGB brand colours below with the printer's profile |
| Type | Inter (or the brand sans serif). Headlines 28–40 pt, body 9.5–10.5 pt, captions 8 pt. For Sinhala or Tamil editions: Noto Sans Sinhala / Noto Sans Tamil |
| Logos | IdeaBiz `https://static.ideamart.io/static/ideabiz/ideabiz-transparent-1.png`, IdeaMart `https://static.ideamart.io/static/ideamart/ideamart-transparent.png`. White versions on dark backgrounds. Ask for vector files for print |
| QR codes | Cover and back: `https://consent.ideamart.io/`. Page 9: `https://consent.ideamart.io/#demo`. At least 22 × 22 mm, dark on white, with a quiet zone of 4 modules |

---

## 3. Look and feel

- **Colours:** ink `#0B1733` (text), indigo `#4338CA` and `#6366F1` (brand), teal `#0D9488` (accent and stations), soft indigo `#EEF2FF` (panels), light grey `#F6F8FC` (alternate panels), white. Big moments use the gradient `#312E81 → #4338CA → #0F766E`.
- **The journey line:** one indigo line, about 1.5 mm thick, with white stations ringed in teal. Stations: **Detect · Verify · Collect · Agree · Pay · Result**. It starts on the cover and runs through every page:
  - every inner page has a small version of the line in its header, with that page's station highlighted (page 4: Collect; pages 6 and 7: Result);
  - page 3 runs it down the left edge, with the features at each station;
  - page 5 shows each use case as its own route that stops only where it needs to;
  - page 7 runs it from a phone into the big screen, with a pulse at Result;
  - page 8 shows it as a plan on the laptop screen, the way the operator builds it;
  - it ends on page 9 at a ✓ station, "You're live", next to the contact QR.
- **Cards and space:** rounded cards (4 mm radius), soft shadows, generous white space. Keep text in short blocks.
- **Page rhythm:** graphic pages (cover, 2, 5, 7) alternate with detail pages (1, 3, 6, 8). Page 4 has a graphic grid over a detail half, and page 9 is the call to action.
- **Footer on inner pages:** `consent.ideamart.io` on the left, page number on the right, 8 pt, muted.

---

## 4. Pages

### Cover (graphic)

Layout: full-bleed gradient. Logos top left. Headline and sub on the left half. A phone on the right with the journey line coming out of its screen, through the six stations, curving down to the QR code bottom right. `consent.ideamart.io` in large type along the bottom.

- Eyebrow: **CONSENT V2 · THE NEW WEB WIDGET**
- Headline: **One link. The whole customer journey.**
- Sub: Detect the number, get the customer's yes and get paid, on the Dialog network. Configured, not coded.
- Station labels on the line: Detect · Verify · Collect · Agree · Pay · Result
- By the QR: **Scan to see it** · consent.ideamart.io
- **[SCREENSHOT 1]** `consent-phone.png` in the phone

### Page 1: Why Consent v2 (detail)

Layout: headline and intro at the top; three large numbers in a row; below them three cards joined by the line, the third one lit up with the gradient.

- Eyebrow: **WHY CONSENT V2**
- Headline: **The new Web Widget, built on IdeaBiz and IdeaMart.**
- Intro: IdeaBiz and IdeaMart are Dialog's partner and developer platforms. Consent v2 is the new version of the Web Widget: it does what the Web Widget does, and runs the rest of the customer journey too.
- Numbers:
  - **~500 TPS** · IDEABIZ: transactions per second, continuously, from JustPay, Meta and other vendors that reach Dialog's telco APIs through IdeaBiz.
  - **30,000+** · IDEAMART: developers building apps on IdeaMart.
  - **< 1 s** · MSISDN DETECT: usually all it takes to recognise a customer on mobile data, with no typing and no SMS.
- Cards, joined by the line:
  - TODAY · **Web Widget**: Subscribe, verify and charge, in a simple set of screens, on header enrichment.
  - TODAY · **MSISDN Detect API**: Number detection only. The Web Widget uses it to find the number too.
  - NEW · **Consent v2**: The new Web Widget. Everything above, plus forms, payments, your own branding and languages, results wherever you want them, live results and a self-service portal.
- Footnote: Using the Web Widget today? Consent v2 covers everything it does. Talk to us about moving.

### Page 2: How it works (graphic)

Layout: headline on top; the line runs across the middle with three big numbered stops; four phones stand on the line below them; three small callouts at the bottom.

- Eyebrow: **HOW IT WORKS**
- Headline: **One link in. A confirmed result out.**
- Steps:
  - **01 Send:** Point an ad, SMS, QR code or button at `consent.ideamart.io/v2/offer/your-journey`. Add your own reference to track the campaign.
  - **02 Run:** We run the steps your journey is set up for: number detection, PIN, forms, consent, subscription or charge, payment. Steps you don't need are skipped.
  - **03 Confirm:** The customer returns to your site. We send you a notification, and your server confirms the result with the lookup API.
- Phones on the line, labelled: Number · Form · Consent · Result
  - **[SCREENSHOT 2]** `journey-number.png` · **[SCREENSHOT 3]** `journey-form.png` · **[SCREENSHOT 1]** `consent-phone.png` · **[SCREENSHOT 4]** `journey-result.png`
- Callouts:
  - On mobile data: the number is found, with no typing.
  - On Wi-Fi or a computer: a PIN, or a QR code to carry on on the phone.
  - For your systems: native or TM Forum format.

### Page 3: What's in a journey (detail)

Layout: the line runs down the left edge. Each station has its features beside it. A band at the bottom holds the two groups that apply all along the line.

- Eyebrow: **WHAT'S IN A JOURNEY**
- Headline: **Everything a journey needs. Configured, not coded.**
- **Detect and Verify:** number detection on mobile data · PIN by SMS or WhatsApp · Google, Microsoft or your own sign-in · contact details without a PIN · the number pre-filled by MSISDN Detect
- **Collect:** forms over several pages, shown by rules · form codes: open the journey at any form with `?form=CODE` · photos, PDFs, camera and QR / barcode scans · location · optional AI checks of files
- **Agree:** consent you can prove: a tick, your wording and trackable terms links
- **Pay:** IdeaMart and IdeaBiz subscriptions, packs and pack codes · one-time charges within the amounts you set · mobile bill, bank payment gateways and LankaQR
- **Result:** callback to your API, native or TMF · Google Sheets, Excel on OneDrive, Dropbox CSV · email or SMS to your team · a thank-you email or SMS to the customer · your choice of buttons on the result page
- Band, **All along the line**:
  - **Protect:** captcha · country and region limits · PIN limits per number and per IP address · bot and fraud checks
  - **Look and feel:** your themes, banners and logo · Sinhala, Tamil, English and more · share preview and SEO text · open and close times
- Closing line: **Your side: one link, and one API call to confirm the result.**
- Small pointer under the Collect and Result stations: *Forms in detail: page 4 · Results: pages 6 and 7*

### Page 4: Forms and pre-filled links (graphic + detail)

Layout: the top half is a 4 × 2 grid of field-type tiles, each with an icon drawn in the line style (text cursor, list, camera, QR, map pin, link, pen, microphone), then a soft-indigo band with the "every field" line and four short ticks. The bottom half is a laptop showing the share screen of a pre-filled link, overlapping a phone that shows the form "filled in for you", with the six pre-filled points beside them. A dashed line runs from the QR on the laptop screen to the phone.

- Eyebrow: **FORMS AND PRE-FILLED LINKS**
- Headline: **Ask for anything. Fill in what you already know.**
- Intro: Build forms in the portal from 19 field types, over one page or several. Send pre-filled links so customers only check and confirm.
- Field-type tiles:
  - **Text and numbers:** Text · Long text · Email · Phone number · Number · Date · Website. With pattern checks and length and number limits.
  - **Choices:** Dropdown · Single choice · Checkboxes · Multi-select. Options you type in, or loaded from your own API.
  - **Photos, PDFs and camera:** Photo upload · PDF upload · Live camera. Checked on our servers and stored encrypted. Capture guides frame the shot, and an optional AI check compares it with your rule and reads details into other fields.
  - **QR codes and barcodes:** QR · Data Matrix · PDF417 · Aztec · EAN · UPC · Code 128 and more. Scanned with the phone camera.
  - **Location:** Map and address search. Or only the device's own position.
  - **Open a link:** Terms and conditions. Make it required and the customer must open it before they can go on.
  - **Signature:** Signature pad. Signed with a finger or a mouse and stored encrypted. Let the customer sign on a computer or a phone, on the computer only, or on the phone only.
  - **Voice:** Voice recording. Recorded in the browser, up to 5 minutes. Keep only the recording, or let the browser or the AI write the text for the customer to check.
- Band: **Every field** can be required or optional, with help text, a default value and labels in each language. It can sit on a form page or on the consent, number or payment step; photos, PDFs and camera shots go on a form page or the consent step.
- Ticks:
  - **Several pages, like a wizard.** Customers move with Continue and Back.
  - **Show rules.** Show a page only when earlier answers match, for example only to business customers.
  - **Form codes.** Start the journey at any form with `?form=CODE`, or keep a form apart for its own campaign.
  - **Try it first.** Run a sample file through the same checks a customer's upload gets.
- Sub-heading **Pre-filled links**, with these points:
  - **One or thousands.** One link, a typed list, an Excel or CSV upload, or up to 1,000 per API call.
  - **Short and safe.** A short code and address (`consent.ideamart.io/s/CODE`), an 8-digit access code and a QR. The answers stay on our side, and customers can also type the code.
  - **Your rules.** Lock answers, limit uses, set an expiry, tie the 8-digit code to one number, or preselect a subscription, add-ons or a pack.
  - **The customer confirms.** They check and tick "I have checked these details". Photos, documents and links are always left to them.
  - **Share it your way.** WhatsApp, SMS, email, a list with QR images, or a full-screen QR.
  - **Track every link.** New, opened, completed, used up, expired or disabled.
- **[SCREENSHOT 6]** `prefill-share.png` on the laptop · **[SCREENSHOT 5]** `journey-prefilled.png` on the phone

### Page 5: Use cases (graphic)

Layout: five tiles (2 + 2 + 1, or a 3 × 2 grid with the strip as the sixth). Each tile has a mini route of the line showing only the stations it uses, a small scene, a title, the route in monospace and two lines of text.

- Eyebrow: **USE CASES**
- Headline: **Made for real campaigns.**
- Intro: One journey per campaign, each with its own link, QR, look and questions.
- Tiles:
  1. **Subscribe from an ad** · `Ad → number detected → consent → subscribed`. The customer taps your ad on mobile data, sees your offer in your colours, ticks to agree and is subscribed. No number to type, no PIN. *Scene: a social-media ad on a phone.*
  2. **Register at an event** · `Poster QR → form → thank-you SMS → live screen`. Put the journey QR on a poster or stand. It opens and closes at the times you set, MSISDN Detect fills in the number, and the answers show up on the big screen. *Scene: a poster with a QR beside a TV.*
  3. **Pay for a purchase** · `Offer → consent → mobile bill, bank or LankaQR → receipt`. One-time charges stay within the amounts you set for the app, and every bank payment is confirmed server to server. **[SCREENSHOT 7]** `journey-payment.png`, small phone.
  4. **Onboard with documents** · `Number → photos and documents → AI check → result`. Collect an ID photo, a PDF or a scanned code over several form pages, with an optional AI check of each file. *Scene: a phone camera framing an ID card.*
  5. **Polls and feedback** · `QR → a few questions → live charts`. Ask a room, a store or a webinar. Results update every few seconds, as bars, a pie or a word cloud. *Scene: a bar chart rising.*
- Strip, **One app, many links:** `?form=CODE` · pre-filled links with their own QR · several journeys on one app.

### Page 6: Results in the portal (detail, screenshot-led)

Layout: a laptop across the top half showing the Summary tab, with a phone overlapping its right corner showing the Individual cards. The three modes as tabs under them, then four ticks in two columns.

- Eyebrow: **RESULTS & LIVE VIEW**
- Headline: **Every response, the moment it arrives.**
- Intro: Each journey has its own results in the portal, for one form or all of them, on a phone, a laptop, a TV or a projector.
- **[SCREENSHOT 8]** `results-summary.png` on the laptop · **[SCREENSHOT 9]** `results-phone.png` on the phone
- Modes:
  - **Individual:** Every response, newest first. Cards on a phone, a table on a computer; open one for all its answers and the full journey report.
  - **Summary:** A card per question with its answer count and a chart you can switch.
  - **Live:** A presenter screen with the response count, the charts and the QR to answer.
- Ticks:
  - **At a glance.** Responses, finished journeys, completion and the last answer, at the top.
  - **Filters.** One form or all of them, the questions you choose, finished journeys only.
  - **Private by default.** Names, emails and phone numbers stay hidden unless you choose to show them, and showing them is logged.
  - **Saved views** for each form or the whole journey, with the live screen settings.

### Page 7: Live on the big screen (graphic, screenshot-led)

Layout: a TV or projector across the top two thirds showing the presenter screen. A hand holds a phone in front of it, answering the form. The journey line runs from the phone's screen into the TV and ends at the Result station with a pulse, next to a "+1" badge by the counter. Below, the four ticks on the left and the field-type table on the right.

- Eyebrow: **REAL-TIME FORM VISUALISATION**
- Headline: **Live on the big screen.**
- Intro: Put the journey's QR on a poster, a slide or a stand. As people answer on their phones, the counter and the charts move on the screen.
- **[SCREENSHOT 10]** `results-live.png` on the TV · **[SCREENSHOT 3]** `journey-form.png` on the phone · optional small inset **[SCREENSHOT 11]** `results-one.png`
- Ticks:
  - **All questions, or one at a time.** Move with the arrow keys, or let it advance every 5 to 60 seconds.
  - **Made for the room.** A dark or light background, type that scales to the screen, and controls that fade away.
  - **Always current.** It updates every 2 to 60 seconds and shows how many new answers came in.
  - **The right QR.** Pick a form that has a code and the QR on screen opens that form. If the journey is switched off, it says "Not open yet".
- Table, **How each field type is shown**:

  | Field type | Shown as |
  |---|---|
  | Dropdown, single choice, checkboxes, multi-select | Bars or a pie |
  | Number | Bars or a pie, with the average |
  | Text, long text, website, date, QR or barcode | The latest answers or a word cloud |
  | Photo, PDF, camera, opened link | A count |
  | Names, emails, phone numbers, IDs, addresses, locations | Hidden unless you show them |

### Page 8: Management portal (detail)

Layout: a laptop top left showing the app page, with the journey line drawn as a plan on its screen. Two smaller screens (the wizard and branding) overlap it on the right. The four groups run as columns across the bottom half, each headed by a small icon.

- Eyebrow: **MANAGEMENT PORTAL**
- Headline: **Build, launch and run every journey yourself.**
- Intro: Sign in with your IdeaBiz account. Each journey has its own page with its link, QR and status, and the setup wizard checks everything before it goes live.
- **[SCREENSHOT 12]** `portal-app.png` on the laptop · **[SCREENSHOT 13]** `portal-wizard.png` and **[SCREENSHOT 14]** `portal-branding.png` on the smaller screens
- **Build**
  - A setup wizard with go-live checks and a map of what the customer sees
  - Forms, field types, show rules and form codes
  - Branding and themes with a live preview
  - Wording, languages and the share preview
- **Share**
  - The journey link and QR, ready to copy or download
  - An Integrations page with every link, the return URL and the API format, native or TMF
  - Pre-filled links in bulk, with QR codes
  - Several journeys on one app
- **Run**
  - Launch and pause, with open and close times
  - A live connection test
  - Results and live view
  - Reports: every journey with its full report, PIN attempts, subscriptions and payments
- **Team and control**
  - Share an app with your team
  - Admins approve payments, sign-in providers, branding and message senders before customers see them
  - Opening a journey report, or showing personal details in results, is logged
  - A printable summary of every setting, and a built-in guide

### Page 9: Get started (call to action)

Layout: the six steps drawn as six stations on the line, running across the top half and ending at the ✓ station "You're live". Below, a gradient contact panel with the logos and the QR.

- Eyebrow: **GET STARTED**
- Headline: **From sign-up to live.**
- Steps:
  1. Sign up at IdeaBiz and create your app.
  2. Subscribe to Consent v2 and the lookup API.
  3. Generate your API keys.
  4. Get an access token.
  5. Set up your journey in the portal.
  6. Test it, then launch.
- Contact panel:
  - **consent.ideamart.io**
  - support@ideabiz.lk · +94 767 222 161
  - Monday to Friday, 8:30 AM – 5:00 PM (Sri Lanka)
  - docs.ideabiz.lk
  - QR `https://consent.ideamart.io/#demo` · **Scan for the demo**
- Small print: © Dialog Axiata PLC. IdeaBiz is the digital enablement API platform by Dialog Axiata PLC.

### Optional page 10: Questions we hear (detail, only for the 12-page booklet)

Layout: two columns of question cards, with the line running down the gutter.

- Eyebrow: **FAQ**
- Headline: **Questions we hear.**
- **Does number detection work on Wi-Fi?** Network detection needs mobile data. On Wi-Fi the customer types their number and confirms it with an OTP, or is recognised by a return-visit method if your app has one switched on.
- **Do I get the customer's raw phone number?** Not by default. You get a token for the number that is specific to your app. The raw number is only returned where your agreement allows it.
- **Should I trust the redirect back to my site?** Use it to show the customer the right page, but confirm the result from your backend with the lookup or status API before you deliver anything. Notifications can arrive more than once, so handle repeats.
- **Can I run several campaigns on one app?** Yes. Each journey has its own link, look, fields, packs and return URL, under the same app.
- **Native or TMF format?** Native is flatter and carries everything. TMF suits stacks that already use TM Forum APIs. You can register both while you migrate.
- **I use the Web Widget today. What changes?** Consent v2 is the new version of the Web Widget. It covers subscribe, verify and charge, and adds forms, payments, your branding, results where you want them and a self-service portal. Talk to us about moving your journeys.
- **Can I show the answers live at an event?** Yes. Results & live view in the portal shows the response count, a chart per question and the journey QR, and updates every few seconds. Present it full screen on a TV or projector. Names, emails and phone numbers stay hidden unless you choose to show them.

### Back cover (only for the 12-page booklet)

Gradient like the cover, logos centred, **Your next customer is one tap away.**, `consent.ideamart.io`, the QR to `https://consent.ideamart.io/`, the small print.

---

## 5. Screenshots

Phones: a real phone screenshot is fine (at least 1080 px wide), cropped to the screen with no frame; the designer adds the frame. Laptop and TV: at least 3200 × 2000 (a 1600 × 1000 browser window at 200 % zoom). Keep the print originals in `print/shots/`; the landing page uses smaller copies with the same names in `assets/img/`.

| # | File | Page | Frame | What to show |
|---|---|---|---|---|
| 1 | `consent-phone.png` | Cover, 2 | Phone | The consent step of the `test-full` journey: banner, logo, terms tick and Confirm |
| 2 | `journey-number.png` | 2 | Phone | The number step with a detected number shown masked, or the PIN screen |
| 3 | `journey-form.png` | 2, 7 | Phone | A form page with 3 to 5 fields filled in with test data, showing "Form 1 of 2" |
| 4 | `journey-result.png` | 2 | Phone | The result page with the reference and the Continue button |
| 5 | `journey-prefilled.png` | 4 | Phone | A form opened from a pre-filled link: "This form was filled in for you", the filled fields and the "I have checked these details" tick |
| 6 | `prefill-share.png` | 4 | Laptop | The share screen of a pre-filled link in the portal: the card with its QR, the link code and the 8-digit code, and the WhatsApp, SMS and Email buttons |
| 7 | `journey-payment.png` | 5 | Phone | The payment choice: mobile bill, a bank and LankaQR |
| 8 | `results-summary.png` | 6 | Laptop | Results › Summary: the four totals at the top and three to six question cards (bars, pie, word cloud) |
| 9 | `results-phone.png` | 6 | Phone | Results on a phone: the Individual cards, or one response open |
| 10 | `results-live.png` | 7 | TV / projector | Results › Present, full screen, dark: the response count, the QR and two to four charts |
| 11 | `results-one.png` (optional) | 7 | Inset | Present with one question at a time, light background, showing the dots and the control bar |
| 12 | `portal-app.png` | 8 | Laptop | The app page: the journey card with its link, QR and Live badge |
| 13 | `portal-wizard.png` | 8 | Laptop | Wizard v2: the customer-journey strip on top and the step rail with green and amber states |
| 14 | `portal-branding.png` | 8 | Laptop | Branding with a theme selected and the live phone preview |

Use a test journey and test data. No real customer numbers, names, NIC photos or API keys. For the results screenshots, fill the test journey with 20 or more sample answers so the charts have shape, and keep "Show personal details" off.

---

## 6. Check before printing

- **Approvals:** naming JustPay and Meta, and publishing the ~500 TPS and 30,000+ developer figures, need marketing or legal sign-off.
- **Features that need a database update in production:** form codes and saved results views (HE-Extended migration 070); open and close times and the result-page buttons (migration 069, run again). They appear on pages 3, 4, 6, 7 and 8. Print those lines only once they are live, or leave them out.
- **Payments:** bank payment gateways and LankaQR need each merchant's set-up. Card providers (PayPal, Stripe, Sampath) are not offered yet, so the copy does not mention cards.
- **Typed codes:** the 8-digit code box only shows when the journey has captcha on and the customer's number is verified.
- **Demo QR:** `/v2/` journeys ask for a sign-in during pre-live testing, so the page 9 QR opens the demo section of the landing page instead.
- **Signature and Voice tiles** (page 4) need HE-Extended migrations 072 and 082 in production. Without them, drop the tile and lower the field-type count (17 without both).
- **Landing page has more:** index.html now also describes the NEW items of the roll-up banner (signatures, voice, link pages, what we keep of an answer, cloud storage destinations, eligibility token, consent state and self-care, templates, roles, billing) and five more FAQ entries. This leaflet does not carry them yet; add them on pages 3, 4, 8 and 10 if this edition should match the page.
- **Booklet:** stapling needs 12 pages: add the FAQ page and the back cover.
