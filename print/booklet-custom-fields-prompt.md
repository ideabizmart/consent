# Custom fields booklet: design brief and prompt (2 pages)

A two-page companion to the Consent v2 leaflet, for vendors and operators who build
forms. It explains the field types, how a form becomes a wizard with logic, the map and
QR fields, live camera photos, capture guides (photo and ID templates) and the AI check.
Give this file to a designer, or paste section 1 into a design tool and then the page
specs. The copy is final: use it as written.

Facts come from the product as built: the Portal (Consent & Fields, Capture guides,
AI Config & Usage) and HE-Extended. Section 6 lists what to confirm before printing.

---

## 1. Short prompt (for an AI design tool)

> Design a 2-page document (one sheet, printed both sides), ISO B5 portrait
> (176 × 250 mm, 3 mm bleed), titled "Custom fields: build any form". It is a
> companion to the Consent v2 leaflet from IdeaBiz and IdeaMart (Dialog Axiata, Sri
> Lanka) and uses the same look: an indigo journey line with white stations ringed in
> teal, deep indigo-to-teal gradients (#312E81, #4338CA, #0F766E), ink #0B1733 text,
> soft indigo #EEF2FF panels, rounded cards and the Inter typeface. Page 1, "Build the
> form": a grid of 19 field-type icons in six groups, a phone showing a map field and a
> QR scan, and a wizard diagram of three forms joined by the line, where one branch
> appears only when an answer matches. Page 2, "Photos, IDs and AI checks": a phone
> showing the live camera with an ID-card frame, the five frame shapes as small line
> icons, a three-step "make a template" strip, and a flow diagram of the AI check that
> ends in three outcomes: Matches, Not sure and Doesn't match. Dense but calm:
> technical-guide clarity, white space between blocks, illustration and real product
> screenshots, no stock photos.

---

## 2. Format

| Item | Value |
|---|---|
| Size | ISO B5 portrait, 176 × 250 mm; 182 × 256 mm with 3 mm bleed |
| Pages | 2: one sheet, printed both sides. It can also be placed inside the Consent v2 booklet as a spread |
| Safe area | 12 mm from the trim on every side |
| Type | Inter. Headline 26–30 pt, section titles 12–13 pt, body 8.5–9.5 pt, captions 7.5 pt. It is a dense page: keep the body at 8.5 pt or larger |
| Colour | CMYK; convert the RGB brand colours with the printer's profile |
| Images | 300 dpi at placed size. Screenshots in section 5 |
| Footer | `consent.ideamart.io · Custom fields` on the left, `1 / 2` and `2 / 2` on the right, 7.5 pt, muted |
| QR | Page 2, bottom right: `https://consent.ideamart.io/#forms`, at least 20 × 20 mm |

---

## 3. Look and feel

- Same colours, line and cards as the Consent v2 leaflet (see `leaflet-b5-prompt.md`, section 3). The line's highlighted station is **Collect** on both pages.
- **Icons:** one simple line icon per field type, drawn in the line's style (1.5 pt indigo stroke, teal dot accents). Text cursor, paragraph, @, phone, 123, calendar, globe, dropdown, radio dot, tick box, stacked ticks, image, PDF, camera, QR, map pin, link.
- **Diagrams** are drawn, not screenshots: the wizard on page 1, the five frame shapes, the template steps and the AI flow on page 2.
- Small **"Where in the portal"** chips in monospace show the path to each setting, for example `Consent & Fields › field › AI check`.

---

## 4. Pages

### Page 1: Build the form

Layout, top to bottom:
1. Header band: eyebrow, headline, intro.
2. Field-type grid: six group cards in a 3 × 2 grid, with icons.
3. Two columns. Left: "Every field" and "Check what they type". Right: a phone with the map field over a second phone scanning a QR code, with the map and QR copy beside them.
4. Full-width bottom band: "Turn it into a wizard", with the drawn wizard diagram and the logic rules.

- Eyebrow: **CUSTOM FIELDS · 1 / 2**
- Headline: **Build any form. No code.**
- Intro: Add fields in the portal, put them on one page or several, and decide when each page shows. Customers fill it on their phone; every answer is checked again on our servers.

**Field types (19, in six groups)**
- **Text and numbers:** Text · Long text · Email · Phone number · Number · Date · Website
- **Choices:** Dropdown · Single choice · Checkboxes · Multi-select. Options you type in, or loaded from your own API.
- **Photos, documents and voice:** Photo upload · PDF upload · Live camera · Voice recording, with the text written by the browser or the AI
- **Codes:** Scan a QR code or barcode
- **Place:** Location on a map
- **Agree:** Open a link, such as your terms · Signature, on the computer or the phone

**Every field**
- Required or optional, with help text, a placeholder and a default value.
- Labels in each language: Sinhala, Tamil, English and more.
- On a form page, or on the consent, number or payment step. Photos, PDFs and camera shots go on a form page or the consent step.
- Answers can arrive pre-filled from a pre-filled link. The customer checks them and confirms.

**Check what they type**
- **Patterns** for text, email, phone, website and codes: ready-made ones for a Sri Lankan NIC, mobile number, passport, vehicle number and postal code, or your own.
- A **Try it** box shows which sample answers pass, in plain words.
- **Limits:** minimum and maximum length, minimum and maximum number.
- **Only your options count.** A value that isn't one of your options is refused.
- Every check runs again on our servers when the customer submits.

**Map: the Location field**
- A map with address search, "use my location" and a pin they can move.
- **Device only:** accept just the phone's own position (accurate to 1 km or better), with no typing or tapping the map. On a computer, the page offers to finish this on the phone.
- You receive the address with its latitude and longitude.
- Note in small print: this stops typed addresses; it can't catch a faked GPS.

**Scan: QR codes and barcodes**
- Scan live with the camera, or from a photo; allow typing too, or not.
- Accept only the code types you choose: QR, Data Matrix, PDF417, Aztec, EAN-13, EAN-8, UPC-A, UPC-E, Code 128, Code 39, Code 93, ITF, Codabar.
- Retail barcodes have their check digit verified. The photo of a code is read and never stored.

**Agree: the Open a link field**
- A card that opens your terms. Opening it is recorded by our server, and only then is it ticked.
- Make it required and Continue stays locked until it is opened.
- You receive the time each link was opened.

**Turn it into a wizard (form logic)**

Diagram: three form cards on the line. Form 1 "About you" asks "Account type". The line forks: "Account type = Business" goes to Form 2 "Company details"; every customer reaches Form 3 "Documents". A dashed branch from the side, labelled `?form=feedback`, enters a separate Form 4 "Feedback" that ends the forms. The diagram is a picture; set the labels in the same type as the page.

- **Up to 10 forms**, shown one after another with **Continue** and **Back**, and a "Form 2 of 3" step bar.
- **Show rules:** show a form always, or only when answers on earlier forms match. **All** or **any** of up to 10 conditions.
- **Conditions:** is · is not · is one of · is none of · contains · is filled in · is empty · more than · less than.
- Example, set as a rule: *Show "Company details" only when Account type is Business.*
- **Rules run on our servers.** A customer can't reach a hidden form by changing the page. If they go back and change an answer, the answers on forms that are now hidden are removed.
- **Form codes:** start the journey at any form with `?form=CODE`. Keep a form out of the normal flow, or end the forms after it, for a separate campaign on the same link.
- Chip: `Consent & Fields › Forms`

**[SCREENSHOT A]** `cf-builder.png`: optional small inset by the wizard diagram, showing the Forms editor with a show rule.
**[SCREENSHOT B]** `cf-map.png` and **[SCREENSHOT C]** `cf-scan.png` in the two phones.

### Page 2: Photos, IDs and AI checks

Layout, top to bottom:
1. Header band: eyebrow, headline, intro.
2. Two columns. Left: "Photo, PDF or live camera" as three small cards, then "Required means required". Right: a tall phone showing the live camera with the ID-card frame and the tips over the picture.
3. Full-width band: "Make a photo or ID template", with the five frame icons in a row and a three-step strip.
4. Full-width band: "The AI check", with a left-to-right flow diagram and the outcomes.
5. Bottom row: "Every file, every time" (left), "Try it before customers do" (middle), QR to the forms section (right).

- Eyebrow: **CUSTOM FIELDS · 2 / 2**
- Headline: **Photos, IDs and AI checks.**
- Intro: Ask for the right photo, show the customer how to take it, and let AI check it's the document you asked for.

**Photo, PDF or live camera**

| Field | The customer | Best for |
|---|---|---|
| Photo upload | Picks a photo or takes one (JPG, PNG, WebP) | Receipts, product photos |
| PDF upload | Picks a PDF | Letters, statements |
| **Live camera** | Takes the photo there and then. **No gallery, no file picker** | Selfies, ID cards, anything that must be taken now |

**Required means required**
- Tick **Required** and Continue stays locked until the photo is there. Our server checks it again.
- The live camera opens full screen, with the template's frame and tips. They take the shot, then retake or use it.
- No way around it: a browser that can't open the camera asks for a recent Chrome or Safari; it never falls back to the gallery.
- **Two photos in one field:** for example the front and back of an NIC, one after the other.
- **On a computer?** Required photos, PDFs and camera shots offer **Use your phone**: scan a QR, take them on the phone, and carry on at the computer.
- Chip: `Consent & Fields › field › Required`

**Make a photo or ID template (capture guides)**

Frame icons in a row: **Face (oval) · ID card · Passport page · Document page (A4) · No frame**.

Three steps on the line:
1. **Pick a template, or make your own:** a name, the frame, the front or back camera, and one or two photos (for example "Front" and "Back"), each with its own tips.
2. **Add tips** the customer sees over the camera, such as "Good light, no glare" and "All four corners inside the frame".
3. **Write the AI rule (optional)** and the details to read, then attach the template to a Live camera field.

- **Ready to use:** Face photo · Face (front and side) · NIC front and back · NIC front only · Driving licence front and back · Passport photo page · Document page.
- Templates you make for your app are checked by an admin before customers see them. Editing one sends it back for a check.
- Chip: `Capture guides` and `Consent & Fields › Live camera › Capture guide`

**[SCREENSHOT D]** `cf-camera.png`: the tall phone, live camera with the ID-card frame and tips.
**[SCREENSHOT E]** `cf-guide.png`: optional small inset, the capture guide editor with the frame preview.

**The AI check**

Flow diagram, left to right on the line: **Upload** → **Our checks** (type, size, clean copy) → **AI compares** with your rule and sample picture → three outcomes:
- **Matches** → accepted, and the details are read in (green station).
- **Not sure** → accepted and flagged for you (amber station).
- **Doesn't match** → flagged, or refused if you chose to refuse (red station).
- A side branch below the diagram: "AI off, out of budget or not answering → accepted as uploaded, never blocked".

Copy beside the diagram:
- **Two modes**, on any photo, PDF or live camera field:
  - **Check it's the right document:** compared with your rule, for example "A Sri Lankan NIC. Front: holder photo, name and NIC number. All four corners visible, text readable, no glare. Not a photo of a screen.", and with a sample picture if you add one.
  - **Check and read details:** also reads what you list, such as the NIC number or the name, into empty fields on the same form. The customer sees the values and confirms them, and they go through that field's own checks.
- **Never blocks by accident.** If the AI isn't sure, isn't on, or the month's budget is used up, the file is accepted. Only a clear mismatch on a field set to **Refuse the file** turns it away.
- **Budget per app.** AI checks run only after an admin turns them on with a monthly limit. See usage, recent checks and errors in **AI Config & Usage**.
- **Safe by design.** The file is treated as data, never as instructions. Only the details you listed are kept, and their length is capped.
- Chip: `Consent & Fields › field › AI check`

**[SCREENSHOT F]** `cf-ai.png`: the AI check settings on a field, or the Test a file result showing "Matches" and the details read.

**Every file, every time**
- The file type is read from the file, not its name. Images are re-saved clean, which removes hidden data such as GPS and device details.
- Up to 10 MB; images at least 320 px on the shortest side.
- PDFs with passwords, scripts or attachments are refused.
- Stored encrypted for your app only, and never sent in a notification. Open them in the portal.

**Try it before customers do**
- **Test a file** on any photo, PDF or camera field runs a sample through the same checks and the AI, and shows each result. Nothing is saved.

Bottom right: QR `https://consent.ideamart.io/#forms` · **Scan for more** · consent.ideamart.io

---

## 5. Screenshots

Phones: a real phone screenshot, at least 1080 px wide, cropped to the screen with no frame; the designer adds the frame. Portal insets: at least 1600 px wide. Keep the originals in `print/shots/`.

| # | File | Page | Frame | What to show |
|---|---|---|---|---|
| A | `cf-builder.png` (optional) | 1 | Inset | Consent & Fields › Forms: two or three forms, one with a show rule "Account type is Business" |
| B | `cf-map.png` | 1 | Phone | A Location field with the map, the pin and an address filled in |
| C | `cf-scan.png` | 1 | Phone | The QR / barcode field scanning a code live, or showing the scanned value |
| D | `cf-camera.png` | 2 | Phone (tall) | A Live camera field open full screen with the ID-card frame and the tips, NIC front side |
| E | `cf-guide.png` (optional) | 2 | Inset | Capture guides › editing a guide: frame preview, two sides, tips and the AI rule |
| F | `cf-ai.png` | 2 | Inset | A field's AI check settings, or the Test a file result with "Matches" and the details read |

Use a test journey and a **specimen** ID card (a sample, or one with the details blurred), never a real customer's NIC. No real numbers, names or API keys.

---

## 6. Check before printing

- **Database updates:** live camera, photos and capture guides (HE-Extended 041), AI checks (043), device-only location (044), QR and barcode scans (048), several forms and show rules (049), form codes (070), Signature (072) and Voice recording (082) each need their update in production. Print a line only once its feature is live there, or leave it out.
- **AI checks** need an admin to set a budget per app, and the AI service to be reachable from the servers.
- **Use your phone** needs HE-Extended migration 042.
- **Ready-made templates:** the seven listed are the ones installed by migration 041. If any were changed or removed in production, update the list.
- **Specimen ID:** use a sample card, or blur the details, in every picture of an ID.
