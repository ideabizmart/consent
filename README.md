# Product page for consent.ideamart.io

A single static page that presents Consent v2, MSISDN Detect and the CAMARA Open APIs,
with demo links, the registration steps and a contact form. No build step and no
server code.

```
product-site/
  index.html            the page
  assets/css/site.css   styles
  assets/js/site.js     behaviour + CONFIG (links, contact form)
  assets/img/           screenshots and images (see "Images to add" below)
```

## Images to add

Put each file in `assets/img/` with the exact name below. Until a file exists the page
shows a dashed placeholder with the name and size; once the file is there the page
shows it by itself, with no HTML edit.

| File | Size (px) | Where it shows | What to capture |
|---|---|---|---|
| `consent-phone.png` | 720 × 1440 (1:2, portrait) | Consent v2 section, tall image left of the feature cards | A phone screenshot of one journey page, ideally the consent step of `test-full` with the banner, logo, terms tick and Confirm button. Crop to the screen only, no phone frame. |
| `portal-wizard.png` | 1600 × 1000 (16:10) | Consent v2 section, first of three screenshots under "Also in the box" | Wizard v2 editing a journey: the "What the customer sees" strip at the top, the step rail on the left with green and amber states, and one step open in the middle. |
| `portal-branding.png` | 1600 × 1000 (16:10) | Consent v2 section, second of three | The Branding page with a theme selected and the live phone preview visible on the right. |
| `portal-reports.png` | 1600 × 1000 (16:10) | Consent v2 section, third of three | The transaction report with a few rows and the status filters. Hide or blur real phone numbers and names. |
| `demo-full.png` | 1200 × 800 (3:2) | Demo section, right of "Full journey" | The full demo on a computer showing the QR code handoff to a phone, or a side-by-side of two or three journey steps. |
| `og-share.png` | 1200 × 630 | Not on the page; the preview card when the link is shared on WhatsApp, Facebook, LinkedIn | A designed card: IdeaBiz and IdeaMart logos, the headline "Know the customer, get their yes, and get paid", on a light background. Keep text away from the edges. |
| `favicon.png` | 64 × 64 (square) | Browser tab icon | The IdeaBiz mark on a transparent background. |
| `logos/*.png` *(optional)* | about 160 × 48, transparent | "Built on" strip under the hero | Partner or customer logos. Add an `<img>` tag for each in `index.html` (search for `PLACEHOLDER`). |

Tips:

- Use the sizes above, or any larger size with the same shape. Images are scaled down
  to fit, so a different shape leaves gaps or gets squeezed.
- Keep each file under about 300 KB (PNG compressed, or export at 80% quality). The
  file name must stay `.png`, or change the name in `index.html` to match.
- Images must be served from this site. The host's content security policy blocks
  images from other domains (only `static.ideamart.io` is allowed besides this site).
- Before taking screenshots, use test data. Do not show real customer numbers,
  names, NIC photos or API keys.

## Deploy

The site root of `consent.ideamart.io` is `/var/www/msisdn-detect` (nginx `root`,
`location / { try_files $uri $uri/ =404; }`). Copy the page over the current
`index.html` and add the `assets/` folder:

```
cp index.html            /var/www/msisdn-detect/index.html
cp -r assets             /var/www/msisdn-detect/assets
```

Do not delete `/var/www/msisdn-detect/error/`: nginx serves its error pages from there.
No nginx change is needed.

## Fits the host's security policy

The root is served with `$csp_strict`
(`script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://static.ideamart.io; connect-src 'self'`).
So the page:

- loads its script from `assets/js/site.js` (no inline script, no `onclick=` attributes);
- uses system fonts (no font CDN);
- loads logos from `static.ideamart.io` and everything else from this site;
- only posts the contact form to this site's own origin.

## Settings (top of `assets/js/site.js`)

| Key | Default | What it does |
|---|---|---|
| `demoBase` | `''` (this site) | Where the demo journeys are. Opened from disk, the page falls back to `https://consent.ideamart.io`. |
| `portalUrl` | `/manage` | "Sign in" and "Open the portal" links. |
| `signupUrl` | `https://ideabiz.lk/` | "Create an IdeaBiz account". Confirm the exact sign-up URL. |
| `msisdnDemoUrl` | `''` | A ready `/web/v1/authorize?client_id=…` link. Blank shows "Ask for access". |
| `contactEndpoint` | `''` | Blank: the form opens the visitor's mail app with the message filled in. Set a same-origin URL to send directly (see below). |
| `contactEmail` | `support@ideabiz.lk` | Address the form and page use. |

### Sending the contact form directly

Right now the form has no backend: it opens the visitor's mail app addressed to
`contactEmail`. To send messages straight to an inbox, set `contactEndpoint` to a
same-origin URL that accepts a JSON POST with
`{name, email, company, phone, product, topic, message, website}` (`website` is a
honeypot: drop the message if it is filled) and answers `{"ok": true|false, "message": "…"}`.

## Demo links

The demo buttons open the live test journeys:

| Slug | Shows |
|---|---|
| `test-simple` | Number detection, manual entry, agreement consent (also `?lang=si`) |
| `test-otp` | OTP, custom fields, subscription consent (also `?lang=ta`) |
| `test-full` | Every step: security check, QR handoff, OTP, fields, charge, payment choice |

While the temporary Basic-auth gate is on `/v2/` (`custom-mods/v2-basic-auth.inc`),
visitors are asked for a password when they open a demo. The page says so under the
demo cards. Remove that note in `index.html` (`id="demo-note"`) once the gate is lifted.

## Sources for the content

- Registration steps: <https://docs.ideabiz.lk/> (quick start) and Getting Started pages
- CAMARA list: <https://docs.ideabiz.lk/APIs/Camara/>
- Consent v2 and MSISDN Detect features and TMF formats:
  <https://docs.ideabiz.lk/APIs/Main/ConsentV2/>, <https://docs.ideabiz.lk/APIs/Main/MSISDN_Detect/>
- Support phone, email and hours: <https://docs.ideabiz.lk/Support/Contact%20Us/>
