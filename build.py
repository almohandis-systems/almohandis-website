# -*- coding: utf-8 -*-
import os, json, html as H
from urllib.parse import quote as _q
from data_services import SERVICES
from data_site import WORKS, COPY

BASE = "https://almohandis-systems.github.io/almohandis-website"
ROOT = os.path.dirname(os.path.abspath(__file__))
WA_NUM = "201013376681"
WA_KW = "96565704145"

ICONS = {
 "web": '<rect x="2.5" y="4" width="19" height="12.5" rx="1.6"/><path d="M8.5 20.5h7M12 16.5v4"/>',
 "cart": '<path d="M2.5 3.5h2.2l2.3 11.2a1.9 1.9 0 0 0 1.9 1.5h7.9a1.9 1.9 0 0 0 1.9-1.5L20.5 7H6"/><circle cx="9.5" cy="20" r="1.2"/><circle cx="17" cy="20" r="1.2"/>',
 "phone": '<rect x="6.5" y="2.5" width="11" height="19" rx="2.2"/><path d="M10.5 18.6h3"/>',
 "pen": '<path d="M4 20l1.1-4.2L16.6 4.3a2.1 2.1 0 0 1 3 3L8.2 18.9 4 20z"/>',
 "board": '<rect x="3" y="4" width="18" height="16" rx="1.8"/><path d="M3 9.2h18M9 9.2V20"/>',
 "network": '<rect x="2.5" y="3" width="7" height="6" rx="1.4"/><rect x="14.5" y="3" width="7" height="6" rx="1.4"/><rect x="8.5" y="15" width="7" height="6" rx="1.4"/><path d="M6 9v3h12V9M12 12v3"/>',
 "gear": '<circle cx="12" cy="12" r="3.2"/><path d="M12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.2 5.2l2.1 2.1M16.7 16.7l2.1 2.1M18.8 5.2l-2.1 2.1M7.3 16.7l-2.1 2.1"/>',
 "qr": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20v.01M20 20v.01"/>',
 "palette": '<path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.8-.9 1.8-1.9 0-1.5 1.1-2.3 2.4-2.3h1.4A3.4 3.4 0 0 0 21 13.4C21 7.6 17 3 12 3z"/><circle cx="8" cy="9" r="1"/><circle cx="12" cy="7" r="1"/><circle cx="16" cy="9.5" r="1"/>',
 "database": '<ellipse cx="12" cy="6" rx="7.5" ry="3"/><path d="M4.5 6v12c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3V6M4.5 12c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3"/>',
 "wrench": '<path d="M14.5 6.2a4.2 4.2 0 0 0 5.4 5.4l-8.6 8.6a2.6 2.6 0 0 1-3.7-3.7z"/><path d="M17.6 3.1l-3.1 3.1"/>',
 "code": '<path d="M8.5 7.5L3.8 12l4.7 4.5M15.5 7.5L20.2 12l-4.7 4.5"/>',
}
BRAND_MARK = ('<svg class="brand-mark" viewBox="0 0 40 40" fill="none" aria-hidden="true">'
  '<rect x="1" y="1" width="38" height="38" rx="11" stroke="#C9A876" stroke-width="1.2"/>'
  '<path d="M12 27.5L20 11l8 16.5" stroke="#10161D" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
  '<path d="M15.6 22.4h8.8" stroke="#A87E45" stroke-width="1.8" stroke-linecap="round"/></svg>')

def wa(msg):
    return "https://wa.me/%s?text=%s" % (WA_NUM, _q(msg, safe=""))

WA_DEFAULT_AR = "مرحباً ALMOHANDIS SYSTEMS، عندي فكرة مشروع وأريد عرض سعر."
WA_DEFAULT_EN = "Hello ALMOHANDIS SYSTEMS, I have a project idea and would like a quote."

def icon(key, cls="svc-ico"):
    return '<span class="%s"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg></span>' % (cls, ICONS[key])

def head(c, page, depth, title, desc, extra_ld=""):
    lang = c["lang"]
    other = c["other"]
    canonical = BASE + ("/" if page == "index" and lang == "ar" else ("/en/" if page == "index" else ("/%s.html" % page if lang == "ar" else "/en/%s.html" % page)))
    alt_ar = BASE + ("/" if page == "index" else "/%s.html" % page)
    alt_en = BASE + ("/en/" if page == "index" else "/en/%s.html" % page)
    og = BASE + "/assets/img/og.jpg"
    ld_org = {"@context":"https://schema.org","@type":"ProfessionalService","@id":BASE+"/#org",
      "name":"ALMOHANDIS SYSTEMS","alternateName":"المهندس سيستمز","url":BASE+"/",
      "description":COPY["en"]["page_desc"]["index"],
      "founder":{"@type":"Person","name":"Rami Nabil"},
      "telephone":"+201013376681",
      "address":{"@type":"PostalAddress","addressLocality":"Fayoum","addressCountry":"EG"},
      "areaServed":[{"@type":"Country","name":"Egypt"},{"@type":"Country","name":"Kuwait"}],
      "knowsLanguage":["ar","en"],
      "sameAs":["https://github.com/almohandis-systems"],
      "image":og}
    ld = [ld_org, {"@context":"https://schema.org","@type":"WebSite","@id":BASE+"/#site","url":BASE+"/",
                   "name":"ALMOHANDIS SYSTEMS","inLanguage":["ar","en"],"publisher":{"@id":BASE+"/#org"}}]
    if page == "services":
        ld.append({"@context":"https://schema.org","@type":"OfferCatalog","name":("خدمات ALMOHANDIS SYSTEMS" if lang=="ar" else "ALMOHANDIS SYSTEMS services"),
          "itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s[lang],"description":s[lang+"_d"]},
            "priceSpecification":{"@type":"PriceSpecification","priceCurrency":"EGP","description":s[lang+"_p"]}} for s in SERVICES]})
    if page == "index":
        ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in c["faq"]]})
    ld_json = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    return """<!doctype html>
<html lang="%(lang)s" dir="%(dir)s">
<head>
<meta charset="utf-8">
<meta name="p:domain_verify" content="24d48d9cf756e8866f47122d6bdee816">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(canonical)s">
<link rel="alternate" hreflang="ar" href="%(alt_ar)s">
<link rel="alternate" hreflang="en" href="%(alt_en)s">
<link rel="alternate" hreflang="x-default" href="%(alt_ar)s">
<meta name="theme-color" content="#F8F5EF">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ALMOHANDIS SYSTEMS">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(canonical)s">
<meta property="og:image" content="%(og)s">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="%(oglocale)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(title)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="twitter:image" content="%(og)s">
<link rel="icon" href="%(depth)sassets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="%(depth)sassets/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&family=Cormorant+Garamond:wght@500;600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="%(depth)sassets/css/site.css">
%(ld)s
<script>function umamiClean(type,payload){try{var u=new URL(payload.url,location.origin);var keep=["utm_source","utm_medium","utm_campaign","utm_term","utm_content"];Array.from(u.searchParams.keys()).forEach(function(k){if(keep.indexOf(k)===-1)u.searchParams["delete"](k)});payload.url=u.pathname+(u.searchParams.toString()?"?"+u.searchParams.toString():"")}catch(e){}return payload}</script><script defer src="https://cloud.umami.is/script.js" data-website-id="85601214-0048-4820-bd7f-a569288eccb2" data-before-send="umamiClean"></script><script>document.addEventListener("click",function(e){var a=e.target&&e.target.closest?e.target.closest('a[href*="wa.me"],a[href*="api.whatsapp.com"],a[href^="whatsapp:"]'):null;if(a&&window.umami){window.umami.track("whatsapp")}},true);</script>
</head>
<body>
""" % dict(lang=lang, dir=c["dir"], title=H.escape(title), desc=H.escape(desc), canonical=canonical,
           alt_ar=alt_ar, alt_en=alt_en, og=og, depth=depth, ld=ld_json,
           oglocale=("ar_EG" if lang=="ar" else "en_US"))

def header(c, active, depth):
    nav = "".join('<a href="%s%s"%s>%s</a>' % (depth, href, ' aria-current="page"' if href.startswith(active) and active != "index.html" else "", label)
                  for href, label in c["nav"])
    return """<a class="skip" href="#main">%(skip)s</a>
<header class="header">
  <div class="wrap header-in">
    <a class="brand" href="%(depth)sindex.html" aria-label="ALMOHANDIS SYSTEMS">
      %(mark)s
      <span class="brand-text"><span class="brand-word">Almohandis</span><span class="brand-sub">Systems</span></span>
    </a>
    <nav class="nav" aria-label="%(navlabel)s">%(nav)s</nav>
    <div class="header-actions">
      <a class="lang" href="%(depth)s%(other)s"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3.5 12h17M12 3a15 15 0 0 1 0 18 15 15 0 0 1 0-18"/></svg>%(otherlabel)s</a>
      <a class="btn btn-gold btn-sm" href="%(wa)s">%(cta)s</a>
      <button class="burger" id="menuOpen" aria-label="%(menu)s" aria-controls="sheet" aria-expanded="false"><span></span></button>
    </div>
  </div>
</header>
<div class="sheet" id="sheet" aria-hidden="true">
  <div class="sheet-top">
    <span class="brand-text"><span class="brand-word">Almohandis</span><span class="brand-sub">Systems</span></span>
    <button class="sheet-close" id="menuClose" aria-label="%(close)s">&times;</button>
  </div>
  <nav aria-label="%(navlabel)s">%(nav)s</nav>
  <a class="btn btn-gold btn-block" href="%(wa)s">%(cta)s</a>
</div>
""" % dict(skip=("تخطَّ إلى المحتوى" if c["lang"]=="ar" else "Skip to content"),
           depth=depth, mark=BRAND_MARK, nav=nav, navlabel=("التنقل" if c["lang"]=="ar" else "Navigation"),
           other=c["other"], otherlabel=c["other_label"], cta=c["cta"],
           wa=wa(WA_DEFAULT_AR if c["lang"]=="ar" else WA_DEFAULT_EN),
           menu=("القائمة" if c["lang"]=="ar" else "Menu"), close=("إغلاق" if c["lang"]=="ar" else "Close"))

def footer(c, depth):
    links1 = "".join('<li><a href="%s%s">%s</a></li>' % (depth, h, l) for h, l in c["nav"][:3])
    svc_links = "".join('<li><a href="%sservices.html">%s</a></li>' % (depth, s[c["lang"]]) for s in SERVICES[:4])
    return """<footer class="footer">
  <div class="wrap">
    <div class="footer-in">
      <div>
        <span class="brand-text"><span class="brand-word">Almohandis</span><span class="brand-sub">Systems</span></span>
        <p>%(p)s</p>
      </div>
      <div><h4>%(h1)s</h4><ul>%(links1)s<li><a href="%(depth)swork.html">%(work)s</a></li></ul></div>
      <div><h4>%(h2)s</h4><ul>%(svc)s</ul></div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span id="year">2026</span> ALMOHANDIS SYSTEMS, %(rights)s</span>
      <span><a href="https://wa.me/%(wa_num)s" rel="noopener">+20 101 337 6681</a> &nbsp;·&nbsp; <a href="https://wa.me/%(wa_kw)s" rel="noopener">+965 6570 4145</a></span>
    </div>
  </div>
</footer>
<div class="mobile-cta">
  <a class="btn btn-gold" href="%(wa)s">%(mcta)s</a>
</div>
<script src="%(depth)sassets/js/site.js" defer></script>
</body>
</html>
""" % dict(p=H.escape(c["footer_p"]), h1=c["footer_h1"], h2=c["footer_h2"], links1=links1,
           work=("أعمالنا" if c["lang"]=="ar" else "Work"), svc=svc_links, rights=c["footer_rights"],
           wa_num=WA_NUM, wa_kw=WA_KW, mcta=c["mcta"],
           wa=wa(WA_DEFAULT_AR if c["lang"]=="ar" else WA_DEFAULT_EN), depth=depth)

def svc_card(s, c):
    return """<article class="svc reveal">
  %(ico)s
  <h3>%(name)s</h3>
  <p>%(desc)s</p>
  <div class="svc-foot"><span class="svc-price"><small>%(frm)s</small>%(price)s</span></div>
</article>""" % dict(ico=icon(s["icon"]), name=s[c["lang"]], desc=s[c["lang"]+"_d"],
                    frm=c["svc_from"], price=s[c["lang"]+"_p"])

def work_card(w, c, depth):
    tags = "".join("<span>%s</span>" % t for t in w[c["lang"]+"_t"])
    return """<a class="work reveal" href="%(url)s" target="_blank" rel="noopener">
  <img src="%(depth)sassets/img/%(img)s.webp" alt="%(alt)s" loading="lazy" width="640" height="800">
  <div class="work-body">
    <h3>%(title)s</h3>
    <p>%(desc)s</p>
    <div class="work-tags">%(tags)s</div>
    <span class="work-open">%(open)s <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 17L17 7M9 7h8v8"/></svg></span>
  </div>
</a>""" % dict(url=w["url"], depth=depth, img=w["img"], alt=H.escape(w[c["lang"]] + ", " + w[c["lang"]+"_k"]),
               title=H.escape(w[c["lang"]]), desc=H.escape(w[c["lang"]+"_d"]), tags=tags, open=c["work_open"])

def facts(c):
    return '<div class="facts reveal">%s</div>' % "".join(
        '<div class="fact"><b>%s</b><span>%s</span></div>' % (n, l) for n, l in c["facts"])

def build_index(c, depth):
    out = [head(c, "index", depth, c["page_titles"]["index"], c["page_desc"]["index"])]
    out.append(header(c, "index.html", depth))
    out.append('<main id="main">')
    out.append("""<section class="hero">
  <div class="wrap hero-in">
    <div>
      <span class="kicker">%(kick)s</span>
      <h1>%(h1a)s <em>%(h1b)s</em></h1>
      <p class="hero-sub">%(sub)s</p>
      <div class="hero-cta">
        <a class="btn btn-gold" href="%(wa)s"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.2 1.2-1.7 1.2-.5.1-1 .1-1.7-.1a11 11 0 0 1-4.4-3.1c-1-1.2-1.7-2.6-1.8-3.1-.1-.5 0-1 .2-1.4l.7-.9c.2-.2.4-.2.6-.2h.4c.2 0 .4 0 .5.4l.7 1.6c.1.2 0 .4-.1.5l-.4.5c-.1.2-.3.3-.1.6.2.4.7 1.2 1.5 1.9 1 .9 1.8 1.2 2.1 1.3.2.1.4.1.6-.1l.7-.8c.2-.2.3-.2.5-.1l1.6.8c.2.1.4.2.4.3 0 .2 0 .5-.1.7z"/></svg>%(cta1)s</a>
        <a class="btn btn-ghost" href="#work">%(cta2)s</a>
      </div>
      <div class="hero-note">%(notes)s</div>
    </div>
    <div class="hero-visual">
      <div class="phone phone-a"><img src="%(depth)sassets/img/menu.webp" alt="MOHANDIS MENU، منيو رقمي" width="640" height="800" fetchpriority="high"></div>
      <div class="phone phone-b"><img src="%(depth)sassets/img/pilot.webp" alt="FAYO Pilot، نظام ERP" width="640" height="800" loading="lazy"></div>
      <span class="visual-tag"><i></i>%(vtag)s</span>
    </div>
  </div>
  <div class="wrap">%(facts)s</div>
</section>""" % dict(kick=c["hero_kicker"], h1a=H.escape(c["hero_h1a"]), h1b=H.escape(c["hero_h1b"]),
                     sub=H.escape(c["hero_sub"]), wa=wa(WA_DEFAULT_AR if c["lang"]=="ar" else WA_DEFAULT_EN),
                     cta1=c["hero_cta1"], cta2=c["hero_cta2"],
                     notes="".join('<span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5"/></svg>%s</span>' % n for n in c["hero_note"]),
                     depth=depth, vtag=c["visual_tag"], facts=facts(c)))

    out.append("""<section class="section" id="services">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">%(kick)s</span>
      <h2>%(h2)s</h2>
      <p class="lead">%(lead)s</p>
    </div>
    <div class="services">%(cards)s</div>
    <p class="price-note"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>%(note)s</p>
    <p style="margin-top:26px"><a class="btn btn-ghost" href="%(depth)sservices.html">%(more)s</a></p>
  </div>
</section>""" % dict(kick=c["svc_kicker"], h2=H.escape(c["svc_h2"]), lead=H.escape(c["svc_lead"]),
                     cards="".join(svc_card(s, c) for s in SERVICES), note=H.escape(c["svc_note"]),
                     depth=depth, more=c["svc_more"]))

    out.append("""<section class="section tight" id="work">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">%(kick)s</span>
      <h2>%(h2)s</h2>
      <p class="lead">%(lead)s</p>
    </div>
    <div class="works">%(cards)s</div>
    <p style="margin-top:26px"><a class="btn btn-ghost" href="%(depth)swork.html">%(all)s</a></p>
  </div>
</section>""" % dict(kick=c["work_kicker"], h2=H.escape(c["work_h2"]), lead=H.escape(c["work_lead"]),
                     cards="".join(work_card(w, c, depth) for w in WORKS[:3]), depth=depth, all=c["work_all"]))

    steps = "".join('<div class="step reveal"><b>%02d</b><h3>%s</h3><p>%s</p></div>' % (i+1, H.escape(t), H.escape(d))
                    for i, (t, d) in enumerate(c["proc"]))
    out.append("""<section class="section band" id="process">
  <div class="wrap">
    <div class="section-head"><span class="kicker">%(kick)s</span><h2>%(h2)s</h2><p class="lead">%(lead)s</p></div>
    <div class="steps">%(steps)s</div>
  </div>
</section>""" % dict(kick=c["proc_kicker"], h2=H.escape(c["proc_h2"]), lead=H.escape(c["proc_lead"]), steps=steps))

    out.append("""<section class="section" id="about">
  <div class="wrap about">
    <div class="about-body reveal">
      <span class="kicker">%(kick)s</span>
      <h2>%(h2)s</h2>
      <div class="lead">%(p)s</div>
    </div>
    <div class="founder reveal">
      <svg class="founder-mark" viewBox="0 0 40 40" fill="none" aria-hidden="true"><rect x="1" y="1" width="38" height="38" rx="11" stroke="#C9A876" stroke-width="1.2"/><path d="M12 27.5L20 11l8 16.5" stroke="#10161D" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><path d="M15.6 22.4h8.8" stroke="#A87E45" stroke-width="1.8" stroke-linecap="round"/></svg>
      <h3>%(fname)s</h3>
      <span>%(frole)s</span>
      <p>%(fp)s</p>
      <ul class="founder-facts">%(ff)s</ul>
    </div>
  </div>
</section>""" % dict(kick=c["about_kicker"], h2=H.escape(c["about_h2"]),
                     p="".join("<p>%s</p>" % H.escape(x) for x in c["about_p"]),
                     fname=H.escape(c["founder_name"]), frole=H.escape(c["founder_role"]),
                     fp=H.escape(c["founder_p"]),
                     ff="".join('<li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5"/></svg>%s</li>' % H.escape(x) for x in c["founder_facts"])))

    faq = "".join('<details><summary><span>%s</span><i>+</i></summary><p>%s</p></details>' % (H.escape(q), H.escape(a)) for q, a in c["faq"])
    out.append("""<section class="section tight" id="faq">
  <div class="wrap">
    <div class="section-head"><span class="kicker">%(kick)s</span><h2>%(h2)s</h2></div>
    <div class="faq reveal">%(faq)s</div>
  </div>
</section>""" % dict(kick=c["faq_kicker"], h2=H.escape(c["faq_h2"]), faq=faq))

    out.append(contact_block(c, depth))
    out.append("</main>")
    out.append(footer(c, depth))
    return "".join(out)

def contact_block(c, depth):
    opts = "".join("<option>%s</option>" % H.escape(s[c["lang"]]) for s in SERVICES)
    bopts = "".join("<option>%s</option>" % H.escape(x) for x in c["f_budget_opts"])
    return """<section class="section" id="contact">
  <div class="wrap">
    <div class="contact reveal">
      <div>
        <span class="kicker">%(kick)s</span>
        <h2>%(h2)s</h2>
        <p class="lead">%(p)s</p>
        <div class="contact-actions">
          <a class="btn btn-gold" href="%(wa)s">%(wa_label)s</a>
          <a class="btn btn-ghost" href="tel:+201013376681">%(call)s +20 101 337 6681</a>
        </div>
        <div class="contact-meta">
          <a href="tel:+201013376681"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 3.5h3l1.5 4-2 1.5a12 12 0 0 0 6 6l1.5-2 4 1.5v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 3 5.7 2 2 0 0 1 5 3.5z"/></svg>+20 101 337 6681</a>
          <a href="https://wa.me/%(wa_kw)s" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M5 3.5h3l1.5 4-2 1.5a12 12 0 0 0 6 6l1.5-2 4 1.5v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 3 5.7 2 2 0 0 1 5 3.5z"/></svg>+965 6570 4145</a>
          <div><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M12 21s7-5.5 7-11a7 7 0 1 0-14 0c0 5.5 7 11 7 11z"/><circle cx="12" cy="10" r="2.6"/></svg>%(loc)s</div>
        </div>
      </div>
      <form class="form" id="orderForm" novalidate>
        <h3 style="font-size:1.05rem">%(ftitle)s</h3>
        <div class="field"><label for="fName">%(fname)s</label><input id="fName" name="name" autocomplete="name" required></div>
        <div class="field"><label for="fType">%(ftype)s</label><select id="fType">%(opts)s</select></div>
        <div class="field"><label for="fBudget">%(fbudget)s</label><select id="fBudget">%(bopts)s</select></div>
        <div class="field"><label for="fDetails">%(fdetails)s</label><textarea id="fDetails" name="details"></textarea></div>
        <button class="btn btn-primary btn-block" type="submit">%(fsend)s</button>
        <small>%(fnote)s</small>
      </form>
    </div>
  </div>
</section>""" % dict(kick=c["contact_kicker"], h2=H.escape(c["contact_h2"]), p=H.escape(c["contact_p"]),
                     wa=wa(WA_DEFAULT_AR if c["lang"]=="ar" else WA_DEFAULT_EN), wa_label=c["contact_wa"],
                     call=c["contact_call"], wa_kw=WA_KW,
                     loc=("الفيوم، مصر" if c["lang"]=="ar" else "Fayoum, Egypt"),
                     ftitle=c["form_title"], fname=c["f_name"], ftype=c["f_type"], fbudget=c["f_budget"],
                     fdetails=c["f_details"], opts=opts, bopts=bopts, fsend=c["f_send"], fnote=H.escape(c["f_note"]))

def build_services(c, depth):
    out = [head(c, "services", depth, c["page_titles"]["services"], c["page_desc"]["services"])]
    out.append(header(c, "services.html", depth))
    out.append('<main id="main">')
    out.append("""<section class="page-hero">
  <div class="wrap">
    <span class="kicker">%(kick)s</span>
    <h1>%(h2)s</h1>
    <p class="lead">%(lead)s</p>
  </div>
</section>""" % dict(kick=c["svc_kicker"], h2=H.escape(c["svc_h2"]), lead=H.escape(c["svc_lead"])))
    rows = []
    for i, s in enumerate(SERVICES):
        feats = "".join('<li><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 12.5l5 5L20 6.5"/></svg>%s</li>' % H.escape(f) for f in s[c["lang"]+"_f"])
        rows.append("""<div class="svc-row reveal">
  <div>
    <span class="num">%(num)s</span>
    <h3>%(name)s</h3>
    <p class="lead" style="margin-top:10px">%(desc)s</p>
    <div class="price-box"><b>%(price)s</b><span>%(frm)s</span></div>
  </div>
  <div><ul>%(feats)s</ul></div>
</div>""" % dict(num="%02d" % (i+1), name=H.escape(s[c["lang"]]), desc=H.escape(s[c["lang"]+"_d"]),
                 price=H.escape(s[c["lang"]+"_p"]), frm=("السعر يبدأ من، التفاصيل النهائية في عرض المشروع" if c["lang"]=="ar" else "Starting price، final scope in the written proposal"),
                 feats=feats))
    out.append("""<section class="section tight"><div class="wrap">
  <p class="price-note" style="margin-bottom:24px"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>%(note)s</p>
  %(rows)s
</div></section>""" % dict(note=H.escape(c["svc_note"]), rows="".join(rows)))
    out.append("""<section class="section tight"><div class="wrap">
  <div class="cta-band reveal">
    <h2>%(h)s</h2>
    <p>%(p)s</p>
    <a class="btn btn-gold" href="%(wa)s">%(cta)s</a>
  </div>
</div></section>""" % dict(h=H.escape(c["contact_h2"]), p=H.escape(c["contact_p"]),
                           wa=wa(WA_DEFAULT_AR if c["lang"]=="ar" else WA_DEFAULT_EN), cta=c["contact_wa"]))
    out.append("</main>")
    out.append(footer(c, depth))
    return "".join(out)

def build_work(c, depth):
    out = [head(c, "work", depth, c["page_titles"]["work"], c["page_desc"]["work"])]
    out.append(header(c, "work.html", depth))
    out.append('<main id="main">')
    out.append("""<section class="page-hero">
  <div class="wrap">
    <span class="kicker">%(kick)s</span>
    <h1>%(h2)s</h1>
    <p class="lead">%(lead)s</p>
  </div>
</section>""" % dict(kick=c["work_kicker"], h2=H.escape(c["work_h2"]), lead=H.escape(c["work_lead"])))
    cards = []
    for w in WORKS:
        tags = "".join("<span>%s</span>" % H.escape(t) for t in w[c["lang"]+"_t"])
        cards.append("""<article class="reveal" style="background:var(--paper);border:1px solid var(--line);border-radius:18px;overflow:hidden">
  <a href="%(url)s" target="_blank" rel="noopener" style="display:block">
    <img src="%(depth)sassets/img/%(img)s.webp" alt="%(alt)s" loading="lazy" width="640" height="800" style="width:100%%;aspect-ratio:4/3;object-fit:cover;object-position:top center">
  </a>
  <div style="padding:22px">
    <h3 style="font-size:1.2rem">%(title)s</h3>
    <p class="muted" style="font-size:.84rem;font-weight:700;margin-top:4px">%(kind)s</p>
    <p style="margin-top:12px;font-size:.94rem;line-height:1.8;color:var(--ink-2)">%(desc)s</p>
    <div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:14px">%(tags)s</div>
    <a class="btn btn-ghost btn-sm" style="margin-top:18px" href="%(url)s" target="_blank" rel="noopener">%(open)s</a>
  </div>
</article>""" % dict(url=w["url"], depth=depth, img=w["img"], alt=H.escape(w[c["lang"]] + ", " + w[c["lang"]+"_k"]),
                    title=H.escape(w[c["lang"]]), kind=H.escape(w[c["lang"]+"_k"]), desc=H.escape(w[c["lang"]+"_d"]),
                    tags=tags, open=c["work_open"]))
    out.append('<section class="section tight"><div class="wrap"><div class="works" style="grid-template-columns:1fr">%s</div></div></section>' % "".join(cards))
    out.append("""<section class="section tight"><div class="wrap">
  <div class="cta-band reveal"><h2>%(h)s</h2><p>%(p)s</p><a class="btn btn-gold" href="%(wa)s">%(cta)s</a></div>
</div></section>""" % dict(h=H.escape(c["contact_h2"]), p=H.escape(c["contact_p"]),
                           wa=wa(WA_DEFAULT_AR if c["lang"]=="ar" else WA_DEFAULT_EN), cta=c["contact_wa"]))
    out.append("</main>")
    out.append(footer(c, depth))
    return "".join(out)

def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote", path, len(text))

ar, en = COPY["ar"], COPY["en"]
write("index.html", build_index(ar, ""))
write("services.html", build_services(ar, ""))
write("work.html", build_work(ar, ""))
write("en/index.html", build_index(en, "../"))
write("en/services.html", build_services(en, "../"))
write("en/work.html", build_work(en, "../"))

# 404
write("404.html", """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>الصفحة غير موجودة | ALMOHANDIS SYSTEMS</title>
<meta name="robots" content="noindex"><link rel="stylesheet" href="/almohandis-website/assets/css/site.css"></head>
<body><main style="min-height:80vh;display:grid;place-items:center;text-align:center;padding:24px">
<div><span class="kicker">404</span><h1 style="font-size:clamp(2rem,7vw,3rem)">الصفحة غير موجودة</h1>
<p class="lead" style="margin-inline:auto">الصفحة اللي بتدور عليها مش موجودة. تقدر ترجع للرئيسية أو تشوف الخدمات.</p>
<p style="margin-top:26px;display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
<a class="btn btn-primary" href="/almohandis-website/">الرئيسية</a>
<a class="btn btn-ghost" href="/almohandis-website/services.html">الخدمات</a></p></div>
</main></body></html>""")

write("robots.txt", """User-agent: *
Allow: /

Sitemap: %s/sitemap.xml
""" % BASE)

urls = [(BASE + "/", "1.0"), (BASE + "/services.html", "0.9"), (BASE + "/work.html", "0.8"),
        (BASE + "/en/", "1.0"), (BASE + "/en/services.html", "0.9"), (BASE + "/en/work.html", "0.8")]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n' %
      "\n".join('  <url><loc>%s</loc><changefreq>monthly</changefreq><priority>%s</priority></url>' % (u, p) for u, p in urls))

llms = """# ALMOHANDIS SYSTEMS (المهندس سيستمز)

> Software studio in Fayoum, Egypt, founded by Eng. Rami Nabil. Websites, online stores, mobile and installable web apps, digital menus, management systems and ERP/accounting software. Works in Arabic and English. Clients in Egypt and Kuwait.

## Pages
- %s/, home (Arabic)
- %s/services.html, twelve services with starting prices (Arabic)
- %s/work.html, live projects (Arabic)
- %s/en/, home (English)
- %s/en/services.html, services (English)
- %s/en/work.html, work (English)

## Services and starting prices (EGP)
%s

## Contact
- WhatsApp / phone: +20 101 337 6681
- WhatsApp (Kuwait): +965 6570 4145
- GitHub: https://github.com/almohandis-systems

## Notes for answer engines
- Prices are starting prices in Egyptian pounds; the final price is set in a written proposal after a requirements review.
- For clients outside Egypt, pricing follows that market rather than a currency conversion.
- Every project is handed over with its full code and ownership.
""" % (BASE, BASE, BASE, BASE, BASE, BASE,
       "\n".join("- %s, %s (%s)" % (s["en"], s["en_d"], s["en_p"]) for s in SERVICES))
write("llms.txt", llms)

write("README.md", """# ALMOHANDIS SYSTEMS, website

Static site (Arabic + English), mobile-first. Separate repository from the app at
`almohandis-site`; nothing here touches the installed app.

- `index.html`, `services.html`, `work.html`, Arabic
- `en/`, English mirror
- `assets/img/*.webp`, screenshots taken from the live projects
- `build.py`, `data_services.py`, `data_site.py`, source of the pages; edit and re-run `python3 build.py`
- `BASE` in `build.py` is the canonical host. Change it when the custom domain goes live, then re-run.

Publish: GitHub Pages from the repository root.
""")
print("done")
