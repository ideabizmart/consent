# Product page for consent.ideamart.io

A single static page that presents Consent v2, MSISDN Detect and the CAMARA Open APIs,
with demo links, the registration steps and a contact form. No build step and no
server code.

```
product-site/
  index.html              the page (with SEO meta tags and generated JSON-LD)
  terms.html              Terms and Conditions (IdeaBiz Terms of Service + IdeaMart T&C)
  privacy.html            Privacy Policy (this site, journeys, IdeaBiz + IdeaMart policies)
  robots.txt              crawler rules for the whole host
  sitemap.xml             the page, the two legal pages and llms.txt
  llms.txt                plain-text summary for AI assistants (generated)
  error/                  404, 400, 401, 403 and 5xx pages nginx serves for the whole host
  docs/                   the product documentation at /docs/ (generated, see "Documentation")
  assets/css/site.css     styles
  assets/js/site.js       behaviour + CONFIG (links, contact form)
  assets/img/             screenshots and images (see "Images to add" below)
  tools/update_seo.py     regenerates JSON-LD, llms.txt and the sitemap date
  tools/og-share.html     source of the stand-in share image
  tools/make_error_pages.py  regenerates error/*.html (texts are in the script)
  print/leaflet-b5-prompt.md  brief, copy and screenshot list for the printed B5 leaflet
  print/booklet-custom-fields-prompt.md  brief and copy for the 2-page custom fields booklet
```

## Images to add

Put each file in `assets/img/` with the exact name below. Until a file exists the page
shows a dashed placeholder with the name and size; once the file is there the page
shows it by itself, with no HTML edit.

| File | Size (px) | Where it shows | What to capture |
|---|---|---|---|
| `consent-phone.png` | 720 × 1440 (1:2, portrait) | Consent v2 section, tall image left of the feature cards | A phone screenshot of one journey page, ideally the consent step of `test-full` with the banner, logo, terms tick and Confirm button. Crop to the screen only, no phone frame. |
| `portal-wizard.png` | 1600 × 1000 (16:10) | Management portal section, first of three screenshots | Wizard v2 editing a journey: the "What the customer sees" strip at the top, the step rail on the left with green and amber states, and one step open in the middle. |
| `portal-branding.png` | 1600 × 1000 (16:10) | Management portal section, second of three | The Branding page with a theme selected and the live phone preview visible on the right. |
| `portal-reports.png` | 1600 × 1000 (16:10) | Management portal section, third of three | The transaction report with a few rows and the status filters. Hide or blur real phone numbers and names. |
| `demo-full.png` | 1200 × 800 (3:2) | Demo section, right of "Full journey" | The full demo on a computer showing the QR code handoff to a phone, or a side-by-side of two or three journey steps. |
| `results-live.png` | 1600 × 1000 (16:10) | Results section, "Live on the big screen", right of the presenter points | The portal's Results page presenting full screen (dark): the response count, the QR and two to four charts. Use a test journey with sample answers and keep personal details hidden. |
| `results-summary.png` | 1600 × 1000 (16:10) | Results section, left of the three modes | The portal's Results › Summary tab: the four totals at the top and three to six question cards (bars, pie, word cloud). Test data only. |
| `prefill-share.png` | 1600 × 1000 (16:10) | Forms section, "Pre-filled links", left of the points | The Share screen of a pre-filled link in the portal: the card with its QR, the link code and the 8-digit code, and the WhatsApp, SMS and Email buttons. Use a test link. |
| `og-share.png` | 1200 × 630 | Not on the page; the preview card when the link is shared on WhatsApp, Facebook, LinkedIn, X | **A stand-in is already there**, rendered from `tools/og-share.html`. Replace it with a designed card if you like: IdeaBiz and IdeaMart logos, the headline, light background, text at least 60 px from the edges. Keep it under 300 KB. |
| `favicon.png` | 64 × 64 (square) | Browser tab icon | The IdeaBiz mark on a transparent background. |
| `logos/*.png` *(optional)* | about 160 × 48, transparent | "Built on" strip under the hero | Partner or customer logos. Add an `<img>` tag for each in `index.html` (search for `PLACEHOLDER`). |

The printed leaflet uses the same file names at a larger size; see `print/leaflet-b5-prompt.md`.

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
cp index.html terms.html privacy.html robots.txt sitemap.xml llms.txt   /var/www/msisdn-detect/
cp -r assets                                    /var/www/msisdn-detect/assets
cp error/*.html                                 /var/www/msisdn-detect/error/
rm -rf /var/www/msisdn-detect/docs && cp -r docs /var/www/msisdn-detect/docs
```

`tools/` and `README.md` are not needed on the server.

## Documentation

`docs/` is the product documentation, served at <https://consent.ideamart.io/docs/>: the
Consent v2 and MSISDN Detect developer docs, the manager portal user guide and the self-care
portal user guide, plus `llms.txt` and `llms-full.txt` for AI assistants. It is **generated**:
the source is the docs site (`docs/site/` in the workspace, MkDocs). Never edit `docs/` here.
After a change to the docs site, rebuild it from there:

```
cd ../docs/site
python tools/publish.py          # checks every page and link, builds into ../../product-site/docs/
```

Then deploy as above. nginx needs no change: `location /` serves `/docs/` from the root. The
pages work under the host's strict CSP (no inline script; no font CDN). The page's
**Integration guide** buttons and the footer link point here; `robots.txt` lists the docs
sitemap. docs.ideabiz.lk keeps a short Consent V2 and MSISDN Detect page each
(`docs/site/ideabiz/`) that sends readers here.

The files in `error/` replace the current error pages in
`/var/www/msisdn-detect/error/`. Keep a copy of the old ones if you want to switch back.

nginx runs as its own user, so every file must be readable by others, with the web content
SELinux label. A copy made with a strict umask (for example from root's home) is not, and
nginx then logs `open() ".../error/401.html" failed (13: Permission denied)` and shows its
plain page. After every copy:

```
chmod -R a+rX /var/www/msisdn-detect/error /var/www/msisdn-detect/docs
restorecon -R /var/www/msisdn-detect
ls -lZ /var/www/msisdn-detect/error      # -rw-r--r-- ... httpd_sys_content_t
```

## Fits the host's security policy

The root is served with `$csp_strict`
(`script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://static.ideamart.io; connect-src 'self'`).
So the page:

- loads its script from `assets/js/site.js` (no inline script, no `onclick=` attributes);
- uses system fonts (no font CDN);
- loads logos from `static.ideamart.io` and everything else from this site;
- only posts the contact form to this site's own origin.

## Error pages

nginx already serves these files for every failing URL on `consent.ideamart.io`
(`consent.ideamart.io.conf`), so they show to customers in a journey as well as to
visitors of this page:

| File | nginx uses it for | Shows |
|---|---|---|
| `error/404.html` | `@error404`: any path that does not exist | **404 Page Not Found**: check the link, or open it again from where you started. |
| `error/400.html` | `@error400`: 400, 413 (upload too large), 414, 494, 495-497 | **400 Bad Request**: close the tab and open the link again; contact the application provider if it continues. |
| `error/50x.html` | `@error50x` and `@ext_down`: 500, 502, 503, 504 | **503 Service Unavailable**: try again in a few minutes; if paying or subscribing, check with the provider first so you are not charged twice. |
| `error/401.html` | `@error401`: the temporary password prompt on `/v2/`, `/s/`, `/v2/manage/`, `/v2/selfcare/` was cancelled or failed | **401 Sign-in Required**: reload and sign in. The status stays 401. |
| `error/403.html` | `@error403`: the temporary Sri Lanka-only gate refused the visitor | **403 Not Available in Your Location**: Sri Lanka only; turn off a VPN or proxy. The status stays 403. |

All share one layout: a ring icon, the code in large blue, the title, one sentence, and
the IdeaMart and IdeaBiz logos with "MSISDN Detection Service" in the footer.

A journey that doesn't exist (an unknown offer or short link) is not one of these: HE-Extended
answers with its own themed page ("Not available", with a reference code such as `E1001`).
The `/v2/` and `/s/` locations don't intercept 404, so that page reaches the customer as it is.

The 401 and 403 pages go only to a browser opening a page (its `Accept` header has
`text/html`). The JSON APIs (`/v2/manage/api/`, `/v2/selfcare/api/`) and other clients
keep a short answer: JSON for 401, and the old "This service is available in Sri Lanka
only." text for 403. An app's own 401 or 403 is not replaced, except an app 401 on the
`/v2/`, `/s/` and `/v2/selfcare/` pages (those routes send none today).

They are built to work wherever nginx serves them:

- inline CSS and no script, so they look right under the strict CSP, at any URL depth,
  and when the backend is down;
- logos from `static.ideamart.io` (allowed by the CSP), and no links, so nothing depends on the URL;
- `noindex, nofollow`, so search engines never list an error page.

To change a text, edit the `PAGES` dictionary in `tools/make_error_pages.py` and run
`python tools/make_error_pages.py`. All the pages share one template, so they stay
consistent.

## SEO, social sharing and AI assistants

What is in place:

- **Search engines:** a 57-character title, a 159-character description, a canonical URL,
  `robots` meta, one `h1` with ordered headings, alt text on every image, and logo sizes
  set so the header does not jump while loading. All text is in the HTML, not added by
  script, so crawlers see everything.
- **Structured data (JSON-LD):** the organisation and its support contact, the website,
  Consent v2 and MSISDN Detect as software products with full feature lists, the five
  CAMARA APIs, the six get-started steps and the FAQ. Google and AI tools read this.
- **Social cards:** Open Graph and X (Twitter) tags with absolute URLs and a
  1200 × 630 share image, so WhatsApp, Facebook, LinkedIn and X show a large preview.
- **AI assistants:** `llms.txt` at the site root (the [llms.txt](https://llmstxt.org)
  convention) gives the whole product in plain markdown: how it works, every feature,
  TMF formats, CAMARA APIs, demo links, sign-up steps, FAQ and contact. The page links
  to it in the `<head>` and the footer.
- **Crawling:** `robots.txt` allows the page, its assets and `llms.txt`, and keeps
  crawlers out of sign-in, API, callback and short-link paths and the `test-` demo
  journeys. `sitemap.xml` lists the page, `terms.html`, `privacy.html` and `llms.txt`.

**After you change the page text, run** `python tools/update_seo.py`. It rebuilds the
JSON-LD and `llms.txt` from `index.html` and updates the sitemap date, so the
machine-readable copies never disagree with what visitors read.
`python tools/update_seo.py --check` exits with 1 if they are out of date.

To check after deploy:

- Rich results: <https://search.google.com/test/rich-results?url=https://consent.ideamart.io/>
- Facebook / WhatsApp card: <https://developers.facebook.com/tools/debug/> (press "Scrape again" after a new image)
- LinkedIn card: <https://www.linkedin.com/post-inspector/>
- Submit `https://consent.ideamart.io/sitemap.xml` in Google Search Console.

Notes:

- `robots.txt` is for the whole `consent.ideamart.io` host, not only this page. Journey
  links (`/v2/offer/<slug>`) stay crawlable on purpose, because merchants set their own
  SEO text and share image per journey. Add a `Disallow:` line if a journey must stay
  out of search.
- Today a missing file on this host answers **200** with the branded "not found" page
  (`error_page 404 = @error404` resets the status). Search engines treat that as a
  "soft 404". Once these files are deployed they are served normally; for other missing
  URLs, `error_page 404 @error404;` (without `=`) would keep the 404 status. That is an
  nginx change and is not part of this folder.
- The share image is cached by each platform. After replacing `og-share.png`, re-scrape
  with the debuggers above.

### Share image

`assets/img/og-share.png` is rendered from `tools/og-share.html`. To re-render after an
edit (Edge or Chrome):

```
msedge --headless=new --hide-scrollbars --window-size=1200,630 --virtual-time-budget=4000 ^
  --screenshot=%CD%\assets\img\og-share.png file:///%CD:\=/%/tools/og-share.html
```

## Terms and privacy pages

`terms.html` and `privacy.html` are linked from the footer of every page. Both are
plain HTML (no generator) and use the `.legal` styles at the end of `site.css`.

- `terms.html`: who each set of terms applies to, then the full text of the
  [IdeaBiz Terms of Service](https://docs.ideabiz.lk/Terms_and_Condition/tac/) (Part A)
  and the [IdeaMart Terms & Conditions](https://ideamart.lk/terms) (Part B, marketing and
  general terms). A note says the official versions win if the copy differs.
- `privacy.html`: what this site and the journeys do with personal data, the
  self-care page for withdrawing consent, the
  [IdeaBiz Privacy Policy](https://docs.ideabiz.lk/Support/Privacy_Policy/) and the IdeaMart
  privacy policy, and links to the data protection clauses in the IdeaBiz terms.

Keep them true when the site changes:

- The privacy page says these pages set **no cookies and no analytics**, and that the
  contact form only opens the visitor's mail app. If you add analytics or set
  `contactEndpoint`, update the "This website" section.
- The "Google user data" section (`#google-user-data`) is what Google's OAuth
  verification reads. It lists every Google scope the platform asks for: journey
  sign-in (`HE-Extended/app/sso.py`), company sign-in (`Consent-Portal/backend/app/vendor_sso.py`)
  and Google Sheets results (`HE-Extended/app/integrations/gdrive.py`). If a scope or
  what is stored changes, update the table, or the verification can be rejected again.
- When IdeaBiz or IdeaMart change their terms, copy the new text in and change the
  "Last updated" date at the top of the page and the `<lastmod>` in `sitemap.xml`.

## Settings (top of `assets/js/site.js`)

| Key | Default | What it does |
|---|---|---|
| `demoBase` | `''` (this site) | Where the demo journeys are. Opened from disk, the page falls back to `https://consent.ideamart.io`. |
| `portalUrl` | `/manage` | "Sign in" and "Open the portal" links. |
| `signupUrl` | `https://ideabiz.lk/` | Not used by the page any more; the Get started button links to the IdeaBiz guide. |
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
  <https://consent.ideamart.io/docs/consent-v2/>, <https://consent.ideamart.io/docs/msisdn-detect/>
- Support phone, email and hours: <https://docs.ideabiz.lk/Support/Contact%20Us/>
