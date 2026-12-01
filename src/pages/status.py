"""Form confirmation (/thanks) and 404 pages."""
from parts import *

def simple(eyebrow, h, p, ctas):
    return f'''<section class="dark rel" style="min-height:70vh;display:flex;align-items:center">
{grain("x")}
<div class="wrap" style="position:relative;padding-top:96px;padding-bottom:96px;display:flex;flex-direction:column;gap:22px;max-width:760px;margin:0">
<span class="eyebrow in d1">{eyebrow}</span>
<h1 class="h-xl in d2" style="font-size:clamp(52px,9vw,104px)">{h}</h1>
<p class="lead in d3" style="font-size:18px">{p}</p>
<div class="ctas in d4">{ctas}</div></div></section>'''

PAGES = {
    "thanks.html": page("/thanks", "Request received | Legacy Transportation LLC", "Thanks, we got your request.",
        simple("Request received", 'Got it.<br><em style="font-style:normal;color:var(--lime)">We\'re on it.</em>',
               "Thanks for reaching out. Someone from Legacy Transportation will get back to you shortly. Need it sooner? Call us.",
               f'<a class="btn btn-lime" href="{TEL}">Call {PHONE}</a><a class="btn btn-ghost" href="/">Back to home</a>'), noindex=True),
    "404.html": page("/404", "Page not found | Legacy Transportation LLC", "This page took a wrong exit.",
        simple("Error 404", 'Wrong exit.<br><em style="font-style:normal;color:var(--lime)">Let\'s get you back.</em>',
               "The page you're looking for isn't on our route. Head home or call dispatch.",
               f'<a class="btn btn-lime" href="/">Back to home</a><a class="btn btn-ghost" href="{TEL}">Call {PHONE}</a>'), noindex=True),
}
