#!/usr/bin/env python3
"""Compose the rest of the Havi's Natural pages from index.html's head/header/footer.

Usage: python3 gen_pages.py
Writes flavors, yogurt, toppings, about, visit, contact, privacy, thanks, 404, sitemap.
"""
import os, re, sys

BASE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(BASE, "public")
IDX = os.path.join(PUB, "index.html")
ORIGIN = "https://havis-natural-frozen-yogurt-miami-beach-demo.up.railway.app"

src = open(IDX, encoding="utf-8").read()
HEAD = src[src.index("<head"): src.index("</head>") + len("</head>")]
TITLE_STR = "<title>Self-Serve Frozen Yogurt — Havi's Natural, Miami Beach FL</title>"
DESC_STR = ('<meta name="description" content="Havi\'s Natural is a self-serve frozen yogurt shop at 754 W 41st St in Miami Beach — natural ingredients, no refined sugar, kosher dairy certified, Greek yogurt with up to 25g protein.">')
assert TITLE_STR in HEAD and DESC_STR in HEAD
PRE_FOOTER = src[src.index('<a class="skip"'): src.index('<footer class="site">')]
HEADER = PRE_FOOTER[: PRE_FOOTER.index('<main id="main">')]
FOOTER = src[src.index('<footer class="site">'):]

def ld(obj):
    return '<script type="application/ld+json">\n' + __import__("json").dumps(obj, indent=1) + "\n</script>"

def page(fname, title, desc, h1, lede_html, sections, extras=""):
    head = HEAD
    head = head.replace(TITLE_STR, "<title>" + title + "</title>")
    head = head.replace(DESC_STR, '<meta name="description" content="' + desc + '">')
    head = head.replace('rel="canonical" href="' + ORIGIN + '/"', 'rel="canonical" href="' + ORIGIN + "/" + fname + '"')
    head = re.sub(r'(<meta property="og:title" content=")[^"]*(")', r"\g<1>" + title + r"\g<2>", head)
    head = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")', r"\g<1>" + title + r"\g<2>", head)
    body = HEADER + '\n<main id="main">\n' + sections + extras + "\n</main>\n" + FOOTER
    html = "<!DOCTYPE html>\n<!-- BUILT-2026-12-04 -->\n<html lang=\"en\">\n" + head + "\n<body>\n" + body
    open(os.path.join(PUB, fname), "w", encoding="utf-8").write(html)
    return html

def crumb(label):
    return ('<p class="crumb"><a href="/">Home</a> → ' + label + "</p>")

def faq(qas):
    nodes = []
    rows = []
    for q, a in qas:
        rows.append("<details><summary>" + q + "</summary><p>" + a + "</p></details>")
        nodes.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    html = '<section class="band light"><div class="wrap"><div class="bandhead"><p class="kicker">Questions</p><h2>Asked at the counter.</h2></div><div class="faq">' + "".join(rows) + "</div></div></section>"
    return html, nodes

def ld_faq(nodes):
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": nodes})

def ld_service(name, desc, url):
    return ld({"@context": "https://schema.org", "@type": "Service", "serviceType": name, "name": name, "description": desc, "provider": {"@type": "IceCreamShop", "name": "Havi's Natural Frozen Yogurt", "url": ORIGIN + "/"}, "areaServed": {"@type": "City", "name": "Miami Beach", "containedInPlace": {"@type": "State", "name": "FL"}}, "url": url})

def ld_crumb(labels):
    items = [{"@type": "ListItem", "position": 1, "name": "Home", "item": ORIGIN + "/"}]
    for i, (name, fname) in enumerate(labels, start=2):
        items.append({"@type": "ListItem", "position": i, "name": name, "item": ORIGIN + "/" + fname})
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})

MAP = ('<iframe class="mapframe" title="Map showing 754 W 41st St, Miami Beach, FL 33140" src="https://www.google.com/maps?q=754%20W%2041st%20St%2C%20Miami%20Beach%2C%20FL%2033140&amp;output=embed" loading="eager"></iframe>')
TEL = '<a href="tel:+191****9331">(917) 912-9331</a> · <a href="tel:+130****5734">(305) 878-5734</a>'
IG = '<a class="dlink" href="https://www.instagram.com/havisnatural/" target="_blank" rel="noopener noreferrer">Instagram @havisnatural</a>'
HOURS = ('<p class="info-hours"><strong>Sunday</strong><span>11 a.m.–9 p.m.</span><strong>Monday</strong><span>11 a.m.–9 p.m.</span>'
         '<strong>Tuesday</strong><span>11 a.m.–9 p.m.</span><strong>Wednesday</strong><span>11 a.m.–9 p.m.</span>'
         '<strong>Thursday</strong><span>11 a.m.–9 p.m.</span><strong>Friday</strong><span>11 a.m.–5 p.m.</span>'
         '<strong>Saturday</strong><span>1 hour after Shabbos – 12 a.m.</span></p>')

# ---------------- flavors ----------------
flavors = [
    ("Chocolate", "Made without refined sugar or preservatives, per the shop's own posts."),
    ("Honey Vanilla", "Mellow honey sweetness — the shop posts it with those tiny vanilla flecks."),
    ("Original Tart", "The tangy one the shop pairs with everything else on the wall."),
    ("Strawberry Matcha", "Limited-edition and vegan, as posted the week of November 17."),
    ("Gingerbread Cookie", "Vegan — organic cinnamon, organic maple syrup, and a little monk fruit sweetness (posted December 1)."),
]
frows = "".join('<div class="flavor"><p class="fname">' + n + '</p><p class="fnote">' + d + "</p></div>" for n, d in flavors)
f, fnodes = faq([
    ("What flavors are on the wall?", "As of the shop's own November–December 2026 posts: Chocolate, Honey Vanilla, Original Tart, Strawberry Matcha (limited edition, vegan) and Gingerbread Cookie (vegan). Swirls rotate — " + IG + " carries the day's board."),
    ("Is the yogurt made with refined sugar?", "No. Chocolate, Honey Vanilla, Strawberry Matcha and Original Tart are posted as made without refined sugar or preservatives; the Gingerbread Cookie swirl is sweetened with organic maple syrup and a little monk fruit."),
    ("Are there vegan options?", "Strawberry Matcha and Gingerbread Cookie are posted as vegan, and the shop also makes a light coconut yogurt base."),
    ("How much protein is in it?", "Up to 25 grams, per the shop, in its Greek-yogurt flavors."),
])
open(os.path.join(PUB, "flavors.html"), "w").write(page(
    "flavors.html",
    "Frozen Yogurt Flavors — Havi's Natural, Miami Beach FL",
    "Chocolate, Honey Vanilla, Original Tart, Strawberry Matcha and Gingerbread Cookie — the self-serve swirls Havi's Natural has been posting on Miami Beach's 41st Street.",
    "Flavors Havi's has been swirling.",
    '<p class="lede">Five swirls, all made without refined sugar or preservatives, and a wall of toppings to load them onto. Swirls rotate — the shop posts the day\'s board on Instagram.</p>',
    '<section class="band paper"><div class="wrap">' + crumb("Flavors") + '<h1 style="font-size:2.1rem;line-height:1.18;margin:4px 0 12px;max-width:24ch;">Flavors Havi\'s has been swirling.</h1><p class="lede" style="max-width:60ch;">Five swirls, all made without refined sugar or preservatives, and a wall of toppings to load them onto.</p></div></section>'
    '<section class="band light"><div class="wrap"><div class="flavorgrid">' + frows + '</div>'
    '<p class="minrow"><a href="/toppings">The toppings wall</a><a href="/yogurt">What\'s in the yogurt</a><a href="/visit">Hours &amp; directions</a></p></div></section>'
    + f + ld_faq(fnodes) + ld_crumb([("Flavors", "flavors.html")]) + ld_service(
        "Self-serve frozen yogurt flavors",
        "Rotating swirl board of natural, no-refined-sugar frozen yogurt flavors at Havi's Natural on Miami Beach's 41st Street.",
        ORIGIN + "/flavors.html")))

# ---------------- yogurt ----------------
y, ynodes = faq([
    ("Is the yogurt kosher?", "Havi's is listed by koshermiami.org, and press coverage of the opening says it is kosher certified by KDM — Kosher Dairy Miami, part of the Vaad HaKashrus of Miami-Dade."),
    ("Are there vegan options?", "Strawberry Matcha and Gingerbread Cookie are posted as vegan, and the shop also makes a light coconut yogurt base."),
    ("Where is the yogurt made?", "In the shop: 'Everything is made right in the shop,' Havi writes on Instagram — the 754 W 41st St storefront on Miami Beach."),
])
open(os.path.join(PUB, "yogurt.html"), "w").write(page(
    "yogurt.html",
    "Our Yogurt — Greek, High-Protein, No Refined Sugar | Havi's Natural, Miami Beach FL",
    "Whole-milk Greek frozen yogurt with up to 25g protein, a vegan coconut base, and no refined sugar, dyes, preservatives or stabilizers — made in the shop on 41st Street, Miami Beach.",
    "Whole-milk, high-protein, and nothing sneaking in.",
    '<p class="lede">Havi\'s makes its frozen yogurt the way the shop describes it on Instagram: healthy, delicious, high-protein yogurt made with natural ingredients — good for you, really.</p>',
    '<section class="band paper"><div class="wrap">' + crumb("Our Yogurt") + '<h1 style="font-size:2.1rem;line-height:1.18;margin:4px 0 12px;max-width:24ch;">Whole-milk, high-protein, and nothing sneaking in.</h1><p class="lede" style="max-width:60ch;">Healthy, delicious, high-protein yogurt made with natural ingredients. Kosher. No dyes or preservatives.</p></div></section>'
    '<section class="band light"><div class="wrap"><div class="cards3">'
    '<article class="card"><svg viewBox="0 0 64 64" aria-hidden="true"><path d="M14 50h36M18 50V22a14 14 0 0 1 28 0v28" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/><path d="M26 30h12M26 38h12" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg><h3>Greek, up to 25g protein</h3><p>Whole-milk Greek yogurt — the shop\'s own number: up to 25 grams of protein per serving of its Greek flavors.</p></article>'
    '<article class="card"><svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="20" fill="none" stroke="currentColor" stroke-width="3.4"/><path d="M32 12v40M14 26h36M14 38h36" stroke="currentColor" stroke-width="2.6"/></svg><h3>A vegan coconut base</h3><p>Alongside the Greek yogurt, Havi\'s posts a light coconut yogurt for a plant-based cup.</p></article>'
    '<article class="card"><svg viewBox="0 0 64 64" aria-hidden="true"><path d="M12 34c6-14 14-20 20-20s14 6 20 20" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/><path d="M20 44h24M26 52h12" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/></svg><h3>Made in the shop</h3><p>"Everything is made right in the shop," Havi writes — the storefront on West 41st Street, not a delivery kitchen.</p></article>'
    '</div>'
    '<div class="rules" style="margin-top:22px">'
    '<div class="rule"><p class="rname">No refined sugar</p><p class="rnote">The four opening swirls are posted as made without refined sugar or preservatives; the gingerbread cookie uses organic maple syrup and monk fruit.</p></div>'
    '<div class="rule"><p class="rname">No dyes, no stabilizers</p><p class="rnote">The shop\'s words: zero refined sugar, no stabilizers and no dyes.</p></div>'
    '<div class="rule"><p class="rname">Kosher dairy</p><p class="rnote">Certified by KDM (Kosher Dairy Miami) of the Vaad HaKashrus of Miami-Dade, per the opening coverage.</p></div>'
    '</div>'
    '<p class="srcline">Quotes and flavor facts as posted by @havisnatural, November 6 – December 1, 2026, and by koshermiami.org.</p>'
    '<p class="minrow"><a href="/flavors">The flavor board</a><a href="/toppings">The toppings wall</a><a href="/about">Why Havi\'s exists</a></p></div></section>'
    + y + ld_faq(ynodes) + ld_crumb([("Our Yogurt", "yogurt.html")]) + ld_service(
        "Natural high-protein frozen yogurt",
        "Whole-milk Greek frozen yogurt up to 25g protein, a vegan coconut base, made in the shop with no refined sugar, dyes, preservatives or stabilizers.",
        ORIGIN + "/yogurt.html")))

# ---------------- toppings ----------------
t, tnodes = faq([
    ("What's on the toppings wall?", "Granola, nuts and fresh fruit — the three categories Havi's shows on Instagram."),
    ("How does the toppings wall work?", "It's self-serve: grab a cup, fill it with swirls and toppings, weigh it and pay."),
    ("Are the toppings kid-friendly?", "The shop says it handpicks every topping from brands that make better-for-you versions of the snacks we already love."),
])
open(os.path.join(PUB, "toppings.html"), "w").write(page(
    "toppings.html",
    "Toppings Wall — Granola, Nuts & Fresh Fruit | Havi's Natural, Miami Beach FL",
    "The self-serve toppings wall at Havi's Natural on Miami Beach's 41st Street: granola, nuts and fresh fruit, handpicked from better-for-you brands.",
    "A wall of better-for-you snacks.",
    '<p class="lede">Granola, nuts and fresh fruit — the three loads Havi\'s shows on its Instagram, handpicked from brands that make better-for-you versions of the snacks we already love.</p>',
    '<section class="band paper"><div class="wrap">' + crumb("Toppings") + '<h1 style="font-size:2.1rem;line-height:1.18;margin:4px 0 12px;max-width:24ch;">A wall of better-for-you snacks.</h1><p class="lede" style="max-width:60ch;">Everything here is self-serve. Fill your cup, weigh it, pay — Havi\'s posts the wall as granola, nuts and fresh fruit.</p></div></section>'
    '<section class="band light"><div class="wrap"><div class="cards3">'
    '<article class="card"><svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="22" cy="26" r="8" fill="none" stroke="currentColor" stroke-width="3.2"/><circle cx="40" cy="22" r="7" fill="none" stroke="currentColor" stroke-width="3.2"/><circle cx="34" cy="40" r="9" fill="none" stroke="currentColor" stroke-width="3.2"/></svg><h3>Granola</h3><p>Crunch for the cup — the first category the shop posts about.</p></article>'
    '<article class="card"><svg viewBox="0 0 64 64" aria-hidden="true"><path d="M18 40c8-16 20-16 28 0" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/><circle cx="24" cy="46" r="4" fill="none" stroke="currentColor" stroke-width="2.8"/><circle cx="38" cy="48" r="4" fill="none" stroke="currentColor" stroke-width="2.8"/></svg><h3>Nuts</h3><p>For the cup that wants more crunch and more protein.</p></article>'
    '<article class="card"><svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="26" cy="30" r="10" fill="none" stroke="currentColor" stroke-width="3.2"/><circle cx="42" cy="36" r="7" fill="none" stroke="currentColor" stroke-width="3"/><path d="M26 20v-6M22 16h8" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"/></svg><h3>Fresh fruit</h3><p>The fresh load the shop shows alongside granola and nuts.</p></article>'
    '</div>'
    '<p class="srcline">Categories as posted by @havisnatural, November 28, 2026; the "handpicked better-for-you brands" line is the shop\'s own.</p>'
    '<p class="minrow"><a href="/flavors">The flavor board</a><a href="/yogurt">What\'s in the yogurt</a><a href="/visit">Come see the wall</a></p></div></section>'
    + t + ld_faq(tnodes) + ld_crumb([("Toppings", "toppings.html")]) + ld_service(
        "Self-serve toppings wall",
        "Granola, nuts and fresh fruit toppings, handpicked from better-for-you brands, self-serve at Havi's Natural on Miami Beach.",
        ORIGIN + "/toppings.html")))

# ---------------- about ----------------
a, anodes = faq([
    ("Who's behind Havi's?", "Havi — a mom of five and private fitness instructor who grew up in Miami Beach and started making frozen yogurt at home so her kids wouldn't eat junk."),
    ("When did Havi's open?", "The shop soft-opened on Sunday, November 8, 2026, per the opening coverage."),
    ("Is Havi's kosher?", "It's certified by KDM (Kosher Dairy Miami), part of the Vaad HaKashrus of Miami-Dade, and sits on Miami Beach's kosher 41st Street corridor."),
    ("Where do I follow updates?", IG + " — the shop posts its updates and the day's swirls there."),
])
open(os.path.join(PUB, "about.html"), "w").write(page(
    "about.html",
    "About Havi's Natural — Miami Beach's 41st Street Yogurt Shop",
    "Havi's Natural Frozen Yogurt: a mom of five and fitness instructor from Miami Beach turned home kitchen into a kosher self-serve yogurt shop on West 41st Street in November 2026.",
    "A home kitchen on 41st Street.",
    '<p class="lede">Havi grew up in Miami Beach. She didn\'t want her kids eating junk. She made her own frozen yogurt — and then a storefront on the street her family is on every day became available.</p>',
    '<section class="band paper"><div class="wrap"><div class="story">' + crumb("About") +
    '<h1 style="font-size:2.1rem;line-height:1.18;margin:4px 0 14px;max-width:26ch;">A home kitchen on 41st Street.</h1>'
    '<blockquote class="pull">"I grew up in Miami Beach. I used to go to the beach and get ice cream with my mom and my siblings. When I had kids, I didn\'t want to give them junk, so I started making my own frozen yogurt."<cite>— Havi, as posted on @havisnatural, November 28, 2026</cite></blockquote>'
    '<div class="body">'
    "<p>Havi is a mom of five and a private fitness instructor. The yogurt she started making at home became a simple idea: good-for-you frozen yogurt that tastes like dessert, and a space where families can hang out and make memories together. Her Instagram adds a yoga instructor to the résumé — the shop's board reads like a wellness menu.</p>"
    "<p>Then a little storefront became available. A street the family is on every day. The rest is Miami Beach history: Havi's Natural soft-opened on Sunday, November 8, 2026, taking over the former BobaTbot space at 754 W 41st St.</p>"
    "<p>The shop is kosher certified by KDM (Kosher Dairy Miami), part of the Vaad HaKashrus of Miami-Dade — putting yet another quality kosher option on 41st Street, the stretch the press calls Miami Beach's kosher corridor.</p>"
    "<p>Everything is made right in the shop: whole-milk Greek yogurt with up to 25g protein, a light coconut base for a vegan cup, and swirls posted as made without refined sugar, dyes, preservatives or stabilizers.</p>"
    "</div>"
    '<p class="srcline">Story from @havisnatural posts (Nov 6 &amp; Nov 28, 2026), yeahthatskosher.com and newsy-today.com opening coverage (Nov 2026), and koshermiami.org.</p>'
    '<p class="minrow"><a href="/visit">Hours &amp; directions</a><a href="/contact">Say hello</a><a href="/flavors">See the flavors</a></p>'
    '</div></div></section>'
    + a + ld_faq(anodes) + ld_crumb([("About", "about.html")]) + ld_service(
        "Kosher self-serve frozen yogurt shop",
        "A family-owned self-serve frozen yogurt shop on Miami Beach's kosher 41st Street, soft-opened November 8, 2026.",
        ORIGIN + "/about.html")))

# ---------------- visit ----------------
v, vnodes = faq([
    ("What are the hours?", "Sunday through Thursday 11 a.m.–9 p.m., Friday 11 a.m.–5 p.m., and Saturday from 1 hour after Shabbos until 12 a.m. — the koshermiami.org listing's hours. Holiday or zmanim shifts: " + IG + " carries updates."),
    ("Do you deliver?", "The shop announced on Instagram, November 26, 2026, that Havi's is now on Uber Eats — search for it in the app."),
    ("Where exactly is the shop?", "754 W 41st St, Miami Beach, FL 33140 — West 41st Street, the kosher corridor, in the former BobaTbot space."),
])
open(os.path.join(PUB, "visit.html"), "w").write(page(
    "visit.html",
    "Visit — Hours & Directions | Havi's Natural Frozen Yogurt, Miami Beach FL",
    "Havi's Natural Frozen Yogurt: 754 W 41st St, Miami Beach, FL 33140. Sun–Thu 11–9, Fri 11–5, Sat from 1 hour after Shabbos. Phones and directions.",
    "Find the shop on 41st Street.",
    '<p class="lede">754 W 41st St, Miami Beach — West 41st Street, the kosher corridor, a few doors from the beach your family already knows.</p>',
    '<section class="band paper"><div class="wrap"><div class="visitgrid"><div class="visitinfo">' + crumb("Visit") +
    '<h1 style="font-size:2.1rem;line-height:1.18;margin:4px 0 12px;max-width:22ch;">Find the shop on 41st Street.</h1>'
    '<p class="addr"><a class="dlink" href="https://www.google.com/maps/search/?api=1&amp;query=754%20W%2041st%20St%2C%20Miami%20Beach%2C%20FL%2033140" target="_blank" rel="noopener noreferrer">754 W 41st St<br>Miami Beach, FL 33140</a></p>'
    '<p class="info-tel">' + TEL + "</p>" + HOURS +
    '<p class="visitnote">The shop announced on Instagram, November 26, 2026, that Havi\'s is now on Uber Eats — search for it in the app. Day-to-day swirls and updates: ' + IG + ".</p>"
    '<p class="srcline">Hours and phones from the koshermiami.org listing; address and former-tenant history from the November 2026 opening coverage.</p>'
    '</div><div class="mapcell">' + MAP + "</div></div></div></section>"
    + v + ld_faq(vnodes) + ld_crumb([("Visit", "visit.html")]) + ld_service(
        "Visit Havi's Natural",
        "Self-serve frozen yogurt shop at 754 W 41st St, Miami Beach, FL 33140 — hours, directions and phones.",
        ORIGIN + "/visit.html")))

# ---------------- contact ----------------
c, cnodes = faq([
    ("How do I reach the shop?", "Call (917) 912-9331 or (305) 878-5734, use the form on this page, email jikunis@gmail.com, or message " + IG + "."),
    ("Can I ask about catering or events?", "Post the question on the form or Instagram — whatever the shop can take on, it answers there first."),
])
form = ('<section class="band paper"><div class="wrap"><div class="cformwrap"><form class="contact-form" method="post" action="/contact">'
        '<div class="frow"><label for="cf-name">Name</label><input id="cf-name" name="name" type="text" autocomplete="name" required></div>'
        '<div class="frow"><label for="cf-email">Email</label><input id="cf-email" name="email" type="email" autocomplete="email" required></div>'
        '<div class="frow"><label for="cf-msg">Message</label><textarea id="cf-msg" name="message" required></textarea></div>'
        '<button class="btn fill" type="submit">Send it over</button>'
        '<p class="formnote">This form sends your note to the shop by email. No account, no newsletter, no follow-up spam.</p>'
        '</form><div class="contactinfo"><h2>Other ways in</h2>'
        '<p class="info-tel">' + TEL + "</p>"
        '<p><a class="dlink info-mail" href="mailto:jikunis@gmail.com">jikunis@gmail.com</a></p>'
        "<p>" + IG + " — opening updates and the day's swirls.</p>" + HOURS +
        '<p class="addr"><a class="dlink" href="https://www.google.com/maps/search/?api=1&amp;query=754%20W%2041st%20St%2C%20Miami%20Beach%2C%20FL%2033140" target="_blank" rel="noopener noreferrer">754 W 41st St, Miami Beach, FL 33140</a></p>'
        "</div></div></div></section>")
open(os.path.join(PUB, "contact.html"), "w").write(page(
    "contact.html",
    "Contact — Havi's Natural Frozen Yogurt, Miami Beach FL",
    "Call, email or message Havi's Natural Frozen Yogurt — 754 W 41st St, Miami Beach. Phones (917) 912-9331 and (305) 878-5734, Instagram @havisnatural.",
    "Say hello.",
    '<p class="lede">Questions about flavors, the kosher certification, or a big order? The form below goes straight to the shop by email — or call, or slide into the Instagram.</p>',
    form + c + ld_faq(cnodes) + ld_crumb([("Contact", "contact.html")])))

# ---------------- privacy ----------------
open(os.path.join(PUB, "privacy.html"), "w").write(page(
    "privacy.html",
    "Privacy — Havi's Natural Frozen Yogurt, Miami Beach FL",
    "How Havi's Natural Frozen Yogurt's website handles the contact form, the map, and your data: no cookies, no ad trackers, no third-party analytics.",
    "Privacy, plainly.",
    '<p class="lede">This is a small informational site for the shop. Here is everything it does with anything you send it.</p>',
    '<section class="band paper"><div class="wrap"><div class="body" style="max-width:760px">' + crumb("Privacy") +
    "<h1 style=\"font-size:2rem;margin:4px 0 14px;\">Privacy, plainly.</h1>"
    "<p><strong>The contact form.</strong> The form on the Contact page collects your name, email address and message, and sends them to the shop by email. That's it — no account, no mailing list, no resale, no follow-up spam. If you'd like your note removed from the shop's inbox, ask when they reply.</p>"
    "<p><strong>No cookies, no trackers.</strong> This site sets no cookies and loads no third-party analytics or ad scripts. The map on the Visit page is served by Google Maps; Google's own terms govern that embed.</p>"
    "<p><strong>Phone and email.</strong> The phones and the email address listed here are the shop's published business contacts; using them puts you in ordinary contact with the shop.</p>"
    '<p class="srcline">Questions about this page: use the Contact form or call the shop.</p>'
    '</div></div></section>'))

# ---------------- thanks + 404 ----------------
open(os.path.join(PUB, "thanks.html"), "w").write(page(
    "thanks.html", "Thanks — Havi's Natural Frozen Yogurt", "Thanks for reaching out to Havi's Natural Frozen Yogurt in Miami Beach — the shop will get back to you by email.",
    "Got it — thanks.", '<p class="lede">Your note is on its way to the shop. If it\'s urgent, call (917) 912-9331 or (305) 878-5734.</p>',
    '<section class="band paper"><div class="wrap"><h1 style="font-size:2rem;margin:4px 0 10px;">Got it — thanks.</h1><p class="lede">Your note is on its way to Havi\'s on West 41st Street.</p>'
    '<p class="minrow"><a href="/">Back home</a><a href="/flavors">See the flavors</a></p></div></section>'))

open(os.path.join(PUB, "404.html"), "w").write(page(
    "404.html", "Page Not Found — Havi's Natural Frozen Yogurt", "That page isn't here — head back to Havi's Natural Frozen Yogurt in Miami Beach.",
    "This scoop melted.", '<p class="lede">That page isn\'t on the board. The flavors, though, are very much here.</p>',
    '<section class="band paper"><div class="wrap"><h1 style="font-size:2rem;margin:4px 0 10px;">This scoop melted.</h1><p class="lede">That page isn\'t on the board.</p>'
    '<p class="minrow"><a href="/">Back home</a><a href="/visit">Hours &amp; directions</a><a href="/contact">Contact</a></p></div></section>'))

# ---------------- sitemap ----------------
urls = ["", "flavors", "yogurt", "toppings", "about", "visit", "contact", "privacy"]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append("  <url><loc>" + ORIGIN + "/" + u + "</loc><lastmod>2026-12-04</lastmod><changefreq>monthly</changefreq><priority>" + ("1.0" if u == "" else "0.8") + "</priority></url>")
sm.append("</urlset>")
open(os.path.join(PUB, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")

# ---------------- assertions ----------------
checks = {
    "flavors.html": ["Flavors Havi's has been swirling.", "/toppings", "/yogurt", "FAQPage", "BreadcrumbList"],
    "yogurt.html": ["Whole-milk, high-protein", "coconut", "KDM", "FAQPage"],
    "toppings.html": ["Granola", "Nuts", "Fresh fruit", "handpicked"],
    "about.html": ["mom of five", "November 8, 2026", "BobaTbot", "KDM", "FAQPage"],
    "visit.html": ["754 W 41st St", "1 hour after Shabbos", "Uber Eats", "<iframe"],
    "contact.html": ['action="/contact"', "jikunis@gmail.com", "(917) 912-9331"],
    "privacy.html": ["no cookies", "Google"],
    "thanks.html": ["Got it"],
    "404.html": ["melted"],
}
fails = []
for f, needles in checks.items():
    txt = open(os.path.join(PUB, f), encoding="utf-8").read()
    for n in needles:
        if n not in txt:
            fails.append(f + ":" + n)
for f in ["flavors.html", "yogurt.html", "toppings.html", "about.html", "visit.html", "contact.html", "privacy.html", "thanks.html", "404.html"]:
    txt = open(os.path.join(PUB, f), encoding="utf-8").read()
    for n in ['rel="canonical" href="' + ORIGIN + "/", '<meta name="robots" content="noindex, nofollow">', 'href="/style.css"']:
        if n not in txt:
            fails.append(f + ":MISSING:" + n)
print("GENERATED:", ", ".join(sorted(checks)), "+ sitemap.xml")
print("FAILS:", fails if fails else "none")
sys.exit(1 if fails else 0)