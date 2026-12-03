"""Builds the Profit Hub Tax & Accounting website into ./site

Edit the CONTENT section below (team bios, testimonials, services), then run:
    python3 build.py
Everything in ./site is the finished website that goes to Vercel.
"""
import json, re, html
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "site"
SITE_URL = "https://profithubfargo.com"
NAME = "Profit Hub Tax & Accounting"
PHONE = "701-639-2505"
EMAIL = "joyelle@profithubfargo.com"
ADDRESS1 = "675 13th Ave E, Ste 102"
ADDRESS2 = "West Fargo, ND 58078"
FACEBOOK = "https://www.facebook.com/profithubfargo"
# Formspree form that delivers to joyelle@. Replace YOUR_FORM_ID once the form is created.
FORM_ACTION = "https://formspree.io/f/YOUR_FORM_ID"

# ----------------------------------------------------------------------------- CONTENT
TEAM = [
    # bio: leave "" until Tracey sends one; it will show automatically once filled in.
    dict(name="Tracey Miller", role="Owner", photo="tracey.jpg", bio=""),
    dict(name="Joyelle S.", role="Bookkeeping, Payroll & HR", photo="joyelle.jpg", bio=""),
    dict(name="Linda V.", role="Tax Specialist · 31 Years", photo="linda.jpg", bio=""),
    dict(name="Tammey Brown", role="Social Media, Digital Content & AI", photo="tammey.jpg", bio="",
         link="https://www.tammeybrown.com"),
]

# Add real client quotes here and the "What Clients Say" section appears on Home and About.
# Example: dict(quote="Tracey makes it easy to understand!", name="Jane D.", business="Jane's Bakery")
TESTIMONIALS = []

ICONS = {
    "plan": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/></svg>',
    "tax": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M8 13h8M8 17h5"/></svg>',
    "qb": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4"/><path d="m9 10 2 2 4-4"/></svg>',
    "grow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22V12"/><path d="M12 12C12 7 8 4 3 4c0 5 4 8 9 8Z"/><path d="M12 12c0-4 3-7 8-7 0 4-3 7-8 7Z"/></svg>',
    "simple": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/></svg>',
    "spark": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/></svg>',
    "hands": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 11V7a4 4 0 0 0-8 0v4"/><rect x="4" y="11" width="16" height="10" rx="2"/><circle cx="12" cy="16" r="1.5"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>',
    "fb": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8V6.5c0-.7.5-1 1-1h2V2h-3c-3 0-4 2-4 4.3V8H8v3.5h2V22h4V11.5h2.7L17 8z"/></svg>',
}

SERVICES = [
    dict(slug="financial-planning", icon="plan", title="Tax Planning & Preparation",
         short="Tax preparation done right, plus year-round planning and a tailored roadmap that aligns with your goals, so there are fewer surprises at filing time.",
         body=[
             "Strategic financial planning gives you the clarity you need, with a tailored roadmap that lines up with your goals. We look at where your business is today, where you want it to go, and the steps that will get you there.",
             "Tax planning is part of that roadmap. We look ahead during the year, not just at filing time, so there are fewer surprises when your return is due.",
             "Our tax specialist brings more than 30 years of experience, so your return is done right and you aren't leaving money on the table.",
         ],
         points=["Tax preparation for small businesses and the self-employed", "Year-round tax planning, not just at tax time", "Get a clear picture of where your money is going", "Set realistic goals and a plan to reach them",
                 "Make data-driven decisions with confidence", "Unlock new opportunities for business growth"]),
    dict(slug="taxes-bookkeeping", icon="tax", title="Bookkeeping & Payroll",
         short="Drowning in receipts and financial data with no clear picture of your business's financial health? Gain the insights you need to make informed decisions and grow your business.",
         body=[
             "Drowning in receipts and financial data with no clear picture of your business's financial health? We take the bookkeeping, payroll and sales tax work off your plate so you can see exactly where you stand and grow with confidence.",
         ],
         points=["Bookkeeping that stays current all year", "Payroll and HR support", "Sales tax filing and reporting",
                 "Streamlined processes that save you time"]),
    dict(slug="quickbooks-training", icon="qb", title="New Business Setup & QuickBooks Training",
         short="Got a brilliant business idea but feel stuck on the money side? Let's walk through everything you need to know when planning your finances and setting it up, including QuickBooks training.",
         body=[
             "Got a brilliant business idea but feel stuck on the money side? We'll walk you through everything you need to know to plan your finances and get set up, including hands-on QuickBooks training at your pace.",
         ],
         points=["Help getting a new business started", "QuickBooks setup for new businesses", "One-on-one training in plain language",
                 "Clean-up help for books that got away from you", "Confidence to run your own numbers"]),
]

GOALS = [
    ("grow", "Empower Your Business", "We aim to boost the entrepreneurial spirit by providing easy-to-understand financial tools and advice, helping you turn your business dreams into thriving realities, one balance sheet at a time."),
    ("simple", "Simplify Financial Management", "Clear books, plain answers and less time buried in paperwork, so you can focus on running your business."),
    ("spark", "Foster Growth and Innovation", "Numbers you can trust give you the confidence to try new ideas and take your next step."),
    ("hands", "Build Lasting Partnerships", "We're your neighbors in the Fargo area, and we're here for the long haul as your business grows."),
]

GALLERY = [
    ("gingersnap", "Gingersnap Bake Shop", "Profit Pig stopped by for some delicious treats at Gingersnap Bake Shop."),
    ("behind-the-lens", "Behind the Lens Phone-tography", "Profit Pig visiting Behind the Lens Phone-tography."),
    ("willow-health", "Willow Health", "Profit Pig with friends at Willow Health."),
    ("fm-santa", "FM Santa", "Profit Pig got to sit with FM Santa!"),
    ("snarky-teez", "Snarky Teez", "Profit Pig shopping at Snarky Teez."),
    ("uncorked-lounge", "Uncorked Lounge", "Profit Pig relaxing at Uncorked Lounge."),
]

POSTS = [
    dict(slug="family-owned-shops-bookkeeping", old="/2024/04/23/business-growth-and-strategy-planning/",
         title="How Family-Owned Shops Can Keep Books Without Stress", date="2024-04-23", date_label="April 23, 2024",
         img="family-owned-shops.jpg",
         excerpt="Keeping track of money can feel like a never-ending story for family-owned shops. Here's how to keep your books simple and stress-free."),
    dict(slug="first-time-tax-filing-self-employed", old="/2024/04/09/creative-ideas-to-grow-the-business-and-its-strategy/",
         title="First-Time Tax Filing: A Beginner's Checklist for Self-Employed Folks", date="2024-04-09", date_label="April 9, 2024",
         img="first-time-tax-filing.jpg",
         excerpt="Filing taxes for the first time as a self-employed person? This step-by-step checklist takes you from chaos to control."),
    dict(slug="organize-small-business-receipts", old="/2024/04/02/organize-receipts/",
         title="How to Organize Small Business Receipts: A Step-by-Step Guide for Beginners", date="2024-04-02", date_label="April 2, 2024",
         img="organize-receipts.jpg",
         excerpt="Stacks of receipts pile up fast. Build a simple system that saves time, boosts accuracy and makes tax season less overwhelming."),
]

# ----------------------------------------------------------------------------- LAYOUT
NAV = [("Home", "/"), ("About", "/about/"), ("Services", "/services/"), ("Blog", "/blog/")]
e = html.escape


def layout(path, title, desc, body, extra_head=""):
    full_title = f"{title} | {NAME}" if title else f"{NAME} | West Fargo, ND"
    nav = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if (href == path or (href != "/" and path.startswith(href))) else ""}>{label}</a></li>'
        for label, href in NAV)
    cta_current = ' aria-current="page"' if path == "/contact/" else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE_URL}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE_URL}{path}">
<meta property="og:image" content="{SITE_URL}/assets/img/og-image.jpg">
<meta name="theme-color" content="#f88010">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/icon-32.png">
<link rel="apple-touch-icon" href="/assets/img/icon-180.png">
<link rel="preload" href="/assets/fonts/poppins-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/montserrat-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/site.css">
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container">
    <a class="logo" href="/" aria-label="{NAME} home"><img src="/assets/img/logo.png" alt="Profit Hub Tax &amp; Accounting" width="720" height="266"></a>
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      <ul>{nav}<li class="nav-cta"><a href="/contact/"{cta_current}>Contact Us</a></li></ul>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="container">
    <div class="cols">
      <div>
        <a class="footer-logo" href="/"><img src="/assets/img/logo.png" alt="Profit Hub Tax &amp; Accounting" width="720" height="266"></a>
        <p>Transforming your financial challenges into opportunities for growth and prosperity, because your ambition deserves nothing less than expert support.</p>
        <div class="social"><a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Profit Hub on Facebook">{ICONS['fb']}</a></div>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>{"".join(f'<li><a href="{h}">{l}</a></li>' for l, h in NAV)}<li><a href="/contact/">Contact</a></li></ul>
      </div>
      <div>
        <h4>Contact Us</h4>
        <ul>
          <li>{ADDRESS1}<br>{ADDRESS2}</li>
          <li><a href="tel:+1{PHONE.replace('-', '')}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        </ul>
      </div>
    </div>
    <div class="copyright"><span>&copy; <span data-year>2026</span> {NAME}. All rights reserved.</span><span>West Fargo, North Dakota</span></div>
  </div>
</footer>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
"""


def cta_band():
    return f"""<section class="cta-band"><div class="container">
  <div><h2>Ready to get your numbers working for you?</h2><p>Call <strong>{PHONE}</strong> or send us a message. We'd love to help.</p></div>
  <a class="btn" href="/contact/">Contact Us</a>
</div></section>"""


def team_section(heading_level="h2"):
    cards = ""
    for m in TEAM:
        bio = f"<p>{e(m['bio'])}</p>" if m.get("bio") else ""
        link = f'<p><a href="{m["link"]}" target="_blank" rel="noopener">{m["link"].replace("https://", "")}</a></p>' if m.get("link") else ""
        cards += f"""<div class="team-card"><img src="/assets/img/team/{m['photo']}" alt="{e(m['name'])}" width="600" height="600" loading="lazy">
<h3>{e(m['name'])}</h3><div class="role">{e(m['role'])}</div>{bio}{link}</div>"""
    return f"""<section class="section"><div class="container center">
  <span class="eyebrow">Meet the team</span><{heading_level}>Our Team</{heading_level}><span class="bar"></span>
  <p class="lead">We have an amazing and experienced team ready to share their expertise with you.</p>
  <div class="grid grid--4" style="margin-top:40px">{cards}</div>
</div></section>"""


def testimonials_section():
    if not TESTIMONIALS:
        return ""
    q = "".join(f'<blockquote class="quote"><p>{e(t["quote"])}</p><cite>{e(t["name"])}</cite>{(" · " + e(t["business"])) if t.get("business") else ""}</blockquote>' for t in TESTIMONIALS)
    return f"""<section class="section section--soft"><div class="container center">
  <span class="eyebrow">Kind words</span><h2>What Clients Say</h2><span class="bar"></span>
  <div class="grid grid--3" style="text-align:left;margin-top:40px">{q}</div></div></section>"""


def service_cards(link_prefix="/services/#"):
    return "".join(f"""<article class="card"><div class="icon">{ICONS[s['icon']]}</div><h3>{s['title']}</h3>
<p>{e(s['short'])}</p><a class="more" href="{link_prefix}{s['slug']}">Learn more</a></article>""" for s in SERVICES)


def goals_cards():
    return "".join(f"""<div class="card card--teal"><div class="icon">{ICONS[i]}</div><h3>{t}</h3><p>{e(d)}</p></div>""" for i, t, d in GOALS)


LOCAL_BUSINESS = json.dumps({
    "@context": "https://schema.org", "@type": "AccountingService", "name": NAME,
    "url": SITE_URL, "telephone": "+1-" + PHONE, "email": EMAIL, "image": SITE_URL + "/assets/img/og-image.jpg",
    "address": {"@type": "PostalAddress", "streetAddress": ADDRESS1, "addressLocality": "West Fargo",
                "addressRegion": "ND", "postalCode": "58078", "addressCountry": "US"},
    "areaServed": "Fargo-Moorhead area", "sameAs": [FACEBOOK],
})

# ----------------------------------------------------------------------------- PAGES
def home():
    gallery = "".join(f"""<a href="/assets/img/gallery/{k}.jpg" data-caption="{e(c)}"><img src="/assets/img/gallery/{k}-sm.jpg" alt="{e(c)}" width="700" height="700" loading="lazy"><span>{e(t)}</span></a>""" for k, t, c in GALLERY)
    posts = "".join(post_card(p) for p in POSTS)
    body = f"""
<section class="hero"><div class="container">
  <div>
    <span class="eyebrow">Tax · Bookkeeping · Payroll · Planning</span>
    <h1>Where Numbers Add Up and <em>Savings Multiply</em></h1>
    <ul class="hero-points">
      <li>Gain crystal-clear visibility into your financials</li>
      <li>Make data-driven decisions with confidence</li>
      <li>Streamline your bookkeeping processes</li>
      <li>Save time and focus on your core business</li>
    </ul>
    <div class="btn-row"><a class="btn btn--primary" href="/services/">Our Services</a><a class="btn btn--ghost" href="/contact/">Contact Us</a></div>
  </div>
  <div class="hero-img"><img src="/assets/img/hero.jpg" alt="Small business owner reviewing her books on a laptop" width="512" height="512"></div>
</div></section>

<section class="section"><div class="container split">
  <div><img src="/assets/img/tracey.jpg" alt="Tracey Miller, owner of Profit Hub Tax &amp; Accounting" width="900" height="900"><div class="caption-name">Tracey Miller, Owner</div></div>
  <div>
    <span class="eyebrow">About us</span>
    <h2>We know the hurdles small businesses face</h2><span class="bar"></span>
    <p>We recognize the financial hurdles that ambitious small business owners like you face daily. Our expert tax, bookkeeping and financial management services provide the clarity and insights you need to make informed decisions and drive sustainable growth.</p>
    <p><strong>We empower you to:</strong></p>
    <ul class="checks">
      <li>Gain crystal-clear visibility into your financials</li>
      <li>Make data-driven decisions with confidence</li>
      <li>Streamline your bookkeeping processes</li>
      <li>Unlock new opportunities for business growth</li>
      <li>Save time and focus on your core business</li>
    </ul>
    <a class="btn btn--primary" href="/about/">About Us</a>
  </div>
</div></section>

<section class="section section--dark"><div class="container center">
  <span class="eyebrow">What we do</span><h2>Tired of Struggling?</h2><span class="bar"></span>
  <p class="lead">Done wrestling with your books when you should be growing your business? Our experienced professionals use cutting-edge technology to deliver the financial clarity you need, without breaking the bank.</p>
  <div class="grid grid--3" style="text-align:left;margin-top:44px">{service_cards()}</div>
</div></section>

<section class="section"><div class="container">
  <div class="center">
    <span class="eyebrow">Our mascot</span>
    <h2>Introducing Profit Pig: Your Trusted Piggy Bank-er</h2><span class="bar"></span>
  </div>
  <div style="max-width:820px;margin:0 auto" class="center">
    <p>Meet Profit Pig, your dependable and knowledgeable financial advisor who's here to help your small business thrive! With a passion for commitment, reliability and community, <strong>Profit Pig</strong> is on a mission to share valuable tips and tricks that will help you make informed business decisions and achieve your financial goals.</p>
    <p>As a symbol of financial wisdom and prosperity, Profit Pig has been making appearances at local events and businesses, spreading knowledge and confidence wherever he goes. His visit to the Small Business Expo – Holiday Edition at the Ramada Fargo was a testament to his dedication to supporting the small business community.</p>
  </div>
  <h3 class="center" style="margin-top:40px">Profit Pig's Gallery</h3>
  <div class="gallery">{gallery}</div>
</div></section>
<div class="lightbox" role="dialog" aria-modal="true" aria-label="Photo"><button aria-label="Close">&times;</button><img alt=""><p></p></div>

<section class="section section--dark" style="padding:60px 0"><div class="container">
  <div class="stats">
    <div class="stat"><strong>30+</strong><span>Years of Experience</span></div>
    <div class="stat"><strong>3</strong><span>Core Services</span></div>
    <div class="stat"><strong>Local</strong><span>Based in West Fargo</span></div>
  </div>
</div></section>

<section class="section section--soft"><div class="container">
  <div class="center"><span class="eyebrow">Why Profit Hub</span><h2>Our Goals</h2><span class="bar"></span>
  <p class="lead">Our goal is to empower small businesses in the Fargo area to achieve financial success and growth. Our team is dedicated to providing comprehensive services tailored to the unique needs of each of our clients.</p></div>
  <div class="grid grid--4" style="margin-top:40px">{goals_cards()}</div>
</div></section>

{team_section()}
{testimonials_section()}

<section class="section section--soft"><div class="container">
  <div class="center"><span class="eyebrow">From the blog</span><h2>Tips for Small Business Owners</h2><span class="bar"></span></div>
  <div class="grid grid--3" style="margin-top:30px">{posts}</div>
</div></section>
{cta_band()}"""
    return layout("/", "", "Tax, bookkeeping, financial planning and QuickBooks training for small businesses in West Fargo and the Fargo-Moorhead area.",
                  body, f'<script type="application/ld+json">{LOCAL_BUSINESS}</script>\n')


def page_hero(title, sub, crumb):
    return f"""<section class="page-hero"><div class="container">
  <div class="crumbs"><a href="/">Home</a> › {crumb}</div><h1>{title}</h1><p>{sub}</p></div></section>"""


def about():
    body = page_hero("About Us", "A local team helping Fargo-area small businesses turn financial challenges into opportunities for growth.", "About") + f"""
<section class="section"><div class="container split">
  <div><img src="/assets/img/tracey.jpg" alt="Tracey Miller, owner" width="900" height="900"><div class="caption-name">Tracey Miller, Owner</div></div>
  <div>
    <span class="eyebrow">Our mission</span><h2>Clarity for the numbers behind your business</h2><span class="bar"></span>
    <p>Our goal is to empower small businesses in the Fargo area to achieve financial success and growth. Our team is dedicated to providing comprehensive services tailored to the unique needs of each of our clients.</p>
    <p>We recognize the financial hurdles that ambitious small business owners face every day. Our tax, bookkeeping and financial management services give you the clarity and insights you need to make informed decisions and drive sustainable growth.</p>
    <ul class="checks">
      <li>More than 30 years of tax experience</li>
      <li>Bookkeeping, payroll, sales tax and HR support under one roof</li>
      <li>Plain-language answers and hands-on QuickBooks training</li>
      <li>Local, in West Fargo, and part of the small business community</li>
    </ul>
    <a class="btn btn--primary" href="/contact/">Talk With Us</a>
  </div>
</div></section>

<section class="section section--soft"><div class="container">
  <div class="center"><span class="eyebrow">What drives us</span><h2>Our Goals</h2><span class="bar"></span></div>
  <div class="grid grid--4" style="margin-top:30px">{goals_cards()}</div>
</div></section>
{team_section()}
{testimonials_section()}
{cta_band()}"""
    return layout("/about/", "About Us", "Meet Tracey Miller and the Profit Hub Tax & Accounting team, helping West Fargo and Fargo-area small businesses grow.", body)


def services():
    blocks = ""
    for s in SERVICES:
        paras = "".join(f"<p>{e(p)}</p>" for p in s["body"])
        pts = "".join(f"<li>{e(p)}</li>" for p in s["points"])
        blocks += f"""<div class="service" id="{s['slug']}"><div class="split">
  <div class="service-badge"><div class="icon">{ICONS[s['icon']]}</div><h2>{s['title']}</h2><a class="btn btn--primary" href="/contact/?service={s['slug']}">Ask About This</a></div>
  <div>{paras}<ul class="checks">{pts}</ul></div>
</div></div>"""
    body = page_hero("Our Services", "Tax preparation and planning, bookkeeping, payroll, sales tax, new business setup and QuickBooks training for small business owners across the Fargo-Moorhead area.", "Services") + f"""
<section class="section" style="padding-top:30px"><div class="container">{blocks}</div></section>
{cta_band()}"""
    return layout("/services/", "Services", "Tax preparation and planning, bookkeeping, payroll, sales tax, new business setup and QuickBooks training for small businesses in West Fargo, ND.", body)


def post_card(p):
    return f"""<a class="post-card" href="/blog/{p['slug']}/"><img src="/assets/img/blog/{p['img']}" alt="" width="1200" height="630" loading="lazy">
<div class="body"><div class="date">{p['date_label']}</div><h3>{e(p['title'])}</h3><p>{e(p['excerpt'])}</p><span class="more">Read more →</span></div></a>"""


def blog_index():
    body = page_hero("Blog", "Practical tips on bookkeeping, taxes and getting organized, written for small business owners.", "Blog") + f"""
<section class="section"><div class="container"><div class="grid grid--3">{"".join(post_card(p) for p in POSTS)}</div></div></section>
{cta_band()}"""
    return layout("/blog/", "Blog", "Bookkeeping, tax and organization tips for small business owners from Profit Hub Tax & Accounting.", body)


def post_page(p, content):
    others = [q for q in POSTS if q is not p]
    body = f"""<section class="page-hero"><div class="container">
  <div class="crumbs"><a href="/">Home</a> › <a href="/blog/">Blog</a></div>
  <h1 style="max-width:900px">{e(p['title'])}</h1><p>{p['date_label']}</p></div></section>
<section class="section"><div class="container"><article class="article">
  <img class="cover" src="/assets/img/blog/{p['img']}" alt="" width="1200" height="630">
  {content}
  <div class="post-cta"><h3>Want a hand with this?</h3><p>Profit Hub can take bookkeeping and taxes off your plate or show you how to do it yourself. Call <a href="tel:+17016392505">{PHONE}</a> or <a href="/contact/">send us a message</a>.</p></div>
</article></div></section>
<section class="section section--soft"><div class="container"><div class="center"><h2>More from the blog</h2><span class="bar"></span></div>
<div class="grid grid--2" style="max-width:860px;margin:30px auto 0">{"".join(post_card(q) for q in others)}</div></div></section>"""
    ld = json.dumps({"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "datePublished": p["date"],
                     "image": f"{SITE_URL}/assets/img/blog/{p['img']}", "author": {"@type": "Organization", "name": NAME}})
    return layout(f"/blog/{p['slug']}/", p["title"], p["excerpt"], body, f'<script type="application/ld+json">{ld}</script>\n')


def contact():
    opts = "".join(f'<option value="{s["title"]}">{s["title"]}</option>' for s in SERVICES)
    body = page_hero("Contact Us", "Questions about taxes, bookkeeping or QuickBooks? Reach out. We're happy to help.", "Contact") + f"""
<section class="section"><div class="container contact-grid">
  <div>
    <h2>Get in touch</h2><span class="bar"></span>
    <ul class="contact-list">
      <li><span class="icon">{ICONS['phone']}</span><div><strong>Phone</strong><a href="tel:+17016392505">{PHONE}</a></div></li>
      <li><span class="icon">{ICONS['mail']}</span><div><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
      <li><span class="icon">{ICONS['pin']}</span><div><strong>Office</strong>{ADDRESS1}<br>{ADDRESS2}</div></li>
      <li><span class="icon">{ICONS['fb']}</span><div><strong>Facebook</strong><a href="{FACEBOOK}" target="_blank" rel="noopener">facebook.com/profithubfargo</a></div></li>
    </ul>
    <iframe class="map" title="Map to Profit Hub Tax &amp; Accounting" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
      src="https://www.google.com/maps?q=675+13th+Ave+E+Ste+102,+West+Fargo,+ND+58078&amp;output=embed"></iframe>
  </div>
  <form class="form" id="contact-form" action="{FORM_ACTION}" method="POST">
    <h3>Send us a message</h3>
    <p style="font-size:.95rem">We'll get back to you as soon as we can.</p>
    <div class="row">
      <div><label for="name">Name</label><input id="name" name="name" autocomplete="name" required></div>
      <div><label for="phone">Phone (optional)</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
    </div>
    <label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required>
    <label for="service">I'm interested in</label>
    <select id="service" name="service">{opts}<option value="Something else">Something else</option></select>
    <label for="message">Message</label><textarea id="message" name="message" required></textarea>
    <input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
    <input type="hidden" name="_subject" value="New message from the Profit Hub website">
    <button class="btn btn--primary" type="submit">Send Message</button>
    <div class="form-status" role="status" aria-live="polite"></div>
  </form>
</div></section>
<script>
  // Pre-select the service when arriving from an "Ask About This" button
  (function () {{
    var s = new URLSearchParams(location.search).get('service');
    var map = {json.dumps({x['slug']: x['title'] for x in SERVICES})};
    if (s && map[s]) document.getElementById('service').value = map[s];
  }})();
</script>"""
    return layout("/contact/", "Contact", f"Contact Profit Hub Tax & Accounting in West Fargo, ND. Call {PHONE} or send us a message.", body)


def not_found():
    body = page_hero("Page not found", "Sorry, we couldn't find that page. It may have moved when we updated our website.", "Not found") + """
<section class="section"><div class="container center"><div class="btn-row"><a class="btn btn--primary" href="/">Go to Home</a><a class="btn btn--ghost" href="/blog/">Read the Blog</a></div></div></section>"""
    return layout("/404", "Page Not Found", "Page not found.", body)


# ----------------------------------------------------------------------------- BLOG CLEANUP
KEEP = {"p", "h2", "h3", "h4", "ul", "ol", "li", "strong", "em", "b", "i", "br", "a"}


class Clean(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.out = []; self.skip = 0
    def handle_starttag(self, tag, attrs):
        if tag in ("style", "script"): self.skip += 1; return
        if tag in KEEP and not self.skip:
            if tag == "a":
                href = dict(attrs).get("href", "")
                self.out.append(f'<a href="{e(href)}" target="_blank" rel="noopener">' if href.startswith("http") else "<a>")
            else:
                self.out.append(f"<{ {'b': 'strong', 'i': 'em'}.get(tag, tag) }>")
    def handle_endtag(self, tag):
        if tag in ("style", "script"): self.skip -= 1; return
        if tag in KEEP and tag != "br" and not self.skip:
            self.out.append(f"</{ {'b': 'strong', 'i': 'em'}.get(tag, tag) }>")
    def handle_data(self, d):
        if not self.skip: self.out.append(html.escape(d, quote=False))


def clean_post(raw, idx):
    c = Clean(); c.feed(raw); h = "".join(c.out)
    h = h.replace(" ", " ")
    h = re.sub(r"<a>(.*?)</a>", r"\1", h, flags=re.S)
    # drop builder CSS that leaked in as text, photo credits without photos, empty tags
    h = re.sub(r"(?m)^\s*[.#][\w-]+[^<\n]*\{[^}\n]*\}\s*$", "", h)
    h = re.sub(r"<p>\s*(<br>)?\s*Photo by .*?</p>", "", h, flags=re.S)
    h = re.sub(r"<p>\s*(<br>)?\s*</p>", "", h)
    h = re.sub(r"<li>\s*<p>(.*?)</p>\s*</li>", r"<li>\1</li>", h, flags=re.S)
    # "Label\nText" lines lost their formatting in the old builder: bold the label
    def label(m):
        inner = m.group(2).strip()
        if "\n" in inner:
            first, rest = inner.split("\n", 1)
            if len(first) < 40 and "<" not in first:
                inner = f"<strong>{first.strip()}</strong><br>{rest.strip()}"
        return f"<{m.group(1)}>{inner}</{m.group(1)}>"
    h = re.sub(r"<(p|li)>(.*?)</\1>", label, h, flags=re.S)
    h = re.sub(r"\s*\n\s*", "\n", h)
    h = re.sub(r"<br>\s*</p>", "</p>", h)
    # consistent wording
    h = h.replace("Small Business organization", "small business organization")
    h = re.sub(r"(^|[.!?]\s+|<p>|<li>|<strong>)small business organization", lambda m: m.group(1) + "Small business organization", h)
    h = h.replace("Quickbooks", "QuickBooks").replace("a inbox", "an inbox")
    if idx == 1 and h.lstrip().startswith("Tax Time"):
        h = re.sub(r"^\s*Tax Time\.\.\. Again!", "<h2>Tax Time… Again!</h2>", h)
    if idx == 2:
        dup = "<p>Consistency leads to better forecasting and less guesswork. Think of organizing receipts as a financial GPS guiding every business dollar.</p>"
        first = h.find("Consistency leads to better forecasting")
        second = h.find(dup, first + 10)
        if second > -1: h = h[:second] + h[second + len(dup):]
        h = h.replace("Leave a comment or reach out—we’re here", "Reach out—we’re here")
    return h.strip()


# ----------------------------------------------------------------------------- WRITE
def write(rel, content):
    p = OUT / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(content, encoding="utf-8")


def main():
    raw_posts = json.loads((ROOT / "raw/posts.json").read_text())
    write("index.html", home())
    write("about/index.html", about())
    write("services/index.html", services())
    write("blog/index.html", blog_index())
    write("contact/index.html", contact())
    write("404.html", not_found())
    for i, p in enumerate(POSTS):
        write(f"blog/{p['slug']}/index.html", post_page(p, clean_post(raw_posts[i]["html"], i)))

    pages = ["/", "/about/", "/services/", "/blog/", "/contact/"] + [f"/blog/{p['slug']}/" for p in POSTS]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE_URL}{u}</loc></url>\n" for u in pages) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")

    redirects = [{"source": p["old"].rstrip("/"), "destination": f"/blog/{p['slug']}/", "permanent": True} for p in POSTS]
    redirects += [
        {"source": "/category/:path*", "destination": "/blog/", "permanent": True},
        {"source": "/feed", "destination": "/blog/", "permanent": True},
        {"source": "/comments/feed", "destination": "/blog/", "permanent": True},
        {"source": "/wp-admin/:path*", "destination": "/", "permanent": False},
        {"source": "/wp-login.php", "destination": "/", "permanent": False},
        {"source": "/home", "destination": "/", "permanent": True},
    ]
    vercel = {"cleanUrls": True, "trailingSlash": True, "redirects": redirects,
              "headers": [{"source": "/assets/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=2592000"}]}]}
    write("vercel.json", json.dumps(vercel, indent=2) + "\n")
    print("Built", len(pages), "pages into", OUT)


if __name__ == "__main__":
    main()
