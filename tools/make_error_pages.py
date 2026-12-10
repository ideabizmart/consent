"""Write error/400.html, 401.html, 403.html, 404.html, 50x.html from one template.
Run after editing the texts below:   python tools/make_error_pages.py
Pages are self-contained (inline CSS, no script) because nginx serves them at the URL
that failed, from any path, and from @ext_down where the assets may not be reachable."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "error"
OUT.mkdir(exist_ok=True)

CSS = """*{box-sizing:border-box}html,body{margin:0}
body{min-height:100vh;display:flex;flex-direction:column;font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",Arial,sans-serif;color:#0b1733;
background:radial-gradient(900px 420px at 90% -10%,#e0e7ff 0%,rgba(224,231,255,0) 60%),radial-gradient(700px 360px at -10% 110%,#ccfbf1 0%,rgba(204,251,241,0) 55%),#fff}
header{padding:22px 24px}.logos{display:flex;align-items:center;gap:12px;max-width:1100px;margin:0 auto}
.logos img{height:28px;width:auto}.sep{width:1px;height:22px;background:#e2e8f0}
main{flex:1;display:flex;align-items:center;justify-content:center;padding:16px 24px 48px}
.card{width:100%;max-width:560px;background:#fff;border:1px solid #e2e8f0;border-radius:20px;padding:40px 32px;box-shadow:0 10px 30px rgba(11,23,51,.08);text-align:center}
.code{display:inline-block;font:700 13px/1 ui-monospace,Menlo,Consolas,monospace;letter-spacing:.12em;color:#4338ca;background:#eef2ff;border-radius:999px;padding:7px 14px;margin-bottom:18px}
.icon{display:block;width:64px;height:64px;margin:0 auto 14px}
h1{font-size:28px;line-height:1.2;margin:0 0 12px;letter-spacing:-.01em}
p{margin:0 0 12px;color:#334155}.small{font-size:14px;color:#64748b}
.tips{text-align:left;margin:18px auto 4px;padding:0;list-style:none;max-width:440px}
.tips li{position:relative;padding-left:26px;margin-bottom:8px;color:#334155;font-size:15px}
.tips li::before{content:"\\2192";position:absolute;left:0;color:#0d9488;font-weight:700}
.actions{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:24px}
.btn{display:inline-block;border:1px solid #4338ca;background:#4338ca;color:#fff;font-weight:600;padding:11px 20px;border-radius:10px;text-decoration:none}
.btn:hover{background:#3730a3}.btn.ghost{background:#fff;color:#4338ca}.btn.ghost:hover{background:#eef2ff}
a:focus-visible{outline:3px solid #a5b4fc;outline-offset:2px}
footer{padding:20px 24px;text-align:center;font-size:13px;color:#94a3b8}footer a{color:#64748b}
@media (max-width:480px){.card{padding:32px 20px}h1{font-size:24px}}"""

ICONS = {
    "search": '<svg class="icon" viewBox="0 0 64 64" fill="none" aria-hidden="true"><circle cx="28" cy="28" r="16" stroke="#4338ca" stroke-width="4"/><path d="M40 40l12 12" stroke="#4338ca" stroke-width="4" stroke-linecap="round"/><path d="M22 28h12" stroke="#a5b4fc" stroke-width="4" stroke-linecap="round"/></svg>',
    "warn": '<svg class="icon" viewBox="0 0 64 64" fill="none" aria-hidden="true"><path d="M32 8 58 54H6L32 8Z" stroke="#b45309" stroke-width="4" stroke-linejoin="round" fill="#fef3c7"/><path d="M32 26v14" stroke="#b45309" stroke-width="4" stroke-linecap="round"/><circle cx="32" cy="47" r="2.6" fill="#b45309"/></svg>',
    "cloud": '<svg class="icon" viewBox="0 0 64 64" fill="none" aria-hidden="true"><path d="M20 46h26a11 11 0 0 0 1-22 15 15 0 0 0-29 3 10 10 0 0 0 2 19Z" stroke="#4338ca" stroke-width="4" stroke-linejoin="round" fill="#eef2ff"/><path d="M27 34l10 0M32 29v10" stroke="#be123c" stroke-width="4" stroke-linecap="round" transform="rotate(45 32 34)"/></svg>',
    "lock": '<svg class="icon" viewBox="0 0 64 64" fill="none" aria-hidden="true"><path d="M22 28v-7a10 10 0 0 1 20 0v7" stroke="#4338ca" stroke-width="4" stroke-linecap="round"/><rect x="14" y="28" width="36" height="26" rx="5" stroke="#4338ca" stroke-width="4" fill="#eef2ff"/><circle cx="32" cy="39" r="3.5" fill="#4338ca"/><path d="M32 41v6" stroke="#4338ca" stroke-width="4" stroke-linecap="round"/></svg>',
    "globe": '<svg class="icon" viewBox="0 0 64 64" fill="none" aria-hidden="true"><circle cx="30" cy="30" r="20" stroke="#4338ca" stroke-width="4" fill="#eef2ff"/><path d="M10 30h40M30 10c-6 5-9 12-9 20s3 15 9 20M30 10c6 5 9 12 9 20s-3 15-9 20" stroke="#4338ca" stroke-width="3"/><circle cx="47" cy="47" r="10" fill="#fff" stroke="#be123c" stroke-width="4"/><path d="M40 40l14 14" stroke="#be123c" stroke-width="4" stroke-linecap="round"/></svg>',
}

PAGES = {
    "404.html": {
        "title": "Page not found", "code": "404", "icon": "search",
        "h1": "We can't find that page",
        "lead": "The address may be mistyped, or the page has moved or ended.",
        "tips": ["If you came from an offer, an SMS or an app, go back and open the link again.",
                 "Check the address for typing mistakes.",
                 "An offer link can stop working when its campaign ends."],
        "actions": [("/", "Go to the home page", ""), ("/#contact", "Contact us", "ghost")],
    },
    "400.html": {
        "title": "Request not accepted", "code": "BAD REQUEST", "icon": "warn",
        "h1": "We couldn't accept that request",
        "lead": "Something in the request was too large or not in the expected form.",
        "tips": ["Close this tab and open the link again from where you started.",
                 "If you were uploading a photo or file, try a smaller one.",
                 "If it keeps happening, contact the app or website that sent you here."],
        "actions": [("/", "Go to the home page", ""), ("/#contact", "Contact us", "ghost")],
    },
    "401.html": {
        "title": "Sign-in required", "code": "401", "icon": "lock",
        "h1": "Please sign in to continue",
        "lead": "This page is protected. Sign in with the username and password you were given.",
        "tips": ["Press Try again to open the sign-in box again.",
                 "Check that Caps Lock is off and there are no extra spaces.",
                 "If you don't have a username and password, ask the team that sent you the link."],
        "actions": [("", "Try again", ""), ("/", "Go to the home page", "ghost")],
    },
    "403.html": {
        "title": "Not available in your location", "code": "403", "icon": "globe",
        "h1": "This service isn't available here",
        "lead": "This service is available in Sri Lanka only.",
        "tips": ["If you are in Sri Lanka, turn off any VPN or proxy and open the link again.",
                 "On a work or hotel network, try your mobile data instead.",
                 "If you think this is a mistake, contact the app or website that sent you here."],
        "actions": [("/", "Go to the home page", ""), ("/#contact", "Contact us", "ghost")],
    },
    "50x.html": {
        "title": "Temporarily unavailable", "code": "SERVICE UNAVAILABLE", "icon": "cloud",
        "h1": "We're having trouble right now",
        "lead": "The service is busy or under maintenance. This is usually fixed within a few minutes.",
        "tips": ["Wait a minute, then try again.",
                 "If you were paying or subscribing, check with the app you came from before you try "
                 "again, so you are not charged twice.",
                 "If it keeps happening, contact the app or website that sent you here."],
        "actions": [("", "Try again", ""), ("/", "Go to the home page", "ghost")],
    },
}


def page(p: dict) -> str:
    tips = "".join(f"<li>{t}</li>" for t in p["tips"])
    acts = "".join(f'<a class="btn{" " + c if c else ""}" href="{h}">{label}</a>' for h, label, c in p["actions"])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#4338ca">
<title>{p['title']} &middot; IdeaBiz</title>
<!-- Served by nginx for any failing URL on consent.ideamart.io (see README "Error pages").
     Self-contained on purpose: inline CSS, no script, absolute links only. -->
<style>{CSS}</style>
</head>
<body>
<header><div class="logos">
<img src="https://static.ideamart.io/static/ideabiz/ideabiz-transparent-1.png" alt="IdeaBiz" width="81" height="28">
<span class="sep" aria-hidden="true"></span>
<img src="https://static.ideamart.io/static/ideamart/ideamart-transparent.png" alt="IdeaMart" width="105" height="26">
</div></header>
<main>
<div class="card">
{ICONS[p['icon']]}
<div class="code">{p['code']}</div>
<h1>{p['h1']}</h1>
<p>{p['lead']}</p>
<ul class="tips">{tips}</ul>
<div class="actions">{acts}</div>
</div>
</main>
<footer>IdeaBiz, by Dialog Axiata PLC &middot; <a href="mailto:support@ideabiz.lk">support@ideabiz.lk</a> &middot; +94 767 222 161</footer>
</body>
</html>
"""


for name, p in PAGES.items():
    (OUT / name).write_text(page(p), encoding="utf-8", newline="\n")
    print("wrote", name, len(page(p)), "bytes")
