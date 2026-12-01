"""Home page (index.html): intro, hero, services, why, quote form, drivers, contact."""
from parts import *
PAT=' pattern="\\D*(\\d\\D*){10,}"'

JSONLD = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"LocalBusiness","name":"Legacy Transportation LLC","description":"Trucking carrier based in Hamlet, North Carolina. MC 1669151, USDOT 4290200.","url":"https://ltransportation.com","telephone":"+1-717-801-6386","email":"info@ltransportation.com","foundingDate":"2024","address":{"@type":"PostalAddress","streetAddress":"100 Boyette St.","addressLocality":"Hamlet","addressRegion":"NC","postalCode":"28345","addressCountry":"US"}}</script>'''

TICK = ['Hamlet, NC','✦','Team drivers: 5,000+ miles guaranteed','✦','Owner operators welcome','✦','MC 1669151','✦','USDOT 4290200','✦',f'Dispatch {PHONE}','✦','Est. 2024','✦']
tick = ''.join(f'<span>{t}</span>' for t in TICK)

SAFER = "https://safer.fmcsa.dot.gov/query.asp?searchtype=ANY&amp;query_type=queryCarrierSnapshot&amp;query_param=USDOT&amp;query_string=4290200"

def svc(n, title, text, icon):
    return f'''<a class="card lift rv" href="#quote">
<div class="ct"><span class="code">SVC—0{n}</span><svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">{icon}</svg></div>
<div class="cb"><h3>{title}</h3><p>{text}</p></div>
<div class="cf">Quote this<span class="arrow" aria-hidden="true">→</span></div></a>'''

def fld(label, name, typ="text", req=False, err="", full=False, extra="", auto=""):
    r = ' required' if req else ''
    a = f' autocomplete="{auto}"' if auto else ''
    return f'''<div class="f{' full' if full else ''}"><label for="{name}">{label}{'' if req else ' (optional)'}</label>
<input id="{name}" name="{name}" type="{typ}"{r}{a}{extra}><span class="err">{err}</span></div>'''

def sel(label, name, opts, req=False, err="Please choose one."):
    o = '<option value="">Select…</option>' + ''.join(f'<option>{x}</option>' for x in opts)
    return f'''<div class="f"><label for="{name}">{label}{'' if req else ' (optional)'}</label>
<select id="{name}" name="{name}"{' required' if req else ''}>{o}</select><span class="err">{err}</span></div>'''

def faq(q, a):
    return f'<details><summary>{q}<span class="pm" aria-hidden="true"></span></summary><div class="a">{a}</div></details>'

TOPO = ''.join(f'<path d="M-20 {40+i*52} C150 {10+i*52} 300 {80+i*52 - i*3} 440 {40+i*52} S720 {5+i*52+i*4} 920 {50+i*52}"/>' for i in range(12))

html = head("Legacy Transportation LLC | Trucking Carrier in Hamlet, NC",
            "Legacy Transportation LLC is a trucking carrier based in Hamlet, NC. MC 1669151, USDOT 4290200. Get a freight quote or drive with us. Call dispatch at 717-801-6386.",
            "/", JSONLD) + f'''
<body>
<div class="intro" id="intro" role="dialog" aria-modal="true" aria-labelledby="introTitle">
<div class="half top"></div><div class="half bot"></div>
<div class="roadline" aria-hidden="true"></div>
<div class="stack">
<div class="mark" style="color:#F5F3EE;--lg:#4CC985">{LOGO}
<div style="text-align:center;margin-top:14px;font:900 34px/1 var(--display);letter-spacing:.08em">LEGACY</div>
<div style="text-align:center;margin-top:6px;font:600 12px var(--display);letter-spacing:.32em;white-space:nowrap;color:var(--muted-d)">TRANSPORTATION LLC</div></div>
<div class="panel">
<h2 id="introTitle" class="ii" style="transition-delay:.1s">Welcome aboard.</h2>
<p class="ii" style="transition-delay:.3s">Legacy Transportation is a trucking carrier out of Hamlet, North Carolina, on the road since 2024. Here's what you'll find:</p>
<ul>
<li class="ii" style="transition-delay:.55s"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="2" y="6" width="13" height="10"/><path d="M15 9h4l3 3v4h-7"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/></svg><span><b>Shippers:</b> request a freight quote in 3 quick steps.</span></li>
<li class="ii" style="transition-delay:.75s"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/></svg><span><b>Drivers:</b> see our offer for team drivers and owner operators.</span></li>
<li class="ii" style="transition-delay:.95s"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg><span><b>Dispatch:</b> a real person answers at <span style="white-space:nowrap">{PHONE}</span>.</span></li>
</ul>
<button class="btn btn-lime thanks ii" type="button" style="transition-delay:1.2s;height:56px;min-width:200px;font-size:17px">Thanks <span class="arrow" aria-hidden="true">→</span></button>
</div>
</div>
</div>

<a class="sr" href="#main">Skip to content</a>
{topbar()}
{header(True)}

<main id="main">
<!-- HERO -->
<section id="top" class="hero dark rel">
<svg class="topo" aria-hidden="true" viewBox="0 0 900 640" preserveAspectRatio="xMidYMid slice" fill="none" stroke="#223029" stroke-width="1.2">{TOPO}</svg>
{grain("h")}
<div class="ghost" aria-hidden="true">LEGACY</div>
<div class="wrap inner">
<div class="copy">
<a class="pill in d1" href="{TEL}"><span class="dot"></span>DISPATCH · {PHONE}</a>
<h1 class="in d2">The carrier<br>that picks up<br><em>the phone.</em></h1>
<p class="sub in d3">Legacy Transportation moves freight for shippers and brokers out of Hamlet, North Carolina. Call dispatch, get a straight answer, get your load covered.</p>
<div class="ctas in d4">
<a class="btn btn-lime" href="#quote" style="height:58px;padding:0 30px;font-size:17px">Request a Quote <span class="arrow" aria-hidden="true">→</span></a>
<a class="btn btn-ghost" href="#drivers" style="height:58px;padding:0 28px;font-size:17px">Drive With Us</a>
</div>
</div>
<div class="ticket-wrap in d5">
<div class="ticket">
{grain("t", True)}
<div class="th"><span>LOAD TICKET</span><b>LT · 2024</b></div>
<div class="tb">
<div><div class="k">HOME BASE</div><div class="v">Hamlet, NC</div><div class="s">100 Boyette St. 28345</div></div>
<div><div class="k">DISPATCH DIRECT</div><a class="v" href="{TEL}" style="text-decoration:none;display:block">{PHONE}</a><div class="s">dispatch@ltransportation.com</div></div>
</div>
<div class="perf" aria-hidden="true"></div>
<div class="tf">
<div><div class="k">MC</div><div class="n">1669151</div></div>
<div><div class="k">USDOT</div><div class="n">4290200</div></div>
</div>
</div>
<svg class="stamp" aria-hidden="true" viewBox="0 0 200 200">
<defs><path id="sc" d="M100,100 m-74,0 a74,74 0 1,1 148,0 a74,74 0 1,1 -148,0"/></defs>
<circle cx="100" cy="100" r="94" fill="#0E6B3F"/><circle cx="100" cy="100" r="56" fill="none" stroke="#fff" stroke-width="2"/>
<text font-family="JetBrains Mono, monospace" font-size="17" font-weight="700" letter-spacing="3.4" fill="#fff"><textPath href="#sc">LEGACY · TRANSPORTATION · LLC · </textPath></text>
<text x="100" y="96" text-anchor="middle" font-family="Barlow Condensed, sans-serif" font-weight="800" font-size="22" fill="#fff">EST.</text>
<text x="100" y="126" text-anchor="middle" font-family="Barlow Condensed, sans-serif" font-weight="900" font-size="38" fill="#4CC985">2024</text></svg>
</div>
</div>
<div class="road" aria-hidden="true"><i></i></div>
</section>

<div class="ticker" aria-hidden="true"><div class="t"><div class="g">{tick}</div><div class="g">{tick}</div></div></div>

<!-- SERVICES -->
<section id="services" class="sec rel">
{grain("s", True)}
<div class="wrap" style="position:relative">
<div class="sec-head rv"><div class="l"><span class="eyebrow">01 / What we haul</span><h2 class="h-xl">Tell us the lane.<br>We'll bring the truck.</h2></div>
<p class="lead">Every quote goes to a real dispatcher who looks at your freight, your dates and your dock hours before giving you a number.</p></div>
<div class="grid">
{svc(1,"Full Truckload","One shipper, one truck, straight to the consignee. No co-loading, no transfers.",'<rect x="2" y="6" width="13" height="10"/><path d="M15 9h4l3 3v4h-7"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>')}
{svc(2,"Dedicated Lanes","Recurring freight on the same route, handled by drivers who know your docks.",'<path d="M4 19c4-1 4-7 8-7s4-6 8-7"/><circle cx="4" cy="19" r="2"/><circle cx="20" cy="5" r="2"/>')}
{svc(3,"Team Freight","Team drivers keep the truck rolling for long hauls and tight delivery windows.",'<circle cx="8" cy="8" r="3"/><circle cx="16" cy="8" r="3"/><path d="M2 20c0-3 3-5 6-5s6 2 6 5M10 20c0-3 3-5 6-5s6 2 6 5"/>')}
{svc(4,"Time-Critical","Hot loads with check calls at pickup, in transit and on delivery.",'<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M9 2h6"/>')}
</div></div>
</section>

<!-- WHY -->
<section id="why" class="sec why rel">
{grain("w", True)}
<div class="wrap" style="position:relative">
<span class="eyebrow rv" style="display:block;margin-bottom:20px">02 / Why Legacy</span>
<p class="statement rv">On the road since 2024. Every load we haul is how we <mark>earn the next one.</mark></p>
<div class="miles">
<div class="mile rv"><span class="plate">MILE 01</span><h3>A dispatcher, not a phone tree</h3><p>Call {PHONE} and talk to the person who's actually booking the truck.</p></div>
<div class="mile rv"><span class="plate">MILE 02</span><h3>You hear it from us first</h3><p>If a load is running late, we call you before you have to call us.</p></div>
<div class="mile rv"><span class="plate">MILE 03</span><h3>Authority you can check</h3><p>MC 1669151 · USDOT 4290200. <a href="{SAFER}" target="_blank" rel="noopener">Verify us on FMCSA SAFER ↗</a></p></div>
<div class="mile rv"><span class="plate">MILE 04</span><h3>Rooted in North Carolina</h3><p>Operating out of Hamlet, North Carolina, with dispatch a phone call away.</p></div>
</div></div>
</section>

<!-- QUOTE -->
<section id="quote" class="sec">
<div class="wrap" style="display:flex;flex-wrap:wrap;gap:64px;align-items:flex-start">
<div class="rv" style="flex:1 1 320px;min-width:0;display:flex;flex-direction:column;gap:18px">
<span class="eyebrow">03 / Get a quote</span>
<h2 class="h-xl">Got a load?<br>Let's move it.</h2>
<p class="lead">Three quick steps and it lands with dispatch. In a hurry? Skip the form and call.</p>
<div style="display:flex;flex-direction:column;gap:4px;margin-top:14px;padding:20px 0;border-top:1.5px solid var(--ink);border-bottom:1.5px solid var(--ink)">
<span class="mono" style="font-size:11px;letter-spacing:.14em;color:#5A625D">DISPATCH DIRECT</span>
<a href="{TEL}" style="font:800 40px var(--display);text-decoration:none">{PHONE}</a>
<a href="mailto:dispatch@ltransportation.com" style="font-size:16px">dispatch@ltransportation.com</a></div>
</div>
<div class="slip rv" style="flex:1.35 1 540px;min-width:0">
<div class="sh"><b>QUOTE REQUEST · BILL OF LADING</b><span style="color:#5A625D">LEGACY TRANSPORTATION LLC</span></div>
<form class="formbody" name="quote" method="POST" action="/api/forms" data-form>
<input type="hidden" name="form-name" value="quote">
<p hidden><label>Leave empty <input name="bot-field"></label></p>
<div class="steps" aria-hidden="true"><div class="st cur"><i></i>01 LANE</div><div class="st"><i></i>02 FREIGHT</div><div class="st"><i></i>03 CONTACT</div></div>
<div class="step cur"><div class="fields">
{fld("Pickup city, state","origin",req=True,err="Where are we picking up?")}
{fld("Delivery city, state","destination",req=True,err="Where is it going?")}
{fld("Pickup date","pickup_date","date")}
{sel("Trip type","trip",["One-time load","Recurring / dedicated","Not sure yet"])}
</div></div>
<div class="step"><div class="fields">
{sel("Equipment","equipment",["Dry van","Reefer","Flatbed","Not sure"],req=True)}
{fld("Weight (lbs)","weight","text",extra=' inputmode="numeric"')}
<div class="f full"><label for="details">Commodity &amp; notes (optional)</label><textarea id="details" name="details" rows="3" placeholder="What's the freight? Any appointment times or special handling?"></textarea></div>
</div></div>
<div class="step"><div class="fields">
{fld("Your name","name",req=True,err="Please enter your name.",auto="name")}
{fld("Company","company",auto="organization")}
{fld("Email","email","email",req=True,err="Please enter a valid email.",auto="email")}
{fld("Phone","phone","tel",req=True,err="Please enter a valid phone number.",auto="tel",extra=PAT)}
</div>
{CONSENT("my quote and load updates", "Conversations (external): text messages with brokers, shippers and our drivers about available loads, load details, pickup and delivery coordination, shipment updates, appointment confirmations and dispatch instructions.", ", including Conversations (external) text messages with brokers, shippers and our drivers about available loads, load details, pickup and delivery coordination, shipment updates, appointment confirmations and dispatch instructions")}
</div>
<p class="form-err" role="alert">Something went wrong sending your request. Please call dispatch at {PHONE}.</p>
<div class="sf"><span class="note">GOES STRAIGHT TO DISPATCH</span>
<div class="btns"><button class="btn btn-line" type="button" data-back>← Back</button>
<button class="btn btn-green" type="button" data-next>Next <span class="arrow" aria-hidden="true">→</span></button>
<button class="btn btn-green" type="submit" data-send>Send to Dispatch <span class="arrow" aria-hidden="true">→</span></button></div></div>
</form>
<div class="done-panel" role="status">
<div class="check"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg></div>
<h3>Got it. Dispatch is on it.</h3>
<p>Thanks for sending your load details. A Legacy dispatcher will get back to you with a rate. Need it sooner?</p>
<div><a class="btn btn-green" href="{TEL}">Call {PHONE}</a></div>
</div>
</div>
</div>
</section>

<!-- DRIVERS -->
<section id="drivers" class="dark rel">
{grain("v")}
<div class="road" aria-hidden="true" style="border-top:0;border-bottom:4px solid #223029"><i style="background:repeating-linear-gradient(90deg,#F5F3EE 0 60px,transparent 60px 120px);opacity:.8"></i></div>
<div class="wrap" style="position:relative;padding-top:104px;padding-bottom:112px">
<div class="rv" style="display:flex;flex-direction:column;gap:20px;max-width:860px">
<span class="eyebrow">04 / Drive with us · CDL-A</span>
<h2 class="h-xl" style="font-size:clamp(48px,7vw,96px);line-height:.88">Known by name.<br><span style="color:transparent;-webkit-text-stroke:1.5px #F5F3EE">Not truck number.</span></h2>
<p class="lead" style="font-size:18px;max-width:600px">We're hiring team drivers and owner operators. Here's the offer, straight up.</p>
</div>
<div class="offer rv">
<div class="big"><span class="k">Team drivers</span><span class="v">5,000+ <small>miles</small></span><span class="k" style="color:#fff">Guaranteed</span></div>
<div><span class="k">Gross</span><span class="v">$14–20K</span></div>
<div><span class="k">Owner operators</span><span class="v">Welcome</span></div>
<div><span class="k">Insurance</span><span class="v">$400</span></div>
<div><span class="k">IFTA / Admin fee</span><span class="v">$200</span></div>
</div>

<div style="display:flex;flex-wrap:wrap;gap:56px;margin-top:72px;align-items:flex-start">
<div class="faq rv" style="flex:1 1 420px;min-width:0;margin-top:0">
<span class="eyebrow" style="display:block;padding:0 0 8px">Driver questions</span>
{faq("Who is this offer for?","Team drivers and owner operators with a CDL-A.")}
{faq("How many miles do teams get?","Teams get 5,000+ miles guaranteed.")}
{faq("What does an owner operator pay?","$400 for insurance and a $200 IFTA / admin fee.")}
{faq("What can I gross?","Gross runs $14,000–$20,000. Call recruiting and we'll walk you through how it works for your setup.")}
{faq("How do I apply?",f'Fill out the short form here or call <a href="{TEL}" style="color:var(--lime)">{PHONE}</a>. We\'ll call you back.')}
</div>

<div class="slip rv" style="flex:1 1 400px;min-width:0">
<div class="sh"><b>DRIVER APPLICATION</b><span style="color:#5A625D">2 MIN</span></div>
<form class="formbody" name="driver-application" method="POST" action="/api/forms" data-form>
<input type="hidden" name="form-name" value="driver-application">
<p hidden><label>Leave empty <input name="bot-field"></label></p>
<div class="fields">
{fld("Full name","d_name",req=True,err="Please enter your name.",auto="name")}
{fld("Phone","d_phone","tel",req=True,err="Please enter a valid phone number.",auto="tel",extra=PAT)}
{fld("Email","d_email","email",err="Please enter a valid email.",auto="email")}
{sel("I'm applying as","d_role",["Team driver","Owner operator"],req=True)}
{sel("CDL-A experience","d_exp",["Less than 1 year","1–2 years","3–5 years","5+ years"],req=True)}
{fld("Home state","d_state",auto="address-level1")}
</div>
{CONSENT("my application, loads and dispatch", "Conversations (external): text messages with brokers, shippers and our drivers about available loads, load details, pickup and delivery coordination, shipment updates, appointment confirmations and dispatch instructions.", ", including Conversations (external) text messages with brokers, shippers and our drivers about available loads, load details, pickup and delivery coordination, shipment updates, appointment confirmations and dispatch instructions")}
<p class="form-err" role="alert">Something went wrong. Please call recruiting at {PHONE}.</p>
<div class="sf"><span class="note">WE CALL YOU BACK</span><div class="btns"><button class="btn btn-green" type="submit" data-send>Apply to Drive <span class="arrow" aria-hidden="true">→</span></button></div></div>
</form>
<div class="done-panel" role="status">
<div class="check"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg></div>
<h3>Application in. Talk soon.</h3>
<p>Thanks for applying. Our team will call you about the offer and next steps.</p>
<div><a class="btn btn-green" href="{TEL}">Call recruiting</a></div>
</div>
</div>
</div>
</div>
</section>

<!-- CONTACT -->
<section id="contact" class="sec">
<div class="wrap">
<div class="sec-head rv"><div class="l"><span class="eyebrow">05 / Contact</span><h2 class="h-xl">Find us on the map.</h2></div></div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
<div class="card ccard ink lift rv">
<div style="display:flex;justify-content:space-between;align-items:center"><span class="code">HOME BASE</span><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#4CC985" stroke-width="1.8" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg></div>
<span class="v">Hamlet, NC</span><span style="font-size:16px;line-height:1.5;color:#C7CEC9">100 Boyette St.<br>Hamlet, NC 28345</span>
<a href="https://maps.google.com/?q=100+Boyette+St+Hamlet+NC+28345" target="_blank" rel="noopener" style="color:var(--lime);font-weight:600;font-size:15px">Get directions ↗</a>
</div>
<div class="card ccard lift rv">
<span class="code">PHONE &amp; EMAIL</span>
<a class="v" href="{TEL}">{PHONE}</a>
<a href="mailto:dispatch@ltransportation.com" style="font-size:16px;font-weight:600">dispatch@ltransportation.com</a>
<a href="mailto:info@ltransportation.com" style="font-size:16px;font-weight:600">info@ltransportation.com</a>
</div>
<a class="card ccard lift rv" href="{SAFER}" target="_blank" rel="noopener" style="text-decoration:none">
<span class="code">FMCSA AUTHORITY</span>
<span class="v">MC 1669151</span><span class="mono" style="font-weight:700;font-size:18px">USDOT 4290200</span>
<span style="font-size:15px;font-weight:700;display:flex;justify-content:space-between;margin-top:auto">Verify on SAFER<span class="arrow" aria-hidden="true">↗</span></span>
</a>
</div></div>
</section>
</main>

{footer()}
<div class="mbar"><a class="btn btn-ghost" href="{TEL}">Call</a><a class="btn btn-lime" href="#quote">Get a Quote</a></div>
</body></html>'''

PAGES = {"index.html": html}
