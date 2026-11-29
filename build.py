#!/usr/bin/env python3
"""Builds the Carmen Care Foundation prototype pages.

Edit the page content below, then run:  python3 build.py
Output: *.html next to this script. Open index.html in a browser.
Yellow-highlighted text = placeholder Leslie still needs to supply.
"""
from pathlib import Path

OUT = Path(__file__).parent


def ph(text):
    """Placeholder: info we don't have yet."""
    return f'<em class="ph">[{text}]</em>'


PHONE = ph("(555) 555-0100")
EMAIL = ph("info@carmencarefoundation.org")
ADDRESS = ph("Mailing address, City, ST 00000")
EIN = ph("XX-XXXXXXX")
GIVEBUTTER = "#givebutter"  # replace with the real Givebutter campaign link

NAV = [
    ("index.html", "Home"),
    ("mission.html", "Our Mission"),
    ("how-we-help.html", "How We Help"),
    ("stories.html", "Stories of Hope"),
    ("get-help.html", "Get Help"),
]

ICONS = {
    "nerve": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a5 5 0 0 0-5 5c0 2 1 3 1 5v2h8v-2c0-2 1-3 1-5a5 5 0 0 0-5-5z"/><path d="M9 21h6M10 18h4"/><path d="M12 8v3M10 10l2 1 2-1"/></svg>',
    "star": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.4 6.8 19.1l1-5.8L3.5 9.2l5.9-.9z"/></svg>',
    "family": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="7" cy="6" r="2.5"/><circle cx="17" cy="6" r="2.5"/><circle cx="12" cy="11" r="2"/><path d="M3 20v-5a4 4 0 0 1 8 0M13 20v-5a4 4 0 0 1 8 0M9.5 20v-2a2.5 2.5 0 0 1 5 0v2"/></svg>',
    "hand": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 7.5C10.5 5 6.5 5.5 6.5 8.7c0 2.6 3.2 4.6 5.5 6.3 2.3-1.7 5.5-3.7 5.5-6.3 0-3.2-4-3.7-5.5-1.2z"/><path d="M2 21l4-3h6l5-3"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M5 3h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A18 18 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6M9 13h8M9 17h8"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
    "care": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 21s-8-4.5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6.5-8 11-8 11z"/><path d="M12 9v6M9 12h6"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>',
}


def icon(name, color):
    return f'<div class="icon {color}">{ICONS[name]}</div>'


def page(filename, title, body):
    links = "\n".join(
        f'<a href="{href}"{" class=\"active\"" if href == filename else ""}>{label}</a>'
        for href, label in NAV
    )
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title} | Carmen Care Foundation</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lato:wght@400;700&family=Lora:ital@0;1&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html"><span>CARMEN CARE<small>FOUNDATION</small></span></a>
    <button class="menu-toggle" onclick="document.querySelector('nav.main').classList.toggle('open')">Menu</button>
    <nav class="main">
{links}
<a class="btn" href="donate.html">Donate</a>
    </nav>
  </div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="cols">
      <div>
        <div class="logo-box"><img src="assets/logo.png" alt="Carmen Care Foundation"></div>
        <p>Offering hope for physical and mental health to those in need.</p>
      </div>
      <div>
        <h4>Explore</h4>
        <a href="mission.html">Our Mission</a>
        <a href="how-we-help.html">How We Help</a>
        <a href="stories.html">Stories of Hope</a>
        <a href="get-help.html">Get Help</a>
        <a href="donate.html">Donate</a>
      </div>
      <div>
        <h4>Foundation</h4>
        <a href="contact.html">Contact</a>
        <a href="financials.html">Financials &amp; Transparency</a>
        <a href="privacy.html">Privacy Policy</a>
      </div>
      <div>
        <h4>Reach Us</h4>
        <p>{PHONE}<br>{EMAIL}<br>{ADDRESS}</p>
      </div>
    </div>
    <div class="legal">
      <span>Carmen Care Foundation is a 501(c)(3) nonprofit organization. EIN {EIN}. Donations are tax-deductible to the extent allowed by law.</span>
      <span>&copy; 2026 Carmen Care Foundation</span>
    </div>
  </div>
</footer>
<div class="proto-bar">PROTOTYPE v1 <button onclick="document.body.classList.toggle('clean')">Toggle placeholders</button><a href="v2/index.html" style="background:#fff;color:#01284A;border-radius:999px;padding:7px 14px;text-decoration:none">See v2</a></div>
</body>
</html>
"""
    (OUT / filename).write_text(html)


def title_banner(eyebrow, h1, sub):
    return f"""<section class="page-title"><div class="wrap">
<span class="eyebrow">{eyebrow}</span>
<h1>{h1}</h1>
<p>{sub}</p>
</div></section>"""


def donate_band(h2="Help someone take the next step.",
                p="Your gift can help a person in pain afford an appointment they&rsquo;ve been putting off, a family get support for their child, or a veteran meet with someone who understands what they&rsquo;re carrying."):
    return f"""<section class="strip tight navy"><div class="wrap split">
<div>
<span class="eyebrow">Make a difference</span>
<h2>{h2}</h2>
<p>{p}</p>
</div>
<div class="btn-row" style="justify-content:flex-end">
<a class="btn" href="donate.html">Donate Now</a>
<a class="btn light" href="financials.html">See Our Financials</a>
</div>
</div></section>"""


# ====================================================================== HOME
page("index.html", "Home", f"""
<section class="hero-intro"><div class="wrap">
<img src="assets/logo.png" alt="Carmen Care Foundation logo">
<div>
<h1 class="tagline">Helping people access care when they need it most.</h1>
<p class="lead">Carmen Care Foundation helps people living with trigeminal neuralgia and other neurological conditions, as well as veterans, children, and families facing financial hardship, access physical and mental health support through qualified providers.</p>
</div>
</div></section>

<section class="hero-panel"><div class="wrap">
<img class="hero-img" src="assets/hero-temp.jpg" alt="A smiling group of veterans, parents, children, grandparents, and a dog">
<div class="hero-actions">
<a class="btn" href="donate.html">Donate</a>
<a class="btn light" href="get-help.html">Get Help</a>
<a class="btn ghost" style="color:#fff;border-color:#fff" href="mission.html">Our Mission</a>
<p>Need assistance now? Call {PHONE}</p>
</div>
</div></section>

<section class="strip white"><div class="wrap cost-split">
<div>
<span class="eyebrow">Why we exist</span>
<h2>When the cost of care stands in the way</h2>
<ul class="vignette-list">
<li><b>A family</b> may finally find a provider who understands their child&rsquo;s needs and still be unable to afford the visits.</li>
<li><b>Someone living with severe facial pain</b> may have already spent much of their savings looking for relief.</li>
<li><b>A veteran</b> may be ready to reach out for support and find that the cost puts it out of reach.</li>
</ul>
</div>
<aside class="answer-panel">
<p class="big">Carmen Care Foundation helps eligible individuals and families <span>cover the cost of care.</span></p>
<p>Donations and grants can help pay for an initial visit or support a series of visits when ongoing care is needed.</p>
<a class="btn" href="how-we-help.html">See how we help</a>
</aside>
</div></section>

<section class="strip"><div class="wrap serve-split">
<div class="serve-head">
<span class="eyebrow">Who we serve</span>
<h2>Care should not depend on what you can afford.</h2>
<p>Three groups are at the heart of our work. Choose one to see what support can look like.</p>
</div>
<div class="serve-list">
<a class="serve" href="how-we-help.html#tn">{icon("nerve","green")}<div><h3>People Living with Neurological Conditions</h3><p>We help people living with trigeminal neuralgia, Parkinson&rsquo;s disease, and other neurological conditions access care and support suited to their needs.</p></div><span class="go">&rarr;</span></a>
<a class="serve" href="how-we-help.html#families">{icon("family","sun")}<div><h3>Children &amp; Families</h3><p>We help families access individualized support for autistic children, children facing emotional challenges, and children who have been adopted, as well as counseling and support for parents and caregivers.</p></div><span class="go">&rarr;</span></a>
<a class="serve" href="how-we-help.html#veterans">{icon("star","navy")}<div><h3>Veterans</h3><p>We help veterans facing persistent pain, trauma, or emotional distress access physical and mental health support through qualified providers.</p></div><span class="go">&rarr;</span></a>
</div>
</div></section>

<section class="strip white"><div class="wrap">
<div class="center narrow"><span class="eyebrow">Getting help is simple</span><h2>Three steps to support</h2></div>
<div class="grid g3 steps" style="margin-top:36px">
<div class="step"><h3>Get the application</h3><p>Download and print the form, or call us and we will mail one to you.</p></div>
<div class="step"><h3>Mail it in</h3><p>Fill it out and send it to us by mail with any requested documents.</p></div>
<div class="step"><h3>Get connected to care</h3><p>Our team reviews your application and follows up with next steps.</p></div>
</div>
<div class="center" style="margin-top:30px"><a class="btn navy" href="get-help.html">Start Here</a></div>
</div></section>

<section class="strip green"><div class="wrap split">
<div class="photo">{ph("Photo: Lee back on the ice, or Leslie and Lee (with permission)")}</div>
<div>
<span class="eyebrow">Why this is personal</span>
<p class="quote">&ldquo;Lee&rsquo;s grandparents gave her family a way forward when the cost of care stood in the way.&rdquo;</p>
<p>Carmen Care Foundation exists to help make that same kind of support possible for someone else.</p>
<a class="btn ghost" href="mission.html#personal">Read Lee&rsquo;s Story</a>
</div>
</div></section>

{donate_band()}
""")

# =================================================================== MISSION
board = "\n".join(
    f'<div class="card center"><div class="photo round">Headshot</div><h3>{ph("Full Name")}</h3><p class="eyebrow" style="margin-bottom:.6em">{role}</p><p>{ph("Two or three sentences about this board member and why they serve.")}</p></div>'
    for role in ["President", "Vice President", "Treasurer", "Secretary", "Board Member", "Board Member"]
)
page("mission.html", "Our Mission", f"""
{title_banner("Our mission statement", "Offering hope for physical and mental health to those in need.", "We relieve suffering and improve quality of life by expanding access to care.").replace('class="page-title"', 'class="page-title mission-title"')}

<section class="strip white"><div class="wrap">
<div class="goal-block">
<span class="eyebrow">Our goal</span>
<p class="goal-lead">Carmen Care Foundation exists to relieve suffering and improve quality of life for individuals experiencing</p>
<div class="goal-three"><span>Emotional trauma</span><span>Severe neurological pain</span><span>Complex chronic conditions</span></div>
<p class="goal-tail">by expanding access to therapeutic, non-invasive, integrative interventions, support, education, and charitable care.</p>
</div>
<div class="vision">
<div class="vision-head">
<span class="eyebrow">Our vision</span>
<h2>Who we exist to serve</h2>
<p>The Foundation serves underserved populations, including:</p>
</div>
<ul class="vision-groups">
<li>Children and families impacted by traumatic mental health histories or autism spectrum-related challenges</li>
<li>Individuals affected by trigeminal neuralgia</li>
<li>Veterans experiencing chronic pain or service-related neurological conditions</li>
<li>Individuals living with rare or difficult-to-treat neurological and pain-based disorders</li>
</ul>
</div>
<div class="vision-how">
<p class="how-label">Through</p>
<ul><li>Charitable assistance</li><li>Public education</li><li>Research initiatives</li><li>Therapeutic activities</li></ul>
<p class="how-end">the Foundation works to provide hope, support, and access to care for those who lack financial or medical resources.</p>
</div>
</div></section>

<section id="personal" class="strip"><div class="wrap split">
<div>
<span class="eyebrow">Our story</span>
<h2>Why this is personal</h2>
<p>When Leslie Carmen&rsquo;s daughter Lee was 17, trigeminal neuralgia brought her life to a standstill. The facial pain was so severe that she couldn&rsquo;t go to school, spent entire days in bed, and had to give up hockey, the sport she loved. When the family finally found care they hoped might help, they had no way to pay for it.</p>
<p>Lee&rsquo;s grandparents stepped in and covered the cost of her treatments. Leslie believes their generosity saved her daughter&rsquo;s life. She still remembers the joy of seeing Lee back on the ice. She also remembers the helplessness she felt before her parents stepped in, when something that might help her daughter was within reach and she couldn&rsquo;t afford it.</p>
<p>That experience helped shape Leslie&rsquo;s commitment to Carmen Care Foundation, where she serves as vice president. She wants families who don&rsquo;t have someone they can call for financial help to have somewhere to turn.</p>
</div>
<div class="photo">{ph("Photo: Lee back on the ice, or Leslie and Lee (with permission)")}</div>
</div></section>

<section class="strip green"><div class="wrap narrow">
<span class="eyebrow">Our work</span>
<h2>How we put our mission into practice</h2>
<p>Donations and grants help the Foundation cover eligible care costs through qualified providers. That assistance can help someone afford a first appointment or continue with a series of visits when ongoing support is needed. Depending on the person&rsquo;s needs, it may help a veteran access trauma-informed counseling, a family find individualized support for an autistic child, or someone living with severe facial pain get to an appointment they&rsquo;ve been putting off.</p>
<p>As the program grows, we aim to track how many people receive help, how much financial assistance we award, and what kinds of care that assistance makes accessible. Those measures will help us show donors and grant partners what their support made possible and understand where people still face barriers to care.</p>
<p class="quote center" style="margin-top:30px">Lee&rsquo;s grandparents gave her family a way forward when the cost of care stood in the way. Carmen Care Foundation exists to help make that same kind of support possible for someone else.</p>
</div></section>

<section class="strip sky"><div class="wrap">
<div class="center narrow"><span class="eyebrow">Leadership</span><h2>Board of Directors</h2><p>Our volunteer board guides the Foundation and keeps it accountable to the people it serves.</p></div>
<div class="grid g3" style="margin-top:36px">
{board}
</div>
</div></section>

{donate_band()}
""")

# ================================================================ HOW WE HELP
def help_block(anchor, eyebrow, h2, intro, bullets, photo, bg, flip):
    lis = "".join(f"<li>{b}</li>" for b in bullets)
    return f"""<section id="{anchor}" class="strip {bg}"><div class="wrap split{' flip' if flip else ''}">
<div class="photo">{photo}</div>
<div>
<span class="eyebrow">{eyebrow}</span>
<h2>{h2}</h2>
<p>{intro}</p>
<ul class="check">{lis}</ul>
<a class="btn" href="get-help.html">Apply for Assistance</a>
</div>
</div></section>"""


page("how-we-help.html", "How We Help", f"""
{title_banner("How We Help", "Helping you reach the care you need.", "We help people access physical and mental health support through qualified providers. Here is who we serve and what that support can look like.")}
{help_block("tn", "Neurological Conditions", "Relief from pain should be within reach.",
    "We help people living with trigeminal neuralgia, Parkinson&rsquo;s disease, and other neurological conditions access care and support suited to their needs.",
    ["Care for trigeminal neuralgia, Parkinson&rsquo;s disease, and other neurological conditions", "Help paying for a first appointment", "Support for a series of visits when ongoing care is needed"],
    "Photo or illustration", "white", False)}
{help_block("families", "Children &amp; Families", "Support for kids and the people who love them.",
    "When a child needs care, the whole family feels it. We help families access support suited to their child.",
    ["Individualized support for autistic children", "Support for children facing emotional challenges and children who have been adopted", "Counseling and support for parents and caregivers"],
    "Photo: parent and child", "green", True)}
{help_block("veterans", "Veterans", "Care for those who served.",
    "We help veterans facing persistent pain, trauma, or emotional distress access physical and mental health support through qualified providers.",
    ["Trauma-informed counseling", "Support for persistent pain, trauma, or emotional distress", "Help with a first visit or ongoing care"],
    "Photo: veteran", "white", False)}
<section id="hardship" class="strip sky"><div class="wrap narrow center">
{icon("hand","navy").replace('class="icon navy"', 'class="icon navy" style="margin:0 auto 16px"')}
<span class="eyebrow">Financial Hardship</span>
<h2>Cost should never be the reason someone goes without care.</h2>
<p>Carmen Care Foundation helps eligible individuals and families cover the cost of care. Donations and grants can help pay for an initial visit or support a series of visits when ongoing care is needed. {ph("Add any income guidelines or documentation needed, if applicable.")}</p>
<div class="btn-row" style="justify-content:center"><a class="btn navy" href="get-help.html">See If You Qualify</a></div>
</div></section>
{donate_band()}
""")

# =================================================================== STORIES
stories = "\n".join(
    f'<div class="card"><div class="photo" style="min-height:200px;margin-bottom:20px">Photo (with permission)</div><span class="eyebrow">{cat}</span><p class="quote" style="font-size:1.1rem">&ldquo;{ph("Short story or quote, two to four sentences.")}&rdquo;</p><p class="quote-by">{ph("First name, City")}</p></div>'
    for cat in ["Neurological Conditions", "Children &amp; Families", "Veterans"]
)
page("stories.html", "Stories of Hope", f"""
{title_banner("Stories of Hope", "What access to care can mean.", "Real stories from people and families the Foundation has helped, shared with their permission.")}

<section class="strip green"><div class="wrap split">
<div class="photo" style="min-height:380px">Featured story photo</div>
<div>
<span class="eyebrow">Featured story</span>
<h2>{ph("Story headline")}</h2>
<p>{ph("A longer featured story, three or four short paragraphs. What was the challenge, how did the Foundation help, and what changed?")}</p>
<p class="quote-by">{ph("First name, City")}</p>
</div>
</div></section>

<section class="strip"><div class="wrap">
<div class="grid g3">
{stories}
</div>
</div></section>

<section class="strip white tight"><div class="wrap narrow center">
<h2>Have a story to share?</h2>
<p>If the Foundation has made a difference for you or your family, we would love to hear from you. We only share stories with written permission, and you can choose to use only your first name.</p>
<a class="btn navy" href="contact.html">Share Your Story</a>
</div></section>
{donate_band()}
""")

# =================================================================== GET HELP
page("get-help.html", "Get Help", f"""
{title_banner("Get Help", "We are here to help.", "Learn who is eligible, what assistance may cover, and how to apply. You can apply by mail, and we are happy to mail you a form.")}

<section class="strip white tight"><div class="wrap">
<div class="callout split">
<div>
<span class="eyebrow">Prefer to talk to someone?</span>
<h2 style="margin-bottom:.2em">Call us</h2>
<a class="phone-big" href="tel:">{PHONE}</a>
<p style="margin:0">Call to ask questions or to have an application mailed to you. {ph("Hours, e.g. Mon to Fri, 9am to 5pm")}</p>
</div>
<div class="center"><a class="btn" href="#apply">Download the Application</a></div>
</div>
</div></section>

<section class="strip"><div class="wrap grid g2">
<div class="card top-green">
{icon("shield","green")}
<h2>Who is eligible</h2>
<ul class="check">
<li>{ph("Eligibility rule, e.g. lives in [state or area]")}</li>
<li>{ph("Eligibility rule, e.g. veteran, child or family, or person living with trigeminal neuralgia, Parkinson&rsquo;s disease, or another neurological condition")}</li>
<li>{ph("Eligibility rule, e.g. income or financial hardship guideline")}</li>
<li>{ph("Eligibility rule")}</li>
</ul>
</div>
<div class="card top-sun">
{icon("care","sun")}
<h2>What assistance may cover</h2>
<ul class="check">
<li>An initial visit with a qualified provider</li>
<li>A series of visits when ongoing care is needed</li>
<li>Physical and mental health support, such as trauma-informed counseling</li>
</ul>
<p style="font-size:.92rem;color:var(--muted)">Assistance depends on available funds and is not guaranteed.</p>
</div>
</div></section>

<section id="apply" class="strip white"><div class="wrap">
<div class="center narrow"><span class="eyebrow">How to apply</span><h2>Apply by mail in three steps</h2></div>
<div class="grid g3 steps" style="margin:36px 0 44px">
<div class="step"><h3>Download and print</h3><p>Download the application below, or call {PHONE} and we will mail one to you.</p></div>
<div class="step"><h3>Fill it out</h3><p>Complete every section and include any documents the form asks for.</p></div>
<div class="step"><h3>Mail it to us</h3><p>Send your completed application to:<br><strong>Carmen Care Foundation</strong><br>{ADDRESS}</p></div>
</div>
<div class="narrow">
<a class="doc" href="#"><span class="pdf">PDF</span><div><strong>Assistance Application</strong><span class="sub">{ph("Name of form")} &middot; Print, fill out, and mail</span></div><span class="dl">Download &darr;</span></a>
<a class="doc" href="#"><span class="pdf">PDF</span><div><strong>{ph("Second form, if any, e.g. Provider Information Form")}</strong><span class="sub">Print, fill out, and mail</span></div><span class="dl">Download &darr;</span></a>
<p style="font-size:.92rem;color:var(--muted);margin-top:16px">Questions about the application? Call {PHONE} or email {EMAIL}.</p>
</div>
</div></section>
""")

# ===================================================================== DONATE
page("donate.html", "Donate", f"""
{title_banner("Donate", "Your gift opens the door to care.", "Give once or give monthly. Every dollar helps someone reach the physical or mental health support they need.")}

<section class="strip"><div class="wrap">
<div class="center narrow"><span class="eyebrow">Where your gift goes</span><h2>What donations help fund</h2></div>
<div class="grid g3" style="margin-top:36px">
<div class="card top-green">{icon("care","green")}<h3>Access to care</h3><p>Help paying for visits with qualified physical and mental health providers.</p></div>
<div class="card top-sun">{icon("nerve","sun")}<h3>Specialist treatment</h3><p>Support for people facing costly care for trigeminal neuralgia, Parkinson&rsquo;s disease, and other neurological conditions.</p></div>
<div class="card top-navy">{icon("family","navy")}<h3>Families and veterans</h3><p>Assistance for veterans, children, and families when cost stands in the way.</p></div>
</div>
</div></section>

<section id="givebutter" class="strip white"><div class="wrap narrow">
<div class="embed">
<span class="eyebrow">Givebutter donation form goes here</span>
<h2>Make a gift</h2>
<div class="tabs"><span class="on">One-time</span><span>Monthly</span></div>
<div class="amounts"><span>$25</span><span class="on">$50</span><span>$100</span><span>$250</span></div>
<a class="btn" href="{GIVEBUTTER}">Donate with Givebutter</a>
<p style="font-size:.85rem;color:var(--muted);margin:16px 0 0">In Wix: embed the Givebutter widget here, or use a button linking to the Givebutter campaign page.</p>
</div>
</div></section>

<section class="strip green"><div class="wrap grid g2">
<div>
<h3>Other ways to give</h3>
<p>Prefer to give by check? Make it payable to <strong>Carmen Care Foundation</strong> and mail it to:<br>{ADDRESS}</p>
</div>
<div>
<h3>Give with confidence</h3>
<p>Carmen Care Foundation is a 501(c)(3) nonprofit, EIN {EIN}. Your donation is tax-deductible to the extent allowed by law. Our IRS documents and annual filings are public.</p>
<a class="btn ghost" href="financials.html">Financials &amp; Transparency</a>
</div>
</div></section>
""")

# ================================================================= FINANCIALS
page("financials.html", "Financials & Transparency", f"""
{title_banner("Financials &amp; Transparency", "See who you are giving to.", "We believe donors deserve to know how the Foundation is organized and how it uses its funds. Our public documents are below.")}

<section class="strip"><div class="wrap narrow">
<span class="eyebrow">IRS recognition</span>
<h2>501(c)(3) status</h2>
<p>Carmen Care Foundation is recognized by the IRS as a tax-exempt 501(c)(3) public charity. EIN {EIN}.</p>
<a class="doc" href="#"><span class="pdf">PDF</span><div><strong>IRS Determination Letter</strong><span class="sub">501(c)(3) recognition</span></div><span class="dl">View &darr;</span></a>
<a class="doc" href="#"><span class="pdf">PDF</span><div><strong>IRS Name Change Confirmation</strong><span class="sub">From After Adoption Counseling, Inc. to Carmen Care Foundation</span></div><span class="dl">View &darr;</span></a>
<a class="doc" href="#"><span class="pdf">PDF</span><div><strong>Application for Exemption</strong><span class="sub">{ph("Form 1023 or 1023-EZ")}</span></div><span class="dl">View &darr;</span></a>
<p style="font-size:.92rem;color:var(--muted)">Carmen Care Foundation was formerly known as After Adoption Counseling, Inc. Some earlier documents use that name.</p>
</div></section>

<section class="strip white"><div class="wrap narrow">
<span class="eyebrow">Annual filings</span>
<h2>Form 990 filings</h2>
<p>Public copies of our most recent annual returns filed with the IRS.</p>
<a class="doc" href="#"><span class="pdf">PDF</span><div><strong>Form {ph("990 / 990-EZ")}: {ph("2025")}</strong><span class="sub">Public copy</span></div><span class="dl">View &darr;</span></a>
<a class="doc" href="#"><span class="pdf">PDF</span><div><strong>Form {ph("990 / 990-EZ")}: {ph("2024")}</strong><span class="sub">Public copy</span></div><span class="dl">View &darr;</span></a>
<a class="doc" href="#"><span class="pdf">PDF</span><div><strong>Form {ph("990 / 990-EZ")}: {ph("2023")}</strong><span class="sub">Public copy, filed under the name After Adoption Counseling, Inc.</span></div><span class="dl">View &darr;</span></a>
</div></section>

<section class="strip sky tight"><div class="wrap narrow center">
{icon("mail","navy").replace('class="icon navy"', 'class="icon navy" style="margin:0 auto 16px;background:#fff"')}
<h2>Questions about our financials?</h2>
<p>Email {EMAIL} to ask a question or request a copy of any document.</p>
</div></section>
""")

# ==================================================================== CONTACT
page("contact.html", "Contact", f"""
{title_banner("Contact", "We would love to hear from you.", "Questions, stories, or partnership ideas. Reach out any way that works for you.")}

<section class="strip"><div class="wrap split" style="align-items:start">
<div>
<div class="card" style="margin-bottom:18px;display:flex;gap:18px;align-items:center">{icon("phone","green").replace('margin-bottom:16px','')}<div><h3 style="margin:0">Phone</h3>{PHONE}</div></div>
<div class="card" style="margin-bottom:18px;display:flex;gap:18px;align-items:center">{icon("mail","sun")}<div><h3 style="margin:0">Email</h3>{EMAIL}</div></div>
<div class="card" style="display:flex;gap:18px;align-items:center">{icon("doc","navy")}<div><h3 style="margin:0">Mail</h3>Carmen Care Foundation<br>{ADDRESS}</div></div>
</div>
<div class="card form">
<h2>Send a message</h2>
<p style="font-size:.9rem;color:var(--muted)">In Wix: use the built-in Contact Form, it emails Leslie automatically.</p>
<label>Name</label><input>
<label>Email</label><input>
<label>Phone (optional)</label><input>
<label>Message</label><textarea></textarea>
<a class="btn" href="#">Send Message</a>
</div>
</div></section>
""")

# ==================================================================== PRIVACY
page("privacy.html", "Privacy Policy", f"""
{title_banner("Privacy Policy", "Your privacy matters to us.", "Last updated: " + ph("Month Day, Year"))}

<section class="strip white"><div class="wrap narrow">
<p><em class="ph">DRAFT starter text. Have Leslie or the board review before publishing.</em></p>
<h3>Information we collect</h3>
<p>We collect information you choose to give us, such as your name, email, phone number, and message when you contact us, and the information you provide on an assistance application.</p>
<h3>How we use it</h3>
<p>We use your information only to respond to you, review applications for assistance, and process donations. We do not sell, rent, or trade your personal information.</p>
<h3>Donations</h3>
<p>Online donations are processed securely by Givebutter. We do not store your card details. See Givebutter's privacy policy for how they handle payment information.</p>
<h3>Applications and health information</h3>
<p>Information on assistance applications is kept confidential and shared only with those who need it to review your request.</p>
<h3>Stories</h3>
<p>We only share a personal story, photo, or name with written permission.</p>
<h3>Website</h3>
<p>Our website is hosted by Wix, which may use cookies to keep the site working and to understand site traffic.</p>
<h3>Contact</h3>
<p>Questions about this policy? Email {EMAIL}.</p>
</div></section>
""")

print("Built:", ", ".join(sorted(p.name for p in OUT.glob("*.html"))))
