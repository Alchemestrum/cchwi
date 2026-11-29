#!/usr/bin/env python3
"""v2 "The Path": Carmen Care Foundation redesign prototype.

Edit content below, then run:  python3 build.py
Yellow-highlighted text = placeholder Leslie still needs to supply.
"""
import sys
from pathlib import Path

# python3 build.py      -> v2 (this folder)
# python3 build.py v3   -> v3 "Floral Portrait" (../v3): same content, own hero, fonts, colors
V3 = len(sys.argv) > 1 and sys.argv[1] == "v3"
OUT = Path(__file__).parent.parent / "v3" if V3 else Path(__file__).parent
OUT.mkdir(exist_ok=True)


def ph(t):
    return f'<em class="ph">[{t}]</em>'


PHONE = "(555) 555-0100"          # replace with the Foundation's real number
PHONE_T = ph(PHONE)
EMAIL = ph("info@carmencarefoundation.org")
ADDRESS = ph("Mailing address, City, ST 00000")
EIN = ph("XX-XXXXXXX")
HERO = "../assets/hero-temp.jpg"

NAV = [("index.html", "Home"), ("mission.html", "Our Mission"), ("how-we-help.html", "How We Help"),
       ("stories.html", "Stories of Hope"), ("get-help.html", "Get Help"), ("donate.html", "Donate")]

# winding path between the three steps (matches the logo's path)
TRAIL_STEPS = ('<svg class="trail" viewBox="0 0 100 570" preserveAspectRatio="none" aria-hidden="true">'
               '<path d="M57 28 C3 28, 3 125, 3 218 C57 218, 57 315, 57 408" fill="none" stroke="#86A524" stroke-width="5" '
               'stroke-linecap="round" stroke-dasharray="2 14" vector-effect="non-scaling-stroke"/></svg>')
# path rising to a sunrise, used in inner page headers
TRAIL_HEAD = ('<svg class="trail" viewBox="0 0 400 300" preserveAspectRatio="xMaxYMid meet" aria-hidden="true">'
              '<path d="M10 300 C140 270, 60 190, 190 165 S330 120, 330 70" fill="none" stroke="#86A524" '
              'stroke-width="22" stroke-linecap="round" opacity=".55"/>'
              '<circle cx="330" cy="62" r="34" fill="#EDA64B" opacity=".8"/>'
              '<g stroke="#EDA64B" stroke-width="6" stroke-linecap="round" opacity=".8">'
              '<line x1="330" y1="10" x2="330" y2="-10"/><line x1="372" y1="28" x2="388" y2="14"/>'
              '<line x1="288" y1="28" x2="272" y2="14"/><line x1="384" y1="62" x2="400" y2="62"/>'
              '<line x1="276" y1="62" x2="260" y2="62"/></g></svg>')
if V3:  # rose dotted trail, eucalyptus path, gold sun
    TRAIL_STEPS = TRAIL_STEPS.replace("#86A524", "#D98AA3")
    TRAIL_HEAD = TRAIL_HEAD.replace("#86A524", "#7DB39A").replace("#EDA64B", "#D4AE55")

if V3:
    FONTS = ("https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600"
             "&family=Great+Vibes&family=Montserrat:wght@700;800&family=Nunito+Sans:wght@400;600;700;800&display=swap")
    CSS = '<link rel="stylesheet" href="../v2/style.css">\n<link rel="stylesheet" href="v3.css">'
    PROTO = ("<div class=\"proto\">PROTOTYPE v3 <button onclick=\"document.body.classList.toggle('clean')\">Toggle placeholders</button>"
             "<a href=\"../v2/index.html\">See v2</a><a href=\"../index.html\">See v1</a></div>")
else:
    FONTS = ("https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400"
             "&family=Montserrat:wght@700;800&family=Nunito+Sans:wght@400;600;700;800&display=swap")
    CSS = '<link rel="stylesheet" href="style.css">'
    PROTO = """<div class="proto">PROTOTYPE v2 <button onclick="document.body.classList.toggle('clean')">Toggle placeholders</button><button class="alt-btn" onclick="ccfAlt(!document.body.classList.contains('alt'))">Alt colors</button><a href="../v3/index.html">See v3</a><a href="../index.html">See v1</a></div>
<script>
/* Alt color test: emerald + pink, Donate door on the left. Remembered across pages; ?alt=1 / ?alt=0 in the URL sets it. */
function ccfAlt(on) { document.body.classList.toggle('alt', on); try { localStorage.setItem('ccfAlt', on ? '1' : '0'); } catch (e) {} }
(function () { var q = new URLSearchParams(location.search).get('alt'); var on = q !== null ? q === '1' : (function () { try { return localStorage.getItem('ccfAlt') === '1'; } catch (e) { return false; } })(); ccfAlt(on); })();
</script>"""


def page(fn, title, body):
    links = "".join(f'<a href="{h}"{" class=on" if h == fn else ""}>{l}</a>' for h, l in NAV)
    (OUT / fn).write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title} | Carmen Care Foundation</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
{CSS}
</head>
<body>
<header class="top"><div class="wrap">
  <a class="word" href="index.html"><b>CARMEN CARE</b><i>FOUNDATION</i></a>
  <button class="menu-btn" onclick="document.querySelector('nav.menu').classList.toggle('open')">Menu</button>
  <nav class="menu">{links}</nav>
  <a class="phone-pill" href="tel:">&#9742; {PHONE_T}</a>
</div></header>
<main>
{body}
</main>
<footer class="foot"><div class="wrap">
  <div class="cols">
    <div>
      <a href="index.html"><img class="logo-foot" src="../assets/logo.png" alt="Carmen Care Foundation"></a>
    </div>
    <div><h4>Find your way</h4>
      <a href="get-help.html">I need help</a><a href="donate.html">I want to help</a>
      <a href="mission.html">Our Mission</a><a href="stories.html">Stories of Hope</a></div>
    <div><h4>Foundation</h4>
      <a href="financials.html">Financials &amp; Transparency</a><a href="contact.html">Contact</a><a href="privacy.html">Privacy Policy</a></div>
    <div><h4>Talk to us</h4><p>{PHONE_T}<br>{EMAIL}<br>{ADDRESS}</p></div>
  </div>
  <div class="legal">Carmen Care Foundation is a 501(c)(3) nonprofit organization, EIN {EIN}. Donations are tax-deductible to the extent allowed by law. &copy; 2026 Carmen Care Foundation.</div>
</div></footer>
<nav class="quickbar"><a href="tel:">&#9742; Call</a><a href="get-help.html">Get Help</a><a class="give" href="donate.html">Donate</a></nav>
{PROTO}
</body>
</html>
""")


def head(kicker, h1, sub, bg=""):
    return f"""<section class="ph-head {bg}"><div class="wrap">
<span class="kicker">{kicker}</span>
<h1>{h1}</h1>
<p>{sub}</p>
</div>{TRAIL_HEAD}</section>"""


def closer(h2="Every gift opens a door.", p="Your donation helps a neighbor reach the physical or mental health care they could not afford on their own."):
    return f"""<section class="sec peach tight"><div class="wrap split">
<div><h2>{h2}</h2><p>{p}</p></div>
<div style="display:flex;gap:14px;flex-wrap:wrap;justify-content:flex-end">
<a class="btn" href="donate.html">Donate</a><a class="btn line" href="financials.html">See our financials</a></div>
</div></section>"""


# ============================================================ HOME
HOME_TOP = f"""
<section class="doors">
  <div class="door need">
    <span class="kicker">For individuals &amp; families</span>
    <h1>I need help.</h1>
    <p>Help reaching and paying for physical and mental health care. Apply by mail, or call and we will walk you through it.</p>
    <a class="btn navy" href="get-help.html">Get help &rarr;</a>
    <p class="small">Prefer to talk? Call <a href="tel:">{PHONE_T}</a></p>
    <div class="sun"></div>
  </div>
  <div class="door give">
    <span class="kicker">For donors &amp; supporters</span>
    <h1>I want to help.</h1>
    <p>Give once or monthly, and help a neighbor get care that cost would otherwise keep out of reach.</p>
    <a class="btn" href="donate.html">Donate &rarr;</a>
    <p class="small"><a href="mission.html">Read our story first</a></p>
    <div class="sun"></div>
  </div>
</section>
"""

HOME_REST = f"""
<div class="trust"><div class="wrap">
  <span>501(c)(3) public charity</span><span>EIN {EIN}</span><span>Our IRS filings are public</span>
  <a href="financials.html">See our financials &rarr;</a>
</div></div>

<section class="sec intro"><div class="wrap split">
  <div>
    <img class="logo-hero" src="../assets/logo.png" alt="Carmen Care Foundation: offering hope for physical and mental health to those in need">
    <p class="statement">Carmen Care Foundation helps people living with <b>trigeminal neuralgia</b> and other neurological disorders, as well as <b>veterans</b>, <b>children, and families</b> facing financial hardship, access physical and mental health support through qualified providers.</p>
  </div>
  <img class="big-photo" src="{HERO}" alt="Veterans, parents, grandparents, and children smiling together">
</div></section>

<section class="sec white"><div class="wrap">
  <span class="kicker">Who we help</span>
  <h2>Care should not depend on what you can afford.</h2>
  <div class="who">
    <a href="how-we-help.html#tn"><h3>Trigeminal neuralgia</h3><p>And other neurological disorders that cause severe, costly-to-treat pain.</p><span class="arrow">&rarr;</span></a>
    <a href="how-we-help.html#veterans"><h3>Veterans</h3><p>Helping those who served reach care for body and mind.</p><span class="arrow">&rarr;</span></a>
    <a href="how-we-help.html#families"><h3>Children &amp; families</h3><p>Access to care for kids and the people who love them.</p><span class="arrow">&rarr;</span></a>
    <a href="how-we-help.html#hardship"><h3>Financial hardship</h3><p>For anyone whose finances stand between them and treatment.</p><span class="arrow">&rarr;</span></a>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="narrow center"><span class="kicker">The path to care</span><h2>Getting help, <em class="soft">one step at a time.</em></h2></div>
  <div class="path-steps">
    {TRAIL_STEPS}
    <div class="step"><div class="dot">1</div><h3>Get the application</h3><p>Download and print it, or call {PHONE_T} and we will mail one to you.</p></div>
    <div class="step"><div class="dot">2</div><h3>Mail it to us</h3><p>Fill it out and send it in with any documents the form asks for.</p></div>
    <div class="step"><div class="dot">3</div><h3>Get connected to care</h3><p>We review your application and follow up with you about next steps.</p></div>
  </div>
  <div class="center" style="margin-top:50px"><a class="btn navy" href="get-help.html">Start here</a></div>
</div></section>

<section class="sec sage"><div class="wrap narrow center">
  <span class="kicker">Stories of hope</span>
  <p class="pull">&ldquo;{ph("A short quote from someone the Foundation helped, shared with permission.")}&rdquo;</p>
  <p class="pull-by">{ph("First name, City")}</p>
  <a class="btn line sm" href="stories.html">Read more stories</a>
</div></section>

{closer()}
"""

if V3:
    VALUE_ICONS = {
        "heart": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24 41S6 30 6 17a9 9 0 0 1 18-3 9 9 0 0 1 18 3c0 13-18 24-18 24z"/><path d="M11 24h8l3-5 4 10 3-5h8"/></svg>',
        "lotus": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24 38c-5-4-7-9-7-14s3-10 7-14c4 4 7 9 7 14s-2 10-7 14z"/><path d="M24 38c-8 0-15-4-18-11 5-1 10 0 13 3M24 38c8 0 15-4 18-11-5-1-10 0-13 3"/><path d="M8 41h32"/></svg>',
        "people": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="24" cy="15" r="5"/><circle cx="11" cy="19" r="4"/><circle cx="37" cy="19" r="4"/><path d="M14 38v-4a10 10 0 0 1 20 0v4M3 38v-3a8 8 0 0 1 10-7.5M45 38v-3a8 8 0 0 0-10-7.5"/></svg>',
        "ribbon": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M24 6c-5 0-8 4-8 8 0 6 8 14 13 24l6-4c-3-7-11-14-11-20M24 6c5 0 8 4 8 8 0 4-3 8-6 11M19 26c-3 4-5 8-6 12l6 4c1-3 3-7 6-10"/></svg>',
    }
    HOME_TOP = f"""
<section class="hero3">
  <div class="art" role="img" aria-label="A smiling family of veterans, parents, grandparents, children, and a golden retriever, framed by roses, hydrangeas, and green and gold ribbons">
    <img class="hero-logo" src="../assets/logo.png" alt="Carmen Care Foundation: offering hope for physical and mental health to those in need">
  </div>
  <div class="copy">
    <p class="script">Together,</p>
    <h1>we can create a healthier, hope-filled tomorrow.</h1>
    <svg class="flourish" viewBox="0 0 300 30" aria-hidden="true"><path d="M5 15 H125 M175 15 H295" stroke="#C9A24A" stroke-width="1.6" stroke-linecap="round"/><path d="M150 25 C138 16 132 10 138 5 C142 2 148 4 150 9 C152 4 158 2 162 5 C168 10 162 16 150 25 Z" fill="none" stroke="#C9A24A" stroke-width="1.8"/></svg>
    <div class="hero-btns">
      <a class="pill donate" href="donate.html"><span class="ic">&#9825;</span>Donate<span class="go">&rarr;</span></a>
      <a class="pill help" href="get-help.html"><span class="ic">&#10047;</span>Get Help<span class="go">&rsaquo;</span></a>
      <a class="pill mission" href="mission.html"><span class="ic">&#9734;</span>Our Mission<span class="go">&rsaquo;</span></a>
    </div>
    <p class="hero-call">Need help now? Call <a href="tel:">{PHONE_T}</a></p>
  </div>
</section>

<section class="values"><div class="wrap">
  <div class="val">{VALUE_ICONS["heart"]}<span>Healing<br>Support</span></div>
  <div class="val">{VALUE_ICONS["lotus"]}<span>Compassionate<br>Care</span></div>
  <div class="val">{VALUE_ICONS["people"]}<span>Stronger<br>Communities</span></div>
  <div class="val">{VALUE_ICONS["ribbon"]}<span>Hope for a<br>Brighter Future</span></div>
  <p class="val-tag">Because everyone deserves a chance to heal.</p>
</div></section>
"""
    # the hero already shows the logo and the family, so keep only the mission statement
    a = HOME_REST.index('<section class="sec intro">'); z = HOME_REST.index('</section>', a) + len('</section>')
    HOME_REST = HOME_REST[:a] + """<section class="sec statement-band"><div class="wrap narrow center">
  <span class="kicker">Our mission</span>
  <p class="statement">Carmen Care Foundation helps people living with <b>trigeminal neuralgia</b> and other neurological disorders, as well as <b>veterans</b>, <b>children, and families</b> facing financial hardship, access physical and mental health support through qualified providers.</p>
</div></section>""" + HOME_REST[z:]

page("index.html", "Home", HOME_TOP + HOME_REST)

# ============================================================ MISSION
people = "".join(
    f'<div class="person"><div class="photo round">Headshot</div><div class="role">{r}</div><h3>{ph("Full Name")}</h3><p>{ph("Two or three sentences about this person and why they serve.")}</p></div>'
    for r in ["President", "Vice President", "Treasurer", "Secretary", "Board Member", "Board Member"])
page("mission.html", "Our Mission", f"""
{head("Our mission", "Offering hope for physical and mental health.", "Why the Foundation exists, who we serve, and the people who lead it.")}

<section class="sec white"><div class="wrap split">
  <div>
    <span class="kicker">Why we exist</span>
    <h2>No one should go without care because of cost.</h2>
    <p>{ph("The story of how and why Carmen Care Foundation began. Who is Carmen? What moment made this personal?")}</p>
    <p>Today the Foundation helps people reach physical and mental health support through qualified providers, especially those who too often face the cost of care alone.</p>
  </div>
  <div class="photo">Photo: founder, or a meaningful family photo</div>
</div></section>

<section class="sec"><div class="wrap narrow">
  <span class="kicker">Who we serve</span>
  <h2>The people at the heart of our work</h2>
  <ul class="dots">
    <li><b>People living with neurological disorders,</b> including trigeminal neuralgia, which causes severe facial pain and can be hard and costly to treat.</li>
    <li><b>Veterans</b> who served our country and need help reaching physical or mental health care.</li>
    <li><b>Children and families</b> working to get the right care for one another.</li>
    <li><b>Individuals facing financial hardship</b> whose circumstances put treatment out of reach.</li>
  </ul>
</div></section>

<section class="sec white"><div class="wrap">
  <div class="narrow center"><span class="kicker">Leadership</span><h2>Board of Directors</h2>
  <p>Our volunteer board guides the Foundation and keeps it accountable to the people it serves.</p></div>
  <div class="board">{people}</div>
</div></section>
{closer()}
""")

# ============================================================ HOW WE HELP
def help_sec(anchor, kicker, h2, intro, items, photo, bg, flip):
    li = "".join(f"<li>{i}</li>" for i in items)
    return f"""<section id="{anchor}" class="sec {bg}"><div class="wrap split{' flip' if flip else ''}">
<div class="photo">{photo}</div>
<div><span class="kicker">{kicker}</span><h2>{h2}</h2><p>{intro}</p><ul class="dots">{li}</ul>
<a class="btn" href="get-help.html">Apply for help</a></div>
</div></section>"""


page("how-we-help.html", "How We Help", f"""
{head("How we help", "Helping you reach the care you need.", "We help people access physical and mental health support through qualified providers. Here is who we serve and what that can look like.")}
{help_sec("tn", "Trigeminal neuralgia", "Relief from pain should be within reach.",
          "Trigeminal neuralgia and other neurological disorders can make everyday life hard, and specialist care is costly. We help people connect with qualified providers and treatment.",
          [ph("Type of support, e.g. specialist visits"), ph("Type of support, e.g. treatment costs"), ph("Type of support")],
          "Photo or illustration", "white", False)}
{help_sec("veterans", "Veterans", "Care for those who served.",
          "Long waits, gaps in coverage, and cost can keep veterans from the care they need. We help close that gap.",
          [ph("Type of support, e.g. counseling or therapy"), ph("Type of support"), ph("Type of support")],
          "Photo: veteran", "", True)}
{help_sec("families", "Children &amp; families", "Support for kids and the people who love them.",
          "When a child or parent needs care, the whole family feels it. We help families get the support they need.",
          [ph("Type of support"), ph("Type of support"), ph("Type of support")],
          "Photo: parent and child", "white", False)}
<section id="hardship" class="sec sage"><div class="wrap narrow center">
  <span class="kicker">Financial hardship</span>
  <h2>Cost should never be the reason someone goes without care.</h2>
  <p>Across everyone we serve, we give special consideration to individuals and families facing financial hardship. {ph("Income guidelines or documents needed, if any.")}</p>
  <a class="btn navy" href="get-help.html">See if you qualify</a>
</div></section>
{closer()}
""")

# ============================================================ STORIES
def story(cat):
    return f'''<div style="padding:40px 0;border-bottom:1px solid var(--line)" class="split">
<div class="photo" style="min-height:300px">Photo (with permission)</div>
<div><span class="kicker">{cat}</span><p class="pull" style="font-size:1.7rem">&ldquo;{ph("Short story or quote, two to four sentences.")}&rdquo;</p><p class="pull-by">{ph("First name, City")}</p></div></div>'''


page("stories.html", "Stories of Hope", f"""
{head("Stories of hope", "What access to care can mean.", "Real stories from people and families the Foundation has helped, shared with their permission.", "")}
<section class="sec white"><div class="wrap">
  {story("Trigeminal neuralgia")}
  {story("Veterans").replace('class="split"', 'class="split flip"')}
  {story("Children &amp; families")}
</div></section>
<section class="sec sage tight"><div class="wrap narrow center">
  <h2>Have a story to share?</h2>
  <p>If the Foundation made a difference for you, we would love to hear it. We only share stories with written permission, and you can use just your first name.</p>
  <a class="btn navy" href="contact.html">Share your story</a>
</div></section>
""")

# ============================================================ GET HELP
page("get-help.html", "Get Help", f"""
{head("I need help", "We are here for you.", "Here is who we can help, what we may cover, and how to apply. If reading this is hard right now, just call. We will take it from there.", "peach")}

<section class="sec tight"><div class="wrap">
  <div class="callbox">
    <div><h2>Talk to a real person</h2>
      <a class="num" href="tel:">{PHONE_T}</a>
      <p style="margin:0">Ask questions, or ask us to mail you an application. {ph("Hours, e.g. Mon to Fri, 9am to 5pm")}</p></div>
    <div style="text-align:right"><a class="btn" href="#apply">Or download the application &darr;</a></div>
  </div>
</div></section>

<section class="sec white"><div class="wrap split" style="align-items:start">
  <div><span class="kicker">Who can apply</span><h2>You may be eligible if&hellip;</h2>
    <ul class="dots">
      <li>{ph("e.g. you live in [state or area]")}</li>
      <li>{ph("e.g. you are a veteran, a child or family, or living with trigeminal neuralgia or another neurological disorder")}</li>
      <li>{ph("e.g. you meet the financial hardship guideline")}</li>
    </ul></div>
  <div><span class="kicker">What we may cover</span><h2>Help can include&hellip;</h2>
    <ul class="dots">
      <li>{ph("e.g. visits with qualified physical health providers")}</li>
      <li>{ph("e.g. counseling or mental health services")}</li>
      <li>{ph("e.g. specialist care or treatment costs")}</li>
    </ul>
    <p style="font-size:.9rem;color:var(--muted)">Assistance depends on available funds and is not guaranteed.</p></div>
</div></section>

<section id="apply" class="sec"><div class="wrap">
  <div class="narrow center"><span class="kicker">How to apply</span><h2>Three steps, <em class="soft">all by mail.</em></h2></div>
  <div class="path-steps">
    {TRAIL_STEPS}
    <div class="step"><div class="dot">1</div><h3>Download and print</h3><p>Use the forms below, or call {PHONE_T} and we will mail one to you.</p></div>
    <div class="step"><div class="dot">2</div><h3>Fill it out</h3><p>Complete each section and include any documents the form asks for.</p></div>
    <div class="step"><div class="dot">3</div><h3>Mail it to us</h3><p><b>Carmen Care Foundation</b><br>{ADDRESS}</p></div>
  </div>
  <div class="narrow" style="margin-top:60px">
    <a class="doc" href="#"><span class="tag">PDF</span><div><b>Assistance Application</b><small>{ph("Name of form")} &middot; print, fill out, mail</small></div><span class="go">Download &darr;</span></a>
    <a class="doc" href="#"><span class="tag">PDF</span><div><b>{ph("Second form, if any")}</b><small>Print, fill out, mail</small></div><span class="go">Download &darr;</span></a>
  </div>
</div></section>
""")

# ============================================================ DONATE
page("donate.html", "Donate", f"""
{head("I want to help", "Every gift opens a door.", "Give once or monthly. Your gift helps someone reach physical or mental health care they could not afford alone.", "")}

<section class="sec sage"><div class="wrap split" style="align-items:start">
  <div>
    <span class="kicker">Where your gift goes</span>
    <h2>What donations help fund</h2>
    <ul class="dots">
      <li><b>Access to care:</b> help paying for visits with qualified physical and mental health providers.</li>
      <li><b>Specialist treatment:</b> support for costly care for trigeminal neuralgia and other neurological disorders.</li>
      <li><b>Veterans and families:</b> help when cost stands between them and care.</li>
    </ul>
    <p style="font-size:.95rem">{ph("Later: a line like 'Last year, 40 neighbors received $25,000 in care.'")}</p>
  </div>
  <div class="give-box">
    <span class="kicker">Givebutter form goes here</span>
    <div class="freq"><span class="on">One-time</span><span>Monthly</span></div>
    <div class="amts"><span>$25</span><span class="on">$50</span><span>$100</span><span>$250</span></div>
    <a class="btn" href="#">Donate with Givebutter</a>
    <p class="note">In Wix: embed the Givebutter widget here, or link this button to the Givebutter campaign page.</p>
  </div>
</div></section>

<section class="sec white"><div class="wrap split" style="align-items:start">
  <div><h3>Give with confidence</h3><p>Carmen Care Foundation is a 501(c)(3) nonprofit, EIN {EIN}. Your donation is tax-deductible to the extent allowed by law, and our IRS documents and annual filings are public.</p>
    <a class="btn line sm" href="financials.html">Financials &amp; Transparency</a></div>
  <div><h3>Prefer to give by check?</h3><p>Make it payable to <b>Carmen Care Foundation</b> and mail it to:<br>{ADDRESS}</p></div>
</div></section>
""")

# ============================================================ FINANCIALS
def doc(title, sub):
    return f'<a class="doc" href="#"><span class="tag">PDF</span><div><b>{title}</b><small>{sub}</small></div><span class="go">View &rarr;</span></a>'


page("financials.html", "Financials & Transparency", f"""
{head("Financials &amp; transparency", "See exactly who you are giving to.", "Donors deserve to know how the Foundation is organized and how it uses its funds. Our public documents are all here.")}
<section class="sec white"><div class="wrap narrow">
  <span class="kicker">IRS recognition</span><h2>501(c)(3) status</h2>
  <p>Carmen Care Foundation is recognized by the IRS as a tax-exempt 501(c)(3) public charity. EIN {EIN}.</p>
  {doc("IRS Determination Letter", "501(c)(3) recognition")}
  {doc("IRS Name Change Confirmation", "From After Adoption Counseling, Inc. to Carmen Care Foundation")}
  {doc("Application for Exemption", ph("Form 1023 or 1023-EZ"))}
  <p style="font-size:.92rem;color:var(--muted);margin-top:18px">Carmen Care Foundation was formerly known as After Adoption Counseling, Inc. Some earlier documents use that name.</p>
</div></section>
<section class="sec"><div class="wrap narrow">
  <span class="kicker">Annual filings</span><h2>Form 990 filings</h2>
  <p>Public copies of our most recent annual returns filed with the IRS.</p>
  {doc("Form " + ph("990 / 990-EZ") + ": " + ph("2025"), "Public copy")}
  {doc("Form " + ph("990 / 990-EZ") + ": " + ph("2024"), "Public copy")}
  {doc("Form " + ph("990 / 990-EZ") + ": " + ph("2023"), "Public copy, filed as After Adoption Counseling, Inc.")}
</div></section>
<section class="sec sage tight"><div class="wrap narrow center">
  <h2>Questions about our financials?</h2>
  <p>Email {EMAIL} to ask a question or request a copy of any document.</p>
</div></section>
""")

# ============================================================ CONTACT
page("contact.html", "Contact", f"""
{head("Contact", "We would love to hear from you.", "Questions, stories, or ideas for working together. Reach out whatever way is easiest.")}
<section class="sec white"><div class="wrap split" style="align-items:start">
  <div>
    <span class="kicker">Call</span><p class="statement" style="font-size:2rem">{PHONE_T}</p>
    <span class="kicker">Email</span><p>{EMAIL}</p>
    <span class="kicker">Mail</span><p>Carmen Care Foundation<br>{ADDRESS}</p>
  </div>
  <div class="form">
    <h2>Send a message</h2>
    <p style="font-size:.9rem;color:var(--muted)">In Wix: use the built-in Contact Form.</p>
    <label>Name</label><input><label>Email</label><input><label>Phone (optional)</label><input>
    <label>Message</label><textarea></textarea>
    <a class="btn" href="#">Send message</a>
  </div>
</div></section>
""")

# ============================================================ PRIVACY
page("privacy.html", "Privacy Policy", f"""
{head("Privacy policy", "Your privacy matters to us.", "Last updated: " + ph("Month Day, Year"))}
<section class="sec white"><div class="wrap narrow">
<p><em class="ph">DRAFT starter text. Have Leslie or the board review before publishing.</em></p>
<h3>Information we collect</h3><p>We collect information you choose to give us, such as your name, email, phone number, and message when you contact us, and the information on an assistance application.</p>
<h3>How we use it</h3><p>We use your information only to respond to you, review applications, and process donations. We do not sell, rent, or trade personal information.</p>
<h3>Donations</h3><p>Online donations are processed securely by Givebutter. We never see or store your card details.</p>
<h3>Applications and health information</h3><p>Application information is kept confidential and shared only with those who need it to review your request.</p>
<h3>Stories</h3><p>We only share a personal story, photo, or name with written permission.</p>
<h3>Website</h3><p>Our website is hosted by Wix, which may use cookies to keep the site working and understand traffic.</p>
<h3>Contact</h3><p>Questions about this policy? Email {EMAIL}.</p>
</div></section>
""")

print("Built:", ", ".join(sorted(p.name for p in OUT.glob("*.html"))))
