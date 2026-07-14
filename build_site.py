#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Static site generator for the Competitive Excavation spec site.
Holds shared chrome (head/nav/drawer/footer) + per-page content and emits all HTML.
Run:  python build_site.py
"""
import json, os

REPO = os.path.dirname(os.path.abspath(__file__))
BASE_URL = "https://jtimpson23232.github.io/competitive-excavation-redesign/"
PHONE = "(435) 691-4356"
PHONE_TEL = "+14356914356"
DISPATCH = "(435) 691-4796"
DISPATCH_TEL = "+14356914796"
EMAIL = "jared@competitiveexcavation.com"

with open(os.path.join(REPO, "assets", "img", "manifest.json"), encoding="utf-8") as f:
    MANIFEST = json.load(f)

# ------------------------------------------------------------------ icons
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14M12 5l7 7-7 7"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M20 6L9 17l-5-5"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0118 0z"/><circle cx="12" cy="10" r="3"/></svg>'
PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>'
CAMERA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/></svg>'

def check_list(items):
    return '<ul class="checklist">' + ''.join(
        '<li>%s<span>%s</span></li>' % (CHECK, x) for x in items) + '</ul>'

# ------------------------------------------------------------------ chrome
def nav(active=""):
    def cur(k): return ' class="current"' if k == active else ''
    def curbtn(k): return ' style="color:var(--accent-2)"' if k == active else ''
    return '''<nav class="nav">
  <div class="nav-inner">
    <a class="brand" href="index.html">
      <span class="brand-mark"><img src="assets/img/brand/logo-mark.png" alt="Competitive Excavation logo" /></span>
      <span>Competitive Excavation<small>St. George, Utah</small></span>
    </a>
    <div class="nav-links">
      <div class="nav-item">
        <button''' + curbtn("services") + '''>Services <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M6 9l6 6 6-6"/></svg></button>
        <div class="dropdown">
          <a href="services-earth-moving.html"><span class="di"></span>Earth Moving</a>
          <a href="services-utilities.html"><span class="di"></span>Utilities</a>
          <a href="services-roadways.html"><span class="di"></span>Roadways</a>
          <a href="services-rock-walls.html"><span class="di"></span>Rock Walls</a>
          <a href="services-demolition.html"><span class="di"></span>Demolition &amp; Site Prep</a>
        </div>
      </div>
      <a href="projects.html"''' + cur("projects") + '''>Projects</a>
      <div class="nav-item">
        <button''' + curbtn("areas") + '''>Service Areas <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M6 9l6 6 6-6"/></svg></button>
        <div class="dropdown">
          <a href="areas-st-george.html"><span class="di"></span>St. George</a>
          <a href="areas-washington.html"><span class="di"></span>Washington</a>
          <a href="areas-hurricane.html"><span class="di"></span>Hurricane</a>
          <a href="areas-santa-clara.html"><span class="di"></span>Santa Clara</a>
          <a href="areas-ivins.html"><span class="di"></span>Ivins</a>
          <a href="areas-cedar-city.html"><span class="di"></span>Cedar City</a>
        </div>
      </div>
      <a href="about.html"''' + cur("about") + '''>About</a>
      <a href="contact.html"''' + cur("contact") + '''>Contact</a>
    </div>
    <a class="nav-cta" href="tel:''' + PHONE_TEL + '''">''' + PHONE_SVG + ' ' + PHONE + '''</a>
    <button class="menu-btn" data-drawer-open aria-label="Open menu">&#9776;</button>
  </div>
</nav>'''

DRAWER = '''<div class="drawer" id="drawer">
  <div class="drawer-panel">
    <div class="drawer-head">
      <span class="brand"><span class="brand-mark"><img src="assets/img/brand/logo-mark.png" alt="" /></span></span>
      <button class="drawer-close" data-drawer-close aria-label="Close menu">&times;</button>
    </div>
    <a href="index.html">Home</a>
    <a href="projects.html">Projects</a>
    <a href="about.html">About</a>
    <a href="contact.html">Contact</a>
    <div class="grp">Services</div>
    <a class="sub" href="services-earth-moving.html">Earth Moving</a>
    <a class="sub" href="services-utilities.html">Utilities</a>
    <a class="sub" href="services-roadways.html">Roadways</a>
    <a class="sub" href="services-rock-walls.html">Rock Walls</a>
    <a class="sub" href="services-demolition.html">Demolition &amp; Site Prep</a>
    <div class="grp">Service Areas</div>
    <a class="sub" href="areas-st-george.html">St. George</a>
    <a class="sub" href="areas-washington.html">Washington</a>
    <a class="sub" href="areas-hurricane.html">Hurricane</a>
    <a class="sub" href="areas-santa-clara.html">Santa Clara</a>
    <a class="sub" href="areas-ivins.html">Ivins</a>
    <a class="sub" href="areas-cedar-city.html">Cedar City</a>
    <a class="btn btn-primary" href="tel:''' + PHONE_TEL + '''">Call ''' + PHONE + '''</a>
  </div>
</div>'''

FOOTER = '''<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <div class="foot-brand"><span class="brand-mark"><img src="assets/img/brand/logo-mark.png" alt="Competitive Excavation" /></span><span>Competitive Excavation</span></div>
        <p class="foot-about">Southern Utah's commercial and residential excavation contractor. Earth moving, utilities, roadways, and rock walls. Licensed in Utah and Arizona.</p>
      </div>
      <div class="foot-col">
        <h4>Services</h4>
        <a href="services-earth-moving.html">Earth Moving</a>
        <a href="services-utilities.html">Utilities</a>
        <a href="services-roadways.html">Roadways</a>
        <a href="services-rock-walls.html">Rock Walls</a>
        <a href="services-demolition.html">Demolition &amp; Site Prep</a>
      </div>
      <div class="foot-col">
        <h4>Company</h4>
        <a href="about.html">About Us</a>
        <a href="projects.html">Projects</a>
        <a href="contact.html">Apply Now</a>
        <a href="contact.html">Request Estimate</a>
      </div>
      <div class="foot-col">
        <h4>Contact</h4>
        <a href="tel:''' + PHONE_TEL + '''">''' + PHONE + ''' &middot; Office</a>
        <a href="tel:''' + DISPATCH_TEL + '''">''' + DISPATCH + ''' &middot; Dispatch</a>
        <a href="mailto:''' + EMAIL + '''">''' + EMAIL + '''</a>
        <a href="areas-st-george.html">446 S Mall Dr, St. George, UT</a>
      </div>
    </div>
    <div class="foot-bottom">
      <div>&copy; Competitive Excavation 2026. All rights reserved.</div>
      <div>St. George, Utah &middot; Licensed UT &amp; AZ</div>
    </div>
  </div>
</footer>
<a class="sticky-cta" href="tel:''' + PHONE_TEL + '''">Call ''' + PHONE + '''</a>'''

def page(filename, title, desc, body, active="", schema="", canonical=None):
    canonical = canonical or (BASE_URL + (filename if filename != "index.html" else ""))
    og_img = BASE_URL + "assets/img/og-image.jpg"
    schema_block = ('<script type="application/ld+json">\n%s\n</script>' % schema) if schema else ""
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>%s</title>
<meta name="description" content="%s" />
<link rel="canonical" href="%s" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Competitive Excavation" />
<meta property="og:title" content="%s" />
<meta property="og:description" content="%s" />
<meta property="og:image" content="%s" />
<meta property="og:url" content="%s" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" href="favicon.ico" sizes="any" />
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png" />
<link rel="apple-touch-icon" href="apple-touch-icon.png" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css" />
%s
</head>
<body id="top">
%s
%s
%s
%s
<script src="assets/app.js"></script>
</body>
</html>''' % (title, desc, canonical, title, desc, og_img, canonical,
              schema_block, nav(active), DRAWER, body, FOOTER)
    with open(os.path.join(REPO, filename), "w", encoding="utf-8") as f:
        f.write(html)
    return len(html)

# ------------------------------------------------------------------ reusable body chunks
def phero(bg, crumbs, h1, sub, cta=True):
    crumb = '<div class="breadcrumb"><a href="index.html">Home</a>' + \
        ''.join('<span>/</span>' + (('<a href="%s">%s</a>' % (c[1], c[0])) if c[1] else c[0]) for c in crumbs) + '</div>'
    btn = ('<a class="btn btn-primary" href="contact.html">Request an Estimate %s</a>' % ARROW) if cta else ''
    return '''<section class="phero">
  <div class="phero-bg"><img src="%s" alt="" /></div>
  <div class="wrap">%s<h1>%s</h1><p>%s</p>%s</div>
</section>''' % (bg, crumb, h1, sub, btn)

CTA_BAND = '''<section class="section tight"><div class="wrap"><div class="cta-band">
  <div><h2>Have dirt that needs moving?</h2><p>Send us the scope. We respond fast, usually the same business day.</p></div>
  <a class="btn" href="contact.html">Request an Estimate %s</a>
</div></div></section>''' % ARROW

TRUST = '''<div class="trust"><div class="wrap trust-inner">
  <div class="trust-item">%s Fully Licensed Utah &amp; Arizona</div>
  <div class="trust-item">%s Insured &amp; Bonded</div>
  <div class="trust-item">%s Operators With 40+ Years Experience</div>
  <div class="trust-item">%s Headquartered In St. George</div>
  <div class="trust-item">%s Commercial &amp; Residential</div>
</div></div>''' % (
  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 12l2 2 4-4M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>',
  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2L3 7v6c0 5 3.5 9 9 11 5.5-2 9-6 9-11V7l-9-5z"/></svg>',
  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
  PIN,
  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 7L9 18l-5-5"/></svg>')

def mini_gallery(slugs, heading="Proof on the ground", lede="Real Southern Utah job sites from our portfolio."):
    cards = []
    for slug in slugs:
        p = MANIFEST.get(slug)
        if not p:
            continue
        imgs = p["images"]
        hero = imgs[0]["file"]
        hidden = ''.join(
            '<span class="lb-hidden" data-lb="%s" data-lb-group="%s" data-cap="%s"></span>' % (im["file"], slug, p["name"])
            for im in imgs[1:])
        cards.append(
          '<div class="gcard reveal"><div class="gcard-img" data-lb="%s" data-lb-group="%s" data-cap="%s">'
          '<img loading="lazy" src="%s" alt="%s job site" /><span class="gcard-tag">%s</span>'
          '<span class="gcard-count">%s %d</span></div>'
          '<div class="gcard-body"><span class="nm">%s</span><span class="mo">/ %s</span></div>%s</div>' % (
              hero, slug, p["name"], hero, p["name"], p["category"].title(), CAMERA, len(imgs),
              p["name"], p["category"].title(), hidden))
    return '''<section class="section"><div class="wrap">
  <div class="section-head"><div class="section-eyebrow">Recent Work</div>
  <h2 class="section-title">%s</h2><p class="section-lede">%s</p></div>
  <div class="gallery">%s</div>
  <div style="margin-top:34px"><a class="btn btn-ghost btn-sm" href="projects.html">See all projects %s</a></div>
</div></section>''' % (heading, lede, ''.join(cards), ARROW)

def faq_block(items, heading="Frequently asked questions"):
    rows = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in items)
    schema = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]
    }
    html = '''<section class="section alt"><div class="wrap">
  <div class="section-head center"><div class="section-eyebrow">Good To Know</div>
  <h2 class="section-title">%s</h2></div>
  <div class="faq">%s</div>
</div></section>''' % (heading, rows)
    return html, json.dumps(schema, indent=2)

# ================================================================ HOME
HOME_BODY = '''<section class="hero">
  <div class="hero-bg"><img src="assets/img/projects/tech-ridge-1.jpg" alt="Aerial view of a new roadway and mass grading through the red rock terrain of St. George, Utah" /></div>
  <div class="wrap hero-grid">
    <div class="hero-left">
      <div class="eyebrow"><span class="dot"></span>Serving Southern Utah Since 2014</div>
      <h1 class="hero-title">Southern Utah's most <span class="accent-text">trusted</span> excavating crew.</h1>
      <p class="hero-sub">Commercial and residential excavation, utilities, roadways, and rock walls. Forty years of combined operator experience moving the earth that gets St. George built.</p>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="contact.html">Request an Estimate ''' + ARROW + '''</a>
        <a class="btn btn-ghost" href="projects.html">View Past Projects</a>
      </div>
      <div class="hero-stats">
        <div class="hero-stat"><div class="num">30+</div><div class="lab">Completed Projects</div></div>
        <div class="hero-stat"><div class="num">10+</div><div class="lab">Years In Business</div></div>
        <div class="hero-stat"><div class="num">UT/AZ</div><div class="lab">Licensed States</div></div>
      </div>
    </div>
    <div class="hero-card">
      <div class="hc-title">Get In Touch</div>
      <div class="hc-row"><span class="k">Office</span><span class="v">''' + PHONE + '''</span></div>
      <div class="hc-row"><span class="k">Dispatch</span><span class="v">''' + DISPATCH + '''</span></div>
      <div class="hc-row"><span class="k">Email</span><span class="v">''' + EMAIL + '''</span></div>
      <div class="hc-row"><span class="k">HQ</span><span class="v">St. George, UT</span></div>
      <div class="hc-row"><span class="k">Licensed</span><span class="v">Utah &amp; Arizona</span></div>
      <a class="hc-call" href="tel:''' + PHONE_TEL + '''">Call Now</a>
    </div>
  </div>
</section>
''' + TRUST + '''
<section class="section" id="services">
  <div class="wrap">
    <div class="section-head"><div class="section-eyebrow">What We Do</div>
      <h2 class="section-title">Site work, from dirt to done.</h2>
      <p class="section-lede">Five core service lines covering the full scope of commercial and residential site preparation across Southern Utah.</p></div>
    <div class="svc-grid">
      <a class="svc reveal" href="services-earth-moving.html"><div><div class="svc-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 17h18M5 17l2-6h6l3 6M13 11V7h4l3 4M8 21h.01M18 21h.01"/></svg></div><div class="svc-num">/ 01</div><div class="svc-title">Earth Moving</div><div class="svc-desc">Mass grading, cut and fill, site preparation, and pad work. From a single home lot to multi-acre commercial sites, we balance the dirt and set the stage for everything that follows.</div></div><div class="svc-arrow">Explore ''' + ARROW + '''</div></a>
      <a class="svc reveal" href="services-utilities.html"><div><div class="svc-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 8h10a4 4 0 014 4a4 4 0 01-4 4H8M4 8V5m0 3v3M20 16v3m0-3v-3"/></svg></div><div class="svc-num">/ 02</div><div class="svc-title">Utilities</div><div class="svc-desc">Wet and dry utility installation. Water, sewer, storm drain, and underground service trenching for new builds and tie-ins.</div></div><div class="svc-arrow">Explore ''' + ARROW + '''</div></a>
      <a class="svc reveal" href="services-roadways.html"><div><div class="svc-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21L9 3M20 21L15 3M12 6v2m0 4v2m0 4v2"/></svg></div><div class="svc-num">/ 03</div><div class="svc-title">Roadways</div><div class="svc-desc">Subgrade prep, base course, road cuts, and access-road construction for subdivisions, commercial sites, and infrastructure projects.</div></div><div class="svc-arrow">Explore ''' + ARROW + '''</div></a>
      <a class="svc reveal" href="services-rock-walls.html"><div><div class="svc-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 8h6V4H3zM9 8h8V4H9zM3 14h5V8H3zM8 14h9V8M3 20h7v-6H3zM10 20h7v-6h-7z"/></svg></div><div class="svc-num">/ 04</div><div class="svc-title">Rock Walls</div><div class="svc-desc">Engineered boulder walls, MSE retaining systems, and decorative rock work. Function and visual scale that fit the Southern Utah landscape.</div></div><div class="svc-arrow">Explore ''' + ARROW + '''</div></a>
      <a class="svc reveal" href="services-demolition.html"><div><div class="svc-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 21h18M6 21V11l7-3v13M13 21V8l5 2v11M9 21v-4"/></svg></div><div class="svc-num">/ 05</div><div class="svc-title">Demolition &amp; Site Prep</div><div class="svc-desc">Demolition, hauling, fine grading, custom site work, and the one-off scope items that keep a project on schedule.</div></div><div class="svc-arrow">Explore ''' + ARROW + '''</div></a>
    </div>
  </div>
</section>
<section class="section alt" id="about">
  <div class="wrap split">
    <div class="split-copy">
      <div class="section-eyebrow">Who We Are</div>
      <h2 class="section-title">Built on experience.<br>Run on integrity.</h2>
      <p>Competitive Excavation has operated as a firm for more than a decade. Behind that decade, our managing partners bring excavation industry experience that traces back to the 1980s.</p>
      <p>We are licensed in both Utah and Arizona and we handle excavation across commercial and residential sectors, of varying scope and complexity. From subdivision phase work and school sites to convenience stores and visitor centers, we are the crew Southern Utah's general contractors trust to move dirt and move it right.</p>
      <a class="btn btn-primary" href="about.html">More About Us ''' + ARROW + '''</a>
    </div>
    <div class="mission-card">
      <div class="mission-label">Our Mission</div>
      <div class="mission-quote"><em>Inspire</em> our team members to perform with excellence and integrity, while providing <em>superior</em> service and satisfaction for our clients.</div>
      <div class="mission-meta">The standard we hold every operator, foreman, and project manager to.</div>
    </div>
  </div>
</section>
<section class="bigstats"><div class="wrap bigstats-grid">
  <div class="bigstat reveal"><div class="n">30+</div><div class="l">Featured Projects</div><div class="d">Across St. George &amp; beyond</div></div>
  <div class="bigstat reveal"><div class="n">10+</div><div class="l">Years As A Firm</div><div class="d">Built one project at a time</div></div>
  <div class="bigstat reveal"><div class="n">40+</div><div class="l">Years Operator Experience</div><div class="d">Roots back to the 1980s</div></div>
  <div class="bigstat reveal"><div class="n">2</div><div class="l">States Licensed</div><div class="d">Utah and Arizona</div></div>
</div></section>
<section class="section" id="projects">
  <div class="wrap">
    <div class="projects-head">
      <div><div class="section-eyebrow">Selected Work</div>
        <h2 class="section-title">A portfolio of dirt moved.</h2>
        <p class="section-lede">From corner gas stations to national park visitor centers, a sample of work completed across Southern Utah.</p></div>
      <a class="btn btn-ghost btn-sm" href="projects.html">All Projects ''' + ARROW + '''</a>
    </div>
    <div class="gallery">
      <a class="gcard reveal" href="projects.html"><div class="gcard-img"><img loading="lazy" src="assets/img/projects/tech-ridge-2.jpg" alt="Tech Ridge mass grading" /><span class="gcard-tag">Commercial</span></div><div class="gcard-body"><span class="nm">Tech Ridge</span><span class="mo">/ Mass Grading</span></div></a>
      <a class="gcard reveal" href="projects.html"><div class="gcard-img"><img loading="lazy" src="assets/img/projects/zion-visitor-center-1.jpg" alt="Zion Visitor Center site work" /><span class="gcard-tag">Commercial</span></div><div class="gcard-body"><span class="nm">Zion Visitor Center</span><span class="mo">/ Site Work</span></div></a>
      <a class="gcard reveal" href="projects.html"><div class="gcard-img"><img loading="lazy" src="assets/img/projects/prmi-building-1.jpg" alt="PRMI Building boulder wall" /><span class="gcard-tag">Commercial</span></div><div class="gcard-body"><span class="nm">PRMI Building</span><span class="mo">/ Rock Wall</span></div></a>
      <a class="gcard reveal" href="projects.html"><div class="gcard-img"><img loading="lazy" src="assets/img/projects/tech-ridge-5.jpg" alt="New roadway construction" /><span class="gcard-tag">Infrastructure</span></div><div class="gcard-body"><span class="nm">Tech Ridge Roadway</span><span class="mo">/ Roadway</span></div></a>
      <a class="gcard reveal" href="projects.html"><div class="gcard-img"><img loading="lazy" src="assets/img/projects/snow-canyon-hs-bleachers-3.jpg" alt="Snow Canyon High School site work" /><span class="gcard-tag">Institutional</span></div><div class="gcard-body"><span class="nm">Snow Canyon HS</span><span class="mo">/ Site Work</span></div></a>
      <a class="gcard reveal" href="projects.html"><div class="gcard-img"><img loading="lazy" src="assets/img/projects/glendale-mse-wall-3.jpg" alt="Glendale MSE retaining wall equipment" /><span class="gcard-tag">Infrastructure</span></div><div class="gcard-body"><span class="nm">Glendale MSE Wall</span><span class="mo">/ Retaining Wall</span></div></a>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head center"><div class="section-eyebrow">Where We Work</div>
      <h2 class="section-title">Serving all of Washington County.</h2>
      <p class="section-lede">Two St. George yards keeping crews and iron close to every job across Southern Utah.</p></div>
    <div class="area-grid">
      <a class="area-chip reveal" href="areas-st-george.html">''' + PIN + '''<div><div class="an">St. George</div><div class="as">Headquarters</div></div></a>
      <a class="area-chip reveal" href="areas-washington.html">''' + PIN + '''<div><div class="an">Washington</div><div class="as">Washington County</div></div></a>
      <a class="area-chip reveal" href="areas-hurricane.html">''' + PIN + '''<div><div class="an">Hurricane</div><div class="as">Washington County</div></div></a>
      <a class="area-chip reveal" href="areas-santa-clara.html">''' + PIN + '''<div><div class="an">Santa Clara</div><div class="as">Washington County</div></div></a>
      <a class="area-chip reveal" href="areas-ivins.html">''' + PIN + '''<div><div class="an">Ivins</div><div class="as">Washington County</div></div></a>
      <a class="area-chip reveal" href="areas-cedar-city.html">''' + PIN + '''<div><div class="an">Cedar City</div><div class="as">Iron County</div></div></a>
    </div>
  </div>
</section>
''' + CTA_BAND

HOME_SCHEMA = json.dumps({
  "@context": "https://schema.org", "@type": "GeneralContractor",
  "@id": BASE_URL + "#business", "name": "Competitive Excavation",
  "image": BASE_URL + "assets/img/og-image.jpg", "url": BASE_URL,
  "telephone": "+1-435-691-4356", "email": EMAIL, "priceRange": "$$", "foundingDate": "2014",
  "areaServed": ["St. George UT", "Washington UT", "Hurricane UT", "Santa Clara UT", "Ivins UT", "Cedar City UT", "Washington County UT"],
  "address": {"@type": "PostalAddress", "streetAddress": "446 S Mall Dr", "addressLocality": "St. George", "addressRegion": "UT", "postalCode": "84790", "addressCountry": "US"},
  "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "17:00"},
  "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in
                 ["Earth Moving & Mass Grading", "Wet & Dry Utilities", "Roadway Construction", "Rock & Retaining Walls", "Demolition & Site Prep"]]
}, indent=2)

# ================================================================ ABOUT
ABOUT_BODY = phero("assets/img/projects/glendale-mse-wall-3.jpg",
    [("About", "")], "The crew Southern Utah builds with.",
    "A decade as a firm, forty years of operator experience, and a reputation general contractors keep coming back to.") + '''
<section class="section"><div class="wrap split">
  <div class="split-copy">
    <div class="section-eyebrow">Our Story</div>
    <h2 class="section-title">Roots in the dirt since the 1980s.</h2>
    <p>Competitive Excavation has operated as a firm for more than a decade, incorporated and licensed to take on the full range of Southern Utah site work. But the experience behind the name runs deeper than the company itself.</p>
    <p>Our managing partners have been moving dirt in this region since the 1980s. That is four decades of knowing this ground: the caliche, the blue clay, the sandstone shelves, and the flash-flood washes that make Washington County excavation its own discipline.</p>
    <p>We are licensed in both Utah and Arizona, insured, and bonded. From subdivision phase work and school sites to convenience stores and national park visitor centers, we have built a portfolio Southern Utah's general contractors trust.</p>
  </div>
  <div class="split-media"><img loading="lazy" src="assets/img/projects/terrible-herbst-4.jpg" alt="Competitive Excavation crew on a Southern Utah job site" /></div>
</div></section>
<section class="section alt"><div class="wrap">
  <div class="mission-card" style="max-width:860px;margin:0 auto">
    <div class="mission-label">Our Mission</div>
    <div class="mission-quote"><em>Inspire</em> our team members to perform with excellence and integrity, while providing <em>superior</em> service and satisfaction for our clients.</div>
    <div class="mission-meta">It is a short sentence, but it decides how we hire, how we bid, and how we finish. Excellence and integrity on our side; service and satisfaction on yours.</div>
  </div>
</div></section>
<section class="bigstats"><div class="wrap bigstats-grid">
  <div class="bigstat reveal"><div class="n">30+</div><div class="l">Featured Projects</div><div class="d">Across St. George &amp; beyond</div></div>
  <div class="bigstat reveal"><div class="n">10+</div><div class="l">Years As A Firm</div><div class="d">Built one project at a time</div></div>
  <div class="bigstat reveal"><div class="n">40+</div><div class="l">Years Operator Experience</div><div class="d">Roots back to the 1980s</div></div>
  <div class="bigstat reveal"><div class="n">2</div><div class="l">States Licensed</div><div class="d">Utah and Arizona</div></div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head center"><div class="section-eyebrow">Why Builders Choose Us</div>
    <h2 class="section-title">Bid it once. Build it right.</h2>
    <p class="section-lede">General contractors keep our number because the dirt work is not where their schedule slips.</p></div>
  <div class="steps">
    <div class="step reveal"><h4>Licensed &amp; bonded</h4><p>Fully licensed in Utah and Arizona, insured, and bonded for commercial and residential scope.</p></div>
    <div class="step reveal"><h4>Own the ground</h4><p>Four decades reading Southern Utah soils, rock, and washes means fewer surprises after you break ground.</p></div>
    <div class="step reveal"><h4>Full site scope</h4><p>Earth moving, utilities, roadways, and rock walls under one crew. One number for the whole dirt package.</p></div>
    <div class="step reveal"><h4>Schedule-first</h4><p>We show up staffed and equipped so the trades behind us are never waiting on the pad.</p></div>
  </div>
</div></section>
''' + CTA_BAND

# ================================================================ SERVICES
SERVICES = {
 "earth-moving": dict(
   name="Earth Moving", hero="assets/img/projects/tech-ridge-2.jpg", split="assets/img/projects/bloomington-vacation-villas-3.jpg",
   sub="Mass grading, cut and fill, and site prep that set every project up to succeed.",
   lede="Before anyone pours a footing or sets a pipe, the dirt has to be right. Earth moving is the foundation of our business and the discipline our partners have practiced since the 1980s.",
   p2="We balance cut and fill to spec, build engineered pads, and shape sites so water goes where it should. On multi-acre commercial sites and single home lots alike, we move the volume, hit the grades, and hand off a site that is ready for the next trade.",
   included=["Mass excavation &amp; grading","Cut and fill / dirt balancing","Building pad construction","Site preparation &amp; clearing","Over-excavation &amp; structural fill","Rough &amp; fine grading to finished grade"],
   related=["tech-ridge","bloomington-vacation-villas","aspen-estates-elementary"],
   faq=[("How large a site can you grade?","From single residential lots to multi-acre commercial and subdivision sites. Our portfolio includes school sites, subdivision phases, and commercial pads across Washington County."),
        ("Do you handle the dirt balancing and export?","Yes. We balance cut and fill on site wherever possible to control cost, and we haul off or import material when the design calls for it."),
        ("Can you grade to a civil engineer's plan?","Absolutely. We build to the grading and drainage plan, shoot grades, and coordinate with your surveyor and civil engineer through to finished grade.")]),
 "utilities": dict(
   name="Utilities", hero="assets/img/projects/aspen-estates-elementary-4.jpg", split="assets/img/projects/dutch-brothers-coffee-6.jpg",
   sub="Wet and dry underground utilities for new builds, tie-ins, and full site development.",
   lede="Water, sewer, storm drain, and dry utility trenching, installed to grade and inspected to pass. Utilities are unforgiving work, and we treat them that way.",
   p2="From service laterals on a single building to full subdivision wet-utility packages, we trench, bed, install, and backfill to spec, coordinating tie-ins with the city and the other trades so the site keeps moving.",
   included=["Water line installation &amp; tie-ins","Sanitary sewer &amp; laterals","Storm drain &amp; detention","Dry utility trenching (power, gas, comm)","Manholes, catch basins &amp; structures","Trench bedding, backfill &amp; compaction"],
   related=["dutch-brothers-coffee","aspen-estates-elementary","terrible-herbst---washington-parkway"],
   faq=[("Do you install both wet and dry utilities?","Yes. Wet utilities (water, sewer, storm drain) and dry utility trenching for power, gas, and communications, including the structures that go with them."),
        ("Can you coordinate city tie-ins and inspections?","We build to the approved plans and coordinate tie-ins and inspections with the local jurisdiction so the line is right the first time."),
        ("Do you handle compaction testing?","We backfill and compact to spec and coordinate with the project's geotech for density testing on inspected trenches.")]),
 "roadways": dict(
   name="Roadways", hero="assets/img/projects/tech-ridge-5.jpg", split="assets/img/projects/retreat-at-sky-mountain-2.jpg",
   sub="Subgrade, base, and access-road construction for subdivisions and commercial sites.",
   lede="Roads are where grading, drainage, and compaction all have to come together. We build the subgrade and base that a durable road section depends on.",
   p2="Subdivision streets, commercial drive approaches, and access roads: we cut to subgrade, place and compact base course, and shape the section so the paving crew behind us can lay a road that lasts.",
   included=["Road cuts &amp; subgrade preparation","Base course placement &amp; compaction","Subdivision street construction","Commercial approaches &amp; drive lanes","Curb &amp; gutter coordination","Access &amp; haul road construction"],
   related=["tech-ridge","retreat-at-sky-mountain","prmi-building"],
   faq=[("Do you pave, or prep for paving?","We specialize in the earthwork side: subgrade, base, and section prep. We coordinate closely with the paving contractor so the handoff is clean and on schedule."),
        ("Can you build subdivision streets?","Yes. Subdivision phase work is a core part of our portfolio, including the street subgrade and base across multiple phases."),
        ("Do you handle the drainage that goes with the road?","Roadway drainage, storm structures, and grading are part of the same package we self-perform, so the water is handled as the road goes in.")]),
 "rock-walls": dict(
   name="Rock Walls", hero="assets/img/projects/prmi-building-1.jpg", split="assets/img/projects/glendale-mse-wall-4.jpg",
   sub="Engineered boulder walls, MSE retaining systems, and decorative rock work.",
   lede="Southern Utah is built on grade changes, and grade changes need walls. We build retaining structures that hold the hill and look like they belong to the landscape.",
   p2="From engineered MSE retaining walls on infrastructure projects to boulder walls that terrace a hillside lot, we place rock with the scale and precision the design demands, structural where it needs to be, beautiful where it shows.",
   included=["Engineered boulder / rip-rap walls","MSE (mechanically stabilized earth) walls","Retaining walls for cut &amp; fill slopes","Decorative &amp; landscape rock work","Slope stabilization","Terracing for hillside lots"],
   related=["prmi-building","glendale-mse-wall","kenworth-sales-building"],
   faq=[("Do you build engineered retaining walls?","Yes. We build to the wall engineer's design, including MSE systems on infrastructure projects such as the Glendale MSE wall in our portfolio."),
        ("Can you match the rock to the site?","We source and place boulder and rock that fits the Southern Utah landscape, both for structural walls and for decorative and terracing work."),
        ("How tall can a boulder wall go?","Wall height and design are set by the project engineer. We build tiered and single-lift walls to the approved plan and geotech requirements.")]),
 "demolition": dict(
   name="Demolition &amp; Site Prep", hero="assets/img/projects/terrible-herbst-2.jpg", split="assets/img/projects/terrible-herbst-3.jpg",
   sub="Demolition, hauling, fine grading, and the one-off scope that keeps a job on schedule.",
   lede="Every project has the line items that do not fit a category, the ones that stall a schedule when nobody owns them. We own them.",
   p2="Structure and slab demolition, hauling and export, fine grading ahead of flatwork, and the custom site work a plan set never fully captures. When the general needs it handled, this is the crew that handles it.",
   included=["Structure &amp; slab demolition","Concrete &amp; asphalt removal","Hauling, export &amp; import","Fine grading ahead of flatwork","Custom &amp; one-off site work","Site cleanup &amp; rough-to-finish prep"],
   related=["terrible-herbst","kenworth-sales-building","dutch-brothers-coffee"],
   faq=[("Do you do demolition as a standalone service?","Yes, and as part of a full site package. We handle structure and slab demolition, removal, and export."),
        ("Can you handle the odds-and-ends scope?","That is exactly what this service is for: the fine grading, hauling, and custom items that keep a project moving when they do not fit another trade."),
        ("Do you haul off the debris?","Yes. Hauling and export are part of the service, along with import of material when the site needs it.")]),
}

def service_page(key, s):
    active = "services"
    crumbs = [("Services", ""), (s["name"], "")]
    body = phero(s["hero"], crumbs, s["name"], s["sub"])
    body += '''<section class="section"><div class="wrap split">
  <div class="split-copy">
    <div class="section-eyebrow">%s</div>
    <h2 class="section-title">%s</h2>
    <p>%s</p><p>%s</p>
    %s
    <a class="btn btn-primary" href="contact.html">Get a Quote %s</a>
  </div>
  <div class="split-media"><img loading="lazy" src="%s" alt="%s work by Competitive Excavation" /></div>
</div></section>''' % ("Service", "What we bring to " + s["name"].replace("&amp; ", "") + ".",
                        s["lede"], s["p2"], check_list(s["included"]), ARROW, s["split"], s["name"])
    body += '''<section class="section alt"><div class="wrap">
  <div class="section-head center"><div class="section-eyebrow">How It Goes</div>
  <h2 class="section-title">A process built for the schedule.</h2></div>
  <div class="steps">
    <div class="step reveal"><h4>Walk &amp; scope</h4><p>We review the plans and the site, then scope the work against your schedule and budget.</p></div>
    <div class="step reveal"><h4>Bid it straight</h4><p>A clear, honest number with no games, usually back to you the same business day.</p></div>
    <div class="step reveal"><h4>Mobilize</h4><p>We show up staffed and equipped, coordinate with the other trades, and get to work.</p></div>
    <div class="step reveal"><h4>Finish clean</h4><p>Built to grade, inspected, and handed off ready for whatever comes next.</p></div>
  </div>
</div></section>'''
    body += mini_gallery(s["related"], heading="%s on the ground" % s["name"].replace("&amp; ", "& "),
                         lede="A look at real Southern Utah projects where we handled this scope.")
    faq_html, faq_schema = faq_block(s["faq"], heading="%s: common questions" % s["name"].replace("&amp; ", "& "))
    body += faq_html + CTA_BAND
    schema = json.dumps({"@context": "https://schema.org", "@type": "Service",
        "serviceType": s["name"].replace("&amp;", "&"), "provider": {"@type": "GeneralContractor", "name": "Competitive Excavation", "telephone": "+1-435-691-4356"},
        "areaServed": {"@type": "AdministrativeArea", "name": "Washington County, Utah"},
        "url": BASE_URL + "services-%s.html" % key}, indent=2)
    # combine service + faq schema into a graph
    schema = json.dumps({"@context": "https://schema.org", "@graph": [json.loads(schema), json.loads(faq_schema)]}, indent=2)
    title = "%s in St. George &amp; Southern Utah | Competitive Excavation" % s["name"].replace("&amp;", "&")
    desc = "%s Competitive Excavation serves St. George and all of Washington County. Licensed UT &amp; AZ. Call (435) 691-4356." % s["sub"]
    return page("services-%s.html" % key, title, desc, body, active=active, schema=schema)

# ================================================================ AREAS
AREAS = {
 "st-george": dict(name="St. George", county="Washington County", hero="assets/img/projects/tech-ridge-1.jpg", hq=True,
   blurb="St. George is home. Both of our yards sit inside the city, which means crews and iron are never far from your job. From Little Valley and Washington Fields to Divario and the Ledges, we have moved dirt across the fastest-growing corner of Utah.",
   spots=["Little Valley","Washington Fields","Bloomington","Dixie Downs","Divario","The Ledges","Green Valley","Downtown St. George"],
   related=["tech-ridge","zion-visitor-center","prmi-building"]),
 "washington": dict(name="Washington", county="Washington County", hero="assets/img/projects/terrible-herbst-washington-parkway-2.jpg",
   blurb="Just east of St. George along the I-15 corridor, the city of Washington has grown fast through Washington Fields, Coral Canyon, and Green Springs. We have run utility and site work along Washington Parkway and keep crews close to every job in town.",
   spots=["Washington Fields","Coral Canyon","Green Springs","Sienna Hills","Long Valley","Washington Parkway"],
   related=["terrible-herbst---washington-parkway","terrible-herbst","dutch-brothers-coffee"]),
 "hurricane": dict(name="Hurricane", county="Washington County", hero="assets/img/projects/zion-visitor-center-2.jpg",
   blurb="Hurricane is the gateway to Zion and one of the busiest growth markets in the county, from Sky Ranch and Copper Rock to the Sand Hollow corridor. We bring the same commercial and residential site work east on SR-9 that we run in St. George.",
   spots=["Sky Ranch","Copper Rock","Dixie Springs","Sand Hollow corridor","SR-9 / Zion gateway","Downtown Hurricane"],
   related=["zion-visitor-center","tech-ridge","aspen-estates-elementary"]),
 "santa-clara": dict(name="Santa Clara", county="Washington County", hero="assets/img/projects/snow-canyon-hs-bleachers-2.jpg",
   blurb="Tucked between St. George and Ivins against the red rock of Snow Canyon, Santa Clara pairs established neighborhoods with new hillside development. Its grade changes and rock make it a natural fit for our earthwork and rock-wall crews.",
   spots=["Snow Canyon corridor","Canyon View","The Gates","Santa Clara Heights","Old Town Santa Clara"],
   related=["snow-canyon-hs-bleachers","glendale-mse-wall","retreat-at-sky-mountain"]),
 "ivins": dict(name="Ivins", county="Washington County", hero="assets/img/projects/retreat-at-sky-mountain-2.jpg",
   blurb="Ivins is red-rock country: Kayenta, Padre Canyon, and the land around Tuacahn and Snow Canyon State Park. Building here means respecting the terrain, and that is where four decades of reading this ground pays off.",
   spots=["Kayenta","Padre Canyon","Tuacahn corridor","Snow Canyon State Park edge","Cliffrose"],
   related=["retreat-at-sky-mountain","glendale-mse-wall","prmi-building"]),
 "cedar-city": dict(name="Cedar City", county="Iron County", hero="assets/img/projects/glendale-mse-wall-4.jpg",
   blurb="An hour north up I-15 and a few thousand feet higher, Cedar City and Iron County bring their own soils, frost, and grades. Our Utah license and our range of equipment let us take our commercial and residential site work up the interstate.",
   spots=["Cedar Highlands","Fiddlers Canyon","SUU area","Enoch corridor","Cross Hollow"],
   related=["glendale-mse-wall","tech-ridge","kenworth-sales-building"]),
}

SERVICE_LINKS = [("Earth Moving","services-earth-moving.html"),("Utilities","services-utilities.html"),
                 ("Roadways","services-roadways.html"),("Rock Walls","services-rock-walls.html"),
                 ("Demolition &amp; Site Prep","services-demolition.html")]

def area_page(key, a):
    active = "areas"
    crumbs = [("Service Areas", ""), (a["name"], "")]
    hq_line = " Both Competitive Excavation yards are located right here in the city." if a.get("hq") else ""
    body = phero(a["hero"], crumbs, "Excavation in %s, Utah" % a["name"],
                 "Commercial &amp; residential site work across %s and %s." % (a["name"], a["county"]))
    body += '''<section class="section"><div class="wrap split">
  <div class="split-copy">
    <div class="section-eyebrow">%s, %s</div>
    <h2 class="section-title">Your %s excavation crew.</h2>
    <p>%s%s</p>
    <p>Whatever the scope, from a building pad to a full subdivision utility package, we bring the same licensed, insured, schedule-first crew to every job in %s.</p>
    <a class="btn btn-primary" href="contact.html">Request a %s Estimate %s</a>
  </div>
  <div class="split-media"><img loading="lazy" src="%s" alt="Excavation work near %s, Utah" /></div>
</div></section>''' % (a["name"], a["county"], a["name"], a["blurb"], hq_line, a["name"], a["name"], ARROW, a["hero"], a["name"])
    # services offered here
    cards = ''.join('<a class="area-chip reveal" href="%s"><div class="di" style="width:10px;height:10px;background:var(--accent);border-radius:2px;transform:rotate(45deg);flex-shrink:0"></div><div><div class="an">%s</div><div class="as">in %s</div></div></a>' % (url, nm, a["name"]) for nm, url in SERVICE_LINKS)
    body += '''<section class="section alt"><div class="wrap">
  <div class="section-head center"><div class="section-eyebrow">What We Do Here</div>
    <h2 class="section-title">Full site work in %s.</h2>
    <p class="section-lede">One crew for the whole dirt package, close to your %s job site.</p></div>
  <div class="area-grid">%s</div>
</div></section>''' % (a["name"], a["name"], cards)
    # neighborhoods
    spots = ''.join('<div class="area-chip">%s<div><div class="an">%s</div></div></div>' % (PIN, s) for s in a["spots"])
    body += '''<section class="section"><div class="wrap">
  <div class="section-head center"><div class="section-eyebrow">Neighborhoods &amp; Corridors</div>
    <h2 class="section-title">Working across %s.</h2></div>
  <div class="area-grid">%s</div>
</div></section>''' % (a["name"], spots)
    body += mini_gallery(a["related"], heading="Work from around the county",
                         lede="A sample of Southern Utah projects from our portfolio.")
    faq_html, faq_schema = faq_block([
        ("Do you serve %s?" % a["name"], "Yes. Competitive Excavation serves %s and all of %s from our two St. George yards, with earth moving, utilities, roadways, rock walls, and demolition." % (a["name"], a["county"])),
        ("Are you licensed to work in %s?" % a["name"], "We are fully licensed in Utah and Arizona, insured, and bonded for both commercial and residential work in %s." % a["name"]),
        ("How fast can you get a %s estimate back?" % a["name"], "Send us the scope and we respond fast, usually the same business day. Call (435) 691-4356 or use the estimate form."),
    ], heading="%s excavation: FAQ" % a["name"])
    body += faq_html + CTA_BAND
    schema = json.dumps({"@context": "https://schema.org", "@type": "GeneralContractor",
        "name": "Competitive Excavation", "telephone": "+1-435-691-4356", "url": BASE_URL + "areas-%s.html" % key,
        "image": BASE_URL + "assets/img/og-image.jpg",
        "address": {"@type": "PostalAddress", "streetAddress": "446 S Mall Dr", "addressLocality": "St. George", "addressRegion": "UT", "postalCode": "84790", "addressCountry": "US"},
        "areaServed": {"@type": "City", "name": "%s, Utah" % a["name"]}}, indent=2)
    schema = json.dumps({"@context": "https://schema.org", "@graph": [json.loads(schema), json.loads(faq_schema)]}, indent=2)
    title = "%s Excavation Contractor | Competitive Excavation" % a["name"]
    desc = "Excavation, utilities, roadways &amp; rock walls in %s, %s. Licensed UT &amp; AZ, based in St. George. Call (435) 691-4356 for a fast estimate." % (a["name"], a["county"])
    return page("areas-%s.html" % key, title, desc, body, active=active, schema=schema)

# ================================================================ PROJECTS
# curated display order for the 25 photo-bearing projects (strongest visuals first)
ORDER = ["tech-ridge","zion-visitor-center","prmi-building","glendale-mse-wall","terrible-herbst",
         "terrible-herbst---washington-parkway","dutch-brothers-coffee","snow-canyon-hs-bleachers",
         "aspen-estates-elementary","bloomington-vacation-villas","retreat-at-sky-mountain",
         "kenworth-sales-building","retreat-phase-2","phase-48","sunriver-villas","sunriver-villas-1",
         "phases-49-to-57","fremont","phase-42-and-43","villas-phase-6","villas-phase-5",
         "crimson-shadows","vintage-at-tabernacle","bloomington-phase-11","wcsw scale house & admin buildings"]
# projects with NO photos on the source site (honest name-only list)
PHOTOLESS = [("River Front Medical","commercial"),("Hampton Inn","commercial"),("Dino Mart","commercial"),
             ("Bath Fitters","commercial"),("PRMI South Access 1","commercial"),
             ("Black Ridge Cove","residential"),("River Front","residential"),
             ("Sun River","residential"),("Sky Vista","residential")]

FILTERS = '''<div class="filter-bar">
      <button class="filter active" data-f="all">All</button>
      <button class="filter" data-f="commercial">Commercial</button>
      <button class="filter" data-f="residential">Residential</button>
      <button class="filter" data-f="institutional">Institutional</button>
      <button class="filter" data-f="infrastructure">Infrastructure</button>
    </div>'''

def project_card(slug):
    p = MANIFEST.get(slug)
    if not p:
        return ""
    imgs = p["images"]; hero = imgs[0]["file"]; grp = p["fslug"]
    hidden = ''.join('<span class="lb-hidden" data-lb="%s" data-lb-group="%s" data-cap="%s"></span>' % (im["file"], grp, p["name"]) for im in imgs[1:])
    return ('<div class="gcard reveal" data-cat="%s"><div class="gcard-img" data-lb="%s" data-lb-group="%s" data-cap="%s">'
        '<img loading="lazy" src="%s" alt="%s job site in Southern Utah" /><span class="gcard-tag">%s</span>'
        '<span class="gcard-count">%s %d</span></div>'
        '<div class="gcard-body"><span class="nm">%s</span><span class="mo">/ %s</span></div>%s</div>') % (
        p["category"], hero, grp, p["name"], hero, p["name"], p["category"].title(),
        CAMERA, len(imgs), p["name"], p.get("meta", "Site Work"), hidden)

def projects_page():
    order = ORDER + [s for s in MANIFEST if s not in ORDER]
    cards = ''.join(project_card(s) for s in order)
    n = sum(1 for s in order if s in MANIFEST)
    chips = ''.join('<div class="proj" data-cat="%s"><span class="proj-tag">%s</span><div class="proj-name">%s</div><div class="proj-meta">/ Completed</div></div>' % (cat, cat.title(), nm) for nm, cat in PHOTOLESS)
    body = phero("assets/img/projects/tech-ridge-2.jpg", [("Projects", "")], "A portfolio of dirt moved.",
                 "%d photo-documented projects across St. George and Southern Utah, from corner gas stations to national park visitor centers." % n, cta=False)
    body += '''<section class="section"><div class="wrap">
  <div class="projects-head">
    <div><div class="section-eyebrow">Photo Galleries</div><h2 class="section-title">%d projects, documented.</h2>
    <p class="section-lede">Click any project to open its full photo gallery. Every image is a real Competitive Excavation job site.</p></div>
    %s
  </div>
  <div class="gallery">%s</div>
</div></section>
<section class="section alt"><div class="wrap">
  <div class="section-head"><div class="section-eyebrow">Also On The Record</div><h2 class="section-title">More completed work.</h2>
  <p class="section-lede">Additional projects delivered across Southern Utah.</p></div>
  <div class="proj-grid">%s</div>
</div></section>''' % (n, FILTERS, cards, chips)
    body += CTA_BAND
    return page("projects.html", "Projects | Competitive Excavation, Southern Utah Site Work",
                "%d photo-documented excavation projects across St. George &amp; Southern Utah: commercial, residential, institutional &amp; infrastructure. Real job-site galleries." % n,
                body, active="projects")

# ================================================================ CONTACT
def contact_page():
    body = phero("assets/img/projects/zion-visitor-center-1.jpg", [("Contact", "")], "Let's talk about your site.",
                 "Request an estimate or join the crew. We respond fast, usually the same business day.", cta=False)
    body += '''<section class="section"><div class="wrap cta-grid">
  <div>
    <div class="section-eyebrow">Request An Estimate</div>
    <h2 class="section-title" style="font-size:34px">Tell us about the project.</h2>
    <p style="color:var(--muted);margin:14px 0 26px">Site location, scope, and target start date are all we need to get you a number. Prefer to talk it through? Call the office and ask for Jared.</p>
    <div class="contact-rail">
      <div class="crow"><div class="ci">%s</div><div><div class="cl">Office</div><div class="cv"><a href="tel:%s">%s</a></div></div></div>
      <div class="crow"><div class="ci">%s</div><div><div class="cl">Dispatch Yard</div><div class="cv"><a href="tel:%s">%s</a></div></div></div>
      <div class="crow"><div class="ci">%s</div><div><div class="cl">Email</div><div class="cv"><a href="mailto:%s">%s</a></div></div></div>
      <div class="crow"><div class="ci">%s</div><div><div class="cl">Main Office</div><div class="cv">446 S Mall Dr, St. George, UT 84790</div></div></div>
      <div class="crow"><div class="ci">%s</div><div><div class="cl">Dispatch Yard</div><div class="cv">475 S Donlee Dr, St. George, UT 84770</div></div></div>
      <div class="crow"><div class="ci">%s</div><div><div class="cl">Hours</div><div class="cv">Mon&ndash;Fri, 7:00 AM &ndash; 5:00 PM</div></div></div>
    </div>
  </div>
  <div class="form-card" id="estimate">
    <h3>Request an Estimate</h3>
    <p class="sub">We will get back to you same business day.</p>
    <form class="demo-form" action="#" novalidate>
      <div class="field"><label>Name</label><input name="name" required placeholder="Your full name" /></div>
      <div class="two">
        <div class="field"><label>Email</label><input type="email" name="email" required placeholder="you@example.com" /></div>
        <div class="field"><label>Phone</label><input name="phone" placeholder="(435) 555-0100" /></div>
      </div>
      <div class="field"><label>Project Type</label><select name="project_type">
        <option>Earth Moving</option><option>Utilities</option><option>Roadways</option><option>Rock Walls</option><option>Demolition &amp; Site Prep</option><option>Multiple / Full Site Work</option></select></div>
      <div class="field"><label>Project Description</label><textarea name="description" placeholder="Site location, scope, target start date"></textarea></div>
      <button type="submit" class="form-submit">Send Request</button>
      <div class="form-note">Demo form. On the live site this delivers straight to Jared's inbox.</div>
    </form>
  </div>
</div></section>
<section class="section alt"><div class="wrap cta-grid">
  <div>
    <div class="section-eyebrow">Careers</div>
    <h2 class="section-title" style="font-size:34px">Join the crew.</h2>
    <p style="color:var(--muted);margin:14px 0 26px">Experienced operators, CDL drivers, and laborers: we are always looking for good people who take pride in the work. Tell us what you run and we will be in touch.</p>
    %s
  </div>
  <div class="form-card" id="apply">
    <h3>Apply Now</h3>
    <p class="sub">Build a career moving Southern Utah dirt.</p>
    <form class="demo-form" action="#" novalidate>
      <div class="field"><label>Name</label><input name="name" required placeholder="Your full name" /></div>
      <div class="two">
        <div class="field"><label>Email</label><input type="email" name="email" required placeholder="you@example.com" /></div>
        <div class="field"><label>Phone</label><input name="phone" placeholder="(435) 555-0100" /></div>
      </div>
      <div class="two">
        <div class="field"><label>Position</label><select name="position"><option>Equipment Operator</option><option>CDL Driver</option><option>Laborer</option><option>Foreman</option><option>Other</option></select></div>
        <div class="field"><label>Years Experience</label><input name="years" placeholder="e.g. 5" /></div>
      </div>
      <div class="field"><label>Tell us about yourself</label><textarea name="about" placeholder="Equipment experience, references, availability"></textarea></div>
      <button type="submit" class="form-submit">Apply Now</button>
      <div class="form-note">Demo form. On the live site this delivers straight to the hiring inbox.</div>
    </form>
  </div>
</div></section>''' % (
      PHONE_SVG, PHONE_TEL, PHONE, PHONE_SVG, DISPATCH_TEL, DISPATCH,
      '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>', EMAIL, EMAIL,
      PIN, PIN, '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
      check_list(["Competitive pay for experienced operators","Steady commercial &amp; residential work","Modern, well-maintained equipment","A crew that takes pride in finishing right"]))
    return page("contact.html", "Contact &amp; Careers | Competitive Excavation, St. George UT",
                "Request an excavation estimate or apply to join the crew. Call (435) 691-4356. Office: 446 S Mall Dr, St. George, UT. Licensed UT &amp; AZ.",
                body, active="contact")

# ================================================================ BUILD
def build():
    sizes = {}
    sizes["index.html"] = page("index.html",
        "Competitive Excavation | Southern Utah's Trusted Excavating Contractor",
        "Commercial &amp; residential excavation in St. George, UT. Earth moving, utilities, roadways, and rock walls. Licensed in Utah &amp; Arizona. 30+ completed projects. Call (435) 691-4356.",
        HOME_BODY, active="home", schema=HOME_SCHEMA)
    sizes["about.html"] = page("about.html",
        "About | Competitive Excavation, St. George, Utah",
        "A decade as a firm and 40+ years of operator experience. Licensed UT &amp; AZ. Meet the excavation crew Southern Utah's general contractors trust.",
        ABOUT_BODY, active="about")
    sizes["projects.html"] = projects_page()
    sizes["contact.html"] = contact_page()
    for k, s in SERVICES.items():
        sizes["services-%s.html" % k] = service_page(k, s)
    for k, a in AREAS.items():
        sizes["areas-%s.html" % k] = area_page(k, a)
    # sitemap + robots
    urls = ["", "about.html", "projects.html", "contact.html"] + \
           ["services-%s.html" % k for k in SERVICES] + ["areas-%s.html" % k for k in AREAS]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u in urls:
        sm += '  <url><loc>%s%s</loc><changefreq>monthly</changefreq></url>\n' % (BASE_URL, u)
    sm += '</urlset>\n'
    with open(os.path.join(REPO, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sm)
    with open(os.path.join(REPO, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % BASE_URL)
    print("Built %d pages:" % len(sizes))
    for k in sorted(sizes):
        print("  %-34s %6.1f KB" % (k, sizes[k] / 1024))
    print("  sitemap.xml + robots.txt")

if __name__ == "__main__":
    build()
