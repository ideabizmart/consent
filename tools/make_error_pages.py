"""Write error/400.html, 401.html, 403.html, 404.html, 50x.html from one template.
Run after editing the texts below:   python tools/make_error_pages.py
Pages are self-contained (inline CSS, no script) because nginx serves them at the URL
that failed, from any path, and from @ext_down where the assets may not be reachable.

These are nginx's own pages. A journey's "not found" (HE-Extended's themed 404 with its
reference code, e.g. E1001) is the app's answer and passes through untouched: the /v2/
and /s/ locations don't intercept 404 (HE-Go/NGINXLIVE/consent.ideamart.io.conf)."""
import html
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "error"
OUT.mkdir(exist_ok=True)

BLUE = "#3b82f6"

CSS = """
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #ffffff;
    color: #333333;
    padding: 24px;
  }
  .card {
    text-align: center;
    max-width: 480px;
    padding: 48px 32px;
  }
  .icon {
    width: 80px;
    height: 80px;
    margin: 0 auto 28px;
  }
  .icon svg { width: 100%; height: 100%; }
  .code {
    font-size: 5rem;
    font-weight: 700;
    line-height: 1;
    letter-spacing: -2px;
    color: #3b82f6;
    margin-bottom: 12px;
  }
  h1 {
    font-size: 1.5rem;
    font-weight: 600;
    color: #1a1a1a;
    margin-bottom: 14px;
  }
  p {
    font-size: 0.95rem;
    color: #666666;
    line-height: 1.65;
  }
  .footer {
    margin-top: 40px;
    padding-top: 24px;
    border-top: 1px solid #eeeeee;
  }
  .footer .logos {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 24px;
    margin-bottom: 12px;
  }
  .footer .logos img {
    height: 28px;
    width: auto;
    opacity: 0.85;
  }
  .footer .text {
    font-size: 0.78rem;
    color: #aaaaaa;
  }
"""

# One 24x24 glyph per page, drawn inside the same faint ring.
RING = f'<circle cx="12" cy="12" r="10" stroke="{BLUE}" stroke-width="1.5" opacity="0.5"/>'
GLYPHS = {
    # !  (bad request)
    "alert": f'<path d="M12 7.5v5" stroke="{BLUE}" stroke-width="1.8" stroke-linecap="round"/>'
             f'<circle cx="12" cy="16.3" r="1.2" fill="{BLUE}"/>',
    # ?  (not found)
    "question": f'<path d="M9.6 9.6a2.45 2.45 0 1 1 3.55 2.2c-.75.38-1.15.95-1.15 1.75v.25" stroke="{BLUE}" '
                f'stroke-width="1.8" stroke-linecap="round" fill="none"/>'
                f'<circle cx="12" cy="16.6" r="1.2" fill="{BLUE}"/>',
    # lock  (sign-in required)
    "lock": f'<rect x="8.25" y="11" width="7.5" height="5.8" rx="1.3" stroke="{BLUE}" stroke-width="1.6"/>'
            f'<path d="M9.9 11V9.6a2.1 2.1 0 0 1 4.2 0V11" stroke="{BLUE}" stroke-width="1.6" stroke-linecap="round"/>',
    # no entry  (not available here)
    "ban": f'<path d="M7.8 16.2 16.2 7.8" stroke="{BLUE}" stroke-width="1.8" stroke-linecap="round"/>',
    # clock  (try again later)
    "clock": f'<path d="M12 7.6V12l3 1.8" stroke="{BLUE}" stroke-width="1.8" stroke-linecap="round" '
             f'stroke-linejoin="round"/>',
}

PAGES = {
    "400.html": {
        "code": "400", "title": "Bad Request", "icon": "alert",
        "text": "Your request could not be processed. Please close this tab and open the link again. "
                "If the problem continues, contact the application provider.",
    },
    "401.html": {
        "code": "401", "title": "Sign-in Required", "icon": "lock",
        "text": "This page is protected. Reload the page and sign in with the username and password you "
                "were given. If you don't have them, contact the application provider.",
    },
    "403.html": {
        "code": "403", "title": "Not Available in Your Location", "icon": "ban",
        "text": "This service is available in Sri Lanka only. If you are in Sri Lanka, turn off any VPN or "
                "proxy and open the link again.",
    },
    "404.html": {
        "code": "404", "title": "Page Not Found", "icon": "question",
        "text": "The page you are looking for does not exist or is no longer available. Please check the "
                "link, or open it again from where you started.",
    },
    "50x.html": {
        "code": "503", "title": "Service Unavailable", "icon": "clock",
        "text": "The service is temporarily unavailable. Please try again in a few minutes. If you were "
                "paying or subscribing, check with the application provider before trying again, so you "
                "are not charged twice.",
    },
}


def page(p: dict) -> str:
    title = html.escape(p["title"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<!-- Served by nginx for any failing URL (see README "Error pages"). Generated by
     tools/make_error_pages.py: edit the texts there, not here. -->
<style>{CSS}</style>
</head>
<body>
  <div class="card">
    <div class="icon">
      <svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        {RING}
        {GLYPHS[p['icon']]}
      </svg>
    </div>
    <div class="code">{p['code']}</div>
    <h1>{title}</h1>
    <p>{html.escape(p['text'])}</p>
    <div class="footer">
      <div class="logos">
        <img src="https://static.ideamart.io/static/ideamart/ideamart-transparent.png" alt="IdeaMart">
        <img src="https://static.ideamart.io/static/ideabiz/ideabiz-transparent-1.png" alt="IdeaBiz">
      </div>
      <div class="text">MSISDN Detection Service</div>
    </div>
  </div>
</body>
</html>
"""


for name, p in PAGES.items():
    (OUT / name).write_text(page(p), encoding="utf-8", newline="\n")
    print("wrote", name, len(page(p)), "bytes")
