"""Shared building blocks for every page: <head>, header, drawer, footer, logo, constants."""
from html import escape as _esc
from hashlib import md5 as _md5
from pathlib import Path as _Path

def _v(name):
    """Short content hash of a file in public/, used as ?v= so browsers never keep a stale copy.
    deploy/deploy.sh refreshes these hashes too, so editing style.css/main.js without rebuilding is fine."""
    return _md5((_Path(__file__).resolve().parent.parent / "public" / name).read_bytes()).hexdigest()[:8]

SITE = "https://ltransportation.com"
PHONE = "717-801-6386"
TEL = "tel:+17178016386"

LOGO = '''<svg class="logo" viewBox="0 0 136 72" role="img" aria-label="Legacy Transportation LT logo">
<g transform="translate(18 0) skewX(-16)">
<rect x="2" y="10" width="20" height="4" fill="currentColor" opacity=".55"/>
<rect x="-4" y="20" width="26" height="4" fill="currentColor" opacity=".75"/>
<rect x="6" y="30" width="16" height="4" fill="currentColor" opacity=".55"/>
<path d="M28 6h15v28h25v12H28z" fill="currentColor"/>
<rect x="58" y="6" width="36" height="12" fill="currentColor"/>
<rect x="96" y="6" width="24" height="12" style="fill:var(--lg,#0E6B3F)"/>
<rect x="70" y="18" width="14" height="28" fill="currentColor"/>
</g>
<path d="M4 64C40 52 88 47 132 51C94 51 48 57 8 69Z" style="fill:var(--lg,#0E6B3F)"/>
<path d="M34 69C62 61 96 57 130 58C98 60 68 64 40 71Z" style="fill:var(--lg,#0E6B3F)" opacity=".6"/>
</svg>'''

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='10' fill='%230F1411'/%3E"
           "%3Cg transform='translate(10 6) skewX(-14)'%3E%3Cpath d='M8 8h10v24h16v8H8z' fill='%23fff'/%3E"
           "%3Crect x='26' y='8' width='18' height='8' fill='%23fff'/%3E%3Crect x='44' y='8' width='10' height='8' fill='%234CC985'/%3E"
           "%3Crect x='32' y='16' width='9' height='24' fill='%23fff'/%3E%3C/g%3E"
           "%3Cpath d='M6 54C24 46 44 44 60 46C44 47 26 50 8 58Z' fill='%234CC985'/%3E%3C/svg%3E")

def grain(i, light=False):
    cls = "grain-l" if light else "grain"
    op = ' opacity=".22"' if light else ''
    return (f'<svg class="{cls}" aria-hidden="true"><filter id="g{i}"><feTurbulence type="fractalNoise" '
            f'baseFrequency="{0.9 if light else 0.8}" numOctaves="{2 if light else 3}" stitchTiles="stitch"/>'
            f'<feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#g{i})"{op}/></svg>')

def head(title, desc, path="/", extra="", noindex=False):
    title, desc = _esc(title), _esc(desc)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Legacy Transportation LLC">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#0F1411">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800;900&amp;family=Inter:wght@400;500;600;700&amp;family=JetBrains+Mono:wght@500;700&amp;display=swap">
<link rel="stylesheet" href="/style.css?v={_v('style.css')}">
<noscript><style>.in,.rv{{opacity:1!important;transform:none!important}}.step{{display:block!important}}.intro{{display:none}}[data-next],[data-back]{{display:none!important}}</style></noscript>
{extra}
</head>'''

def topbar():
    return f'''<div class="topbar"><div class="wrap">
<div style="display:flex;flex-wrap:wrap;gap:6px 22px"><span>MC 1669151</span><span>USDOT 4290200</span><span>EST. 2024</span></div>
<div style="display:flex;flex-wrap:wrap;gap:6px 22px"><a href="mailto:dispatch@ltransportation.com">dispatch@ltransportation.com</a><a class="hot" href="{TEL}">{PHONE}</a></div>
</div></div>'''

def header(home=True):
    p = "" if home else "/"
    nav = f'''<nav class="nav" aria-label="Main">
<a class="l" href="{p}#services">Services</a>
<a class="l" href="{p}#why">Why Legacy</a>
<a class="l" href="{p}#drivers">Drivers</a>
<a class="l" href="{p}#contact">Contact</a>
<a class="btn btn-lime" href="{p}#quote" style="height:46px;padding:0 20px">Get a Quote <span class="arrow" aria-hidden="true">→</span></a>
</nav>'''
    return f'''<div class="progress" aria-hidden="true"></div>
<header class="header"><div class="wrap">
<a class="brand" href="/" aria-label="Legacy Transportation home" style="--lg:#4CC985">{LOGO}<span class="w"><span class="w1">LEGACY</span><span class="w2">TRANSPORTATION</span></span></a>
{nav}
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">
<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M9 18h12"/></svg></button>
</div></header>
<div class="scrim" data-close></div>
<aside class="drawer" id="drawer" aria-label="Menu" aria-hidden="true">
{grain("dr")}
<div class="dh"><span class="mono" style="font-size:12px;letter-spacing:.12em;color:var(--muted-d)">MENU</span>
<button class="x" type="button" aria-label="Close menu" data-close><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
<div class="db">
<a class="dl" href="{p}#services" data-close>Services<span>01</span></a>
<a class="dl" href="{p}#why" data-close>Why Legacy<span>02</span></a>
<a class="dl" href="{p}#drivers" data-close>Drivers<span>03</span></a>
<a class="dl" href="{p}#contact" data-close>Contact<span>04</span></a>
<div class="dl" style="border:0;padding:0;display:block">
<div class="dcta"><a class="btn btn-lime" href="{p}#quote" data-close>Get a Quote</a><a class="btn btn-ghost" href="{TEL}">Call {PHONE}</a></div></div>
</div>
<div class="df">MC 1669151 · USDOT 4290200<br>dispatch@ltransportation.com</div>
</aside>'''

def footer():
    return f'''<footer class="footer">
<div class="stripe" aria-hidden="true"></div>
<div class="wrap">
<div class="big" aria-hidden="true">LEGACY</div>
<div class="row">
<span style="color:var(--soft-d)">LEGACY TRANSPORTATION LLC · 100 BOYETTE ST, HAMLET, NC 28345</span>
<span>MC 1669151 · USDOT 4290200</span>
<span class="links"><a href="/privacy">Privacy Policy</a><a href="/terms">Terms &amp; Conditions</a><a href="{TEL}">{PHONE}</a><span>© 2026</span></span>
</div></div></footer>
<button class="totop" type="button" aria-label="Back to top"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button>
<script src="/main.js?v={_v('main.js')}" defer></script>'''

def page(path, title, desc, body, noindex=False):
    """A standard inner page: head, top bar, header, <main>{body}</main>, footer."""
    return head(title, desc, path, noindex=noindex) + f'''
<body class="ready">
<a class="sr" href="#main">Skip to content</a>
{topbar()}
{header(False)}
<main id="main">{body}</main>
{footer()}
</body></html>'''

CONSENT = lambda topic, types, msgs: f'''<label class="consent"><input type="checkbox" name="sms_consent" value="yes">
<span>Yes, text me about {topic}. I agree to receive SMS messages from Legacy Transportation LLC at the number provided{msgs}. Message frequency varies. Msg &amp; data rates may apply. Reply STOP to opt out, HELP for help. Consent is not a condition of service. We do not share or sell your private information, SMS opt-in or phone number.</span></label>
<ul class="sms-terms">
<li><b>Message types:</b> {types}</li>
<li><b>Message frequency:</b> Messaging frequency may vary.</li>
<li><b>Message and data rates:</b> Message and data rates may apply.</li>
<li><b>Opt out:</b> You can opt out any time by texting STOP.</li>
<li><b>Help:</b> For assistance, text HELP or visit our website at <a href="https://ltransportation.com">ltransportation.com</a>. You can also call <a href="{TEL}">{PHONE}</a>.</li>
<li><b>Privacy &amp; terms:</b> Visit <a href="/privacy">https://ltransportation.com/privacy</a> for privacy policy and <a href="/terms">https://ltransportation.com/terms</a> for Terms of Service.</li>
</ul>'''
