"""Privacy Policy and SMS Terms pages."""
from parts import *

EFF = "November 19, 2026"

privacy = f'''<article class="legal">
<span class="eyebrow">Legal</span>
<h1>Privacy Policy</h1>
<p class="upd">EFFECTIVE {EFF.upper()}</p>
<p>This Privacy Policy explains how Legacy Transportation LLC ("Legacy Transportation," "we," "us") collects, uses and shares information when you visit our website, request a freight quote, apply to drive with us, or communicate with us by phone, email or text message (SMS).</p>
<div class="callout"><strong>We do not share or sell your private information.</strong> <strong>We do not share or sell SMS opt-in, or phone numbers for the purpose of SMS.</strong> No mobile information will be shared with third parties or affiliates for marketing or promotional purposes.</div>

<h2>Summary</h2>
<ul>
<li><b>Personal information we collect:</b> your name, phone number, email address, company name, shipment details (pickup and delivery locations, dates, equipment, weight, commodity), driver application details (role, CDL-A experience, home state) and your SMS opt-in choice.</li>
<li><b>How we use your personal information:</b> to respond to your quote request, move your freight, send load and dispatch updates, review driver applications, send text messages you opted in to, and meet legal and DOT requirements.</li>
<li><b>Do we sell your personal information? No.</b> We do not sell, rent or trade your personal information, and we do not share or sell SMS opt-in or phone numbers for the purpose of SMS.</li>
</ul>

<h2>Who we are</h2>
<p>Legacy Transportation LLC · 100 Boyette St., Hamlet, NC 28345 · MC 1669151 · USDOT 4290200<br>Phone: <a href="{TEL}">{PHONE}</a> · Email: <a href="mailto:info@ltransportation.com">info@ltransportation.com</a></p>

<h2>What personal information we collect</h2>
<p>We collect the following personal information:</p>
<ul>
<li><b>Contact details</b> you give us: name, company name, email address and phone number.</li>
<li><b>Shipment details</b> for quotes: pickup and delivery locations, dates, equipment type, weight, commodity and notes.</li>
<li><b>Driver application details</b>: role (team driver or owner operator), CDL-A experience and home state.</li>
<li><b>SMS preferences</b>: whether you opted in to text messages, and opt-out (STOP) requests.</li>
<li><b>Communications</b>: messages, emails and call notes when you contact us.</li>
<li><b>Technical information</b> collected automatically by our website host, such as IP address, browser type and pages visited, used to keep the site secure and working. We do not use advertising cookies on this website.</li>
</ul>

<h2>How we use your personal information</h2>
<p>We use the personal information we collect only for these purposes:</p>
<ul>
<li>To respond to quote requests and provide freight transportation services.</li>
<li>To send load updates, dispatch communications and service-related messages.</li>
<li>To review driver applications and contact applicants about job opportunities.</li>
<li>To send SMS messages to people who opted in, as described in our <a href="/terms">SMS Terms &amp; Conditions</a>.</li>
<li>To operate, secure and improve our website, and to comply with legal and regulatory obligations.</li>
</ul>

<h2>We do not sell your personal information</h2>
<p>Legacy Transportation LLC does not sell, rent or trade your personal information to anyone, and has not done so in the past. We do not share or sell SMS opt-in, or phone numbers for the purpose of SMS. No mobile information will be shared with third parties or affiliates for marketing or promotional purposes.</p>

<h2>Who we share personal information with</h2>
<p>We do not share or sell your private information. The only exceptions are the limited cases below, where it is needed to provide the service you asked for or required by law:</p>
<ul>
<li><b>Service providers</b> who work on our behalf, such as website hosting and form handling, business email, and our SMS/messaging platform. They may use the information only to provide services to us.</li>
<li><b>Shippers, brokers and consignees</b> involved in a load you asked us to move, only as needed to complete that shipment.</li>
<li><b>Legal and safety</b>: when required by law, regulation (including FMCSA/DOT requirements), subpoena or to protect rights and safety.</li>
<li><b>Business transfers</b>: as part of a merger, acquisition or sale of assets, subject to this policy.</li>
</ul>
<p><b>Text messaging originator opt-in data and consent will not be shared with any third parties or affiliates.</b> SMS consent is not shared with third parties. All the above categories exclude text messaging originator opt-in data and consent.</p>

<h2>Text messages (SMS)</h2>
<p>If you check the SMS consent box on our forms, you agree to receive text messages from Legacy Transportation LLC at the number you provided: conversational messages about available loads, load details, pickup and delivery coordination, shipment updates, appointment confirmations and dispatch instructions. We do not send marketing or promotional text messages. Message frequency varies. Message and data rates may apply. Reply <b>STOP</b> to opt out at any time and <b>HELP</b> for help. Consent is not a condition of any purchase or service. Full details are in our <a href="/terms">SMS Terms &amp; Conditions</a>.</p>

<h2>How long we keep information</h2>
<p>We keep personal information only as long as needed for the purposes above, including to meet legal, tax, insurance and DOT record-keeping requirements.</p>

<h2>How we protect information</h2>
<p>We use reasonable administrative, technical and physical safeguards. No method of transmission or storage is completely secure, but we work to protect your information.</p>

<h2>Your choices</h2>
<ul>
<li>Reply STOP to any text to stop SMS messages.</li>
<li>Ask us to access, correct or delete your personal information by emailing <a href="mailto:info@ltransportation.com">info@ltransportation.com</a>. We may keep information we are legally required to retain.</li>
</ul>

<h2>Children</h2>
<p>Our website and services are not directed to children under 13, and we do not knowingly collect their personal information.</p>

<h2>Changes to this policy</h2>
<p>We may update this policy from time to time. The effective date at the top shows when it last changed.</p>

<h2>Contact us</h2>
<p>Legacy Transportation LLC, 100 Boyette St., Hamlet, NC 28345 · <a href="{TEL}">{PHONE}</a> · <a href="mailto:info@ltransportation.com">info@ltransportation.com</a></p>
</article>'''

terms = f'''<article class="legal">
<span class="eyebrow">Legal</span>
<h1>SMS Terms &amp; Conditions</h1>
<p class="upd">EFFECTIVE {EFF.upper()}</p>
<p>These terms apply to text messages (SMS) sent by Legacy Transportation LLC ("Legacy Transportation," "we," "us") from {PHONE}.</p>

<h2>Program description</h2>
<p>When you opt in on our website forms, by text or by phone, you may receive conversational text messages from Legacy Transportation LLC with brokers, shippers and our drivers, including:</p>
<ul>
<li>Available loads and load details</li>
<li>Pickup and delivery coordination</li>
<li>Shipment updates</li>
<li>Appointment confirmations</li>
<li>Dispatch instructions</li>
</ul>
<p>We do not send marketing or promotional text messages.</p>

<div class="callout">
<p style="margin:0 0 8px"><b>Messaging frequency may vary.</b></p>
<p style="margin:0 0 8px"><b>Message and data rates may apply.</b></p>
<p style="margin:0 0 8px"><b>To opt out at any time, text STOP.</b> You'll receive one final message confirming you've been unsubscribed.</p>
<p style="margin:0 0 8px"><b>For assistance, text HELP</b> or visit our website at <a href="{SITE}">{SITE.replace("https://","")}</a>.</p>
<p style="margin:0">Visit <a href="{SITE}/privacy">{SITE.replace("https://","")}/privacy</a> for our Privacy Policy and <a href="{SITE}/terms">{SITE.replace("https://","")}/terms</a> for our Terms of Service.</p>
</div>

<h2>Opting in</h2>
<p>You can opt in by checking the SMS consent box on our quote or driver application forms, or by giving us verbal or written consent. Consent to receive text messages is not a condition of any purchase or service.</p>

<h2>Opting out and help</h2>
<p>Reply STOP, END, CANCEL, UNSUBSCRIBE or QUIT to stop messages. Reply HELP for help, call <a href="{TEL}">{PHONE}</a> or email <a href="mailto:info@ltransportation.com">info@ltransportation.com</a>. To opt back in, reply START.</p>

<h2>Carriers</h2>
<p>Mobile carriers are not liable for delayed or undelivered messages.</p>

<h2>Privacy</h2>
<p>We do not share or sell your private information. We do not share or sell SMS opt-in, or phone numbers for the purpose of SMS. Visit <a href="{SITE}/privacy">{SITE.replace("https://","")}/privacy</a> for our Privacy Policy and <a href="{SITE}/terms">{SITE.replace("https://","")}/terms</a> for these Terms of Service. SMS consent is not shared with third parties or affiliates.</p>

<h2>Contact</h2>
<p>Legacy Transportation LLC, 100 Boyette St., Hamlet, NC 28345 · <a href="{TEL}">{PHONE}</a> · <a href="mailto:info@ltransportation.com">info@ltransportation.com</a></p>
</article>'''

PAGES = {
    "privacy.html": page("/privacy", "Privacy Policy | Legacy Transportation LLC",
        "How Legacy Transportation LLC collects, uses and shares personal information, including SMS consent.", privacy),
    "terms.html": page("/terms", "SMS Terms & Conditions | Legacy Transportation LLC",
        "SMS terms for text messages from Legacy Transportation LLC: message types, frequency, STOP and HELP.", terms),
}
