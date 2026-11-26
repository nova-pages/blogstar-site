"""EN landing page for international brands: /en/international-brands/  (python3 build-intl.py)
Reuses the template and styles of build-guide.py."""
import json, pathlib, html, datetime, re
E = lambda s: html.escape(s, quote=True)
URL = "https://blogstar.az/en/international-brands/"
TITLE = "Work with Azerbaijani Influencers — Blogstar, Your Local Partner in Baku"
DESC = "Entering Azerbaijan or launching a campaign there? Blogstar is a Baku-based influencer marketing agency since 2016 and the local partner of international brands such as Trendyol, Garnier and Dreame."
FAQ = [
("We are a foreign brand. Can we run an influencer campaign in Azerbaijan without a local office?",
 "Yes. Blogstar acts as your local team: we select and contract Azerbaijani influencers, manage briefs, content approval and publication, and report the results to you. You work with one agency contact from the first brief to the final report."),
("Which language do local influencers create content in?",
 "Most creators in Azerbaijan publish in Azerbaijani, and many also reach Russian-speaking audiences. We adapt your key messages to the local language and context so that the content feels native rather than translated."),
("Which platforms matter most in Azerbaijan?",
 "Instagram is the leading platform for brand collaborations in Azerbaijan, with Reels and Stories as the core formats. TikTok is an essential channel for reaching younger audiences. Most campaigns combine both."),
("Can you organise an event when our team visits Baku?",
 "Yes. In October 2026 we hosted the Trendyol delegation in Baku: a meeting with local influencers in a venue designed around Azerbaijani traditions. We plan the venue, décor, guest list, content capture and influencer coverage."),
("Do you work with agencies from other countries?",
 "Yes. We welcome international and regional agencies that need a local partner in Azerbaijan for influencer selection, campaign execution and reporting."),
("How do we start?",
 "Send a short brief to info@blogstar.az: your brand, product, goals, timing and approximate budget. We will reply with an influencer proposal for the Azerbaijani market."),
]
body = f"""
<p class="bc"><a href="/en/">Home</a> / For international brands</p>
<span class="tag">For international brands · Baku, Azerbaijan</span>
<h1>Your influencer marketing partner in Azerbaijan</h1>
<p class="lead">Launching in Azerbaijan, or want to reach Azerbaijani audiences? Blogstar has connected brands with local creators since 2016. We are the Baku team that plans, runs and reports your influencer campaigns, so you do not need one of your own.</p>

<div class="kp">
<div><b>10</b><span>years in Azerbaijani influencer marketing, since 2016</span></div>
<div><b>13.3M+</b><span>views · Trendyol Reels series, partner since 2023</span></div>
<div><b>1.7M+</b><span>views · Dreame, three campaigns in 2026</span></div>
</div>
<p class="note">Trendyol and Dreame figures are based on public Instagram data (October 2026).</p>

<h2>Why work with a local agency</h2>
<p>Azerbaijani audiences trust the creators they follow more than conventional advertising, but that trust is local: it depends on language, humour, cultural references and knowing who really influences whom. A local agency knows which creators fit your brand, what fair rates look like, and how to adapt a global message so that it feels native.</p>

<h2>What we do for international brands</h2>
<ul class="l">
<li><b>Market entry campaigns</b> — launch a brand, store, app or marketplace in Azerbaijan with a wave of local creators.</li>
<li><b>Influencer selection</b> — shortlists based on audience fit, engagement and previous brand work, not follower count alone.</li>
<li><b>Localisation</b> — your key messages adapted into Azerbaijani context, language and formats.</li>
<li><b>Campaign management</b> — briefs, contracts, content approval and publication, handled locally.</li>
<li><b>Performance and affiliate campaigns</b> — promo codes and tracked links tied to sales.</li>
<li><b>UGC and product shoots</b> — creator-made content you can reuse in your own advertising.</li>
<li><b>Events and brand visits</b> — product launches, influencer meetings and hosting your team in Baku.</li>
<li><b>Reporting</b> — views, reach and engagement in one clear final report.</li>
</ul>

<h2>Case: Trendyol in Azerbaijan</h2>
<p>Trendyol, one of Türkiye's largest e-commerce platforms, has worked with Blogstar since 2023. Together we have run affiliate and Reels campaigns with Azerbaijani influencers; the Reels series alone reached more than 13.3 million views. In October 2026 we hosted the Trendyol team in Baku for a meeting with local influencers, designed around Azerbaijani national heritage. <a href="/en/work/trendyol/">Read the case →</a></p>

<h2>International brands we have worked with</h2>
<p>Trendyol, Garnier, Godiva, Dreame, Yango and Flormar, alongside leading Azerbaijani brands such as Birbank, Kapital Bank and Kontakt Home. <a href="/en/#isler">See our work →</a></p>

<h2>How we work together</h2>
<ol class="steps">
<li><b>Brief.</b> You send your goals, product, timing and budget.</li>
<li><b>Proposal.</b> We return a strategy and an influencer shortlist for the Azerbaijani market.</li>
<li><b>Approval.</b> You approve the creators, formats and key messages.</li>
<li><b>Execution.</b> We manage production and publication locally and keep you updated.</li>
<li><b>Report.</b> You receive the results and recommendations for the next wave.</li>
</ol>

<h2>Frequently asked questions</h2>
<div class="faq">{"".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q,a in FAQ)}</div>

<p>Learn more about the local market in our guide: <a href="/en/influencer-marketing-azerbaijan/">Influencer marketing in Azerbaijan →</a></p>
"""
ld = [
 {"@context":"https://schema.org","@type":"WebPage","name":TITLE,"url":URL,"inLanguage":"en","description":DESC,"about":{"@id":"https://blogstar.az/#org"}},
 {"@context":"https://schema.org","@type":"Service","name":"Influencer marketing in Azerbaijan for international brands","serviceType":"Influencer marketing","areaServed":{"@type":"Country","name":"Azerbaijan"},"audience":{"@type":"BusinessAudience","name":"International brands and agencies"},"provider":{"@id":"https://blogstar.az/#org","@type":"Organization","name":"Blogstar","url":"https://blogstar.az/"}},
 {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},
 {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://blogstar.az/en/"},{"@type":"ListItem","position":2,"name":"For international brands","item":URL}]}]

# Same styles as the EN guide page
guide_src = pathlib.Path("build-guide.py").read_text(encoding="utf-8")
CSS = re.search(r'CSS = """(.*?)"""', guide_src, re.S).group(1)

doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(TITLE)}</title><meta name="description" content="{E(DESC)}">
<link rel="canonical" href="{URL}"><link rel="alternate" hreflang="en" href="{URL}">
<link rel="icon" type="image/png" href="/favicon.png"><meta name="theme-color" content="#000000">
<meta property="og:type" content="website"><meta property="og:site_name" content="Blogstar"><meta property="og:title" content="{E(TITLE)}"><meta property="og:description" content="{E(DESC)}"><meta property="og:url" content="{URL}"><meta property="og:image" content="https://blogstar.az/og.png"><meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style></head><body>
<header><div class="w"><a href="/en/" aria-label="Blogstar"><img src="/logo.png" alt="Blogstar"></a><nav><a href="/en/#isler">Work</a><a href="/en/influencer-marketing-azerbaijan/">Guide</a><a class="cta" href="/en/#elaqe">Contact</a></nav></div></header>
<main class="w">{body}
<div class="box"><h2>Planning a campaign in Azerbaijan?</h2><p>Tell us about your brand, goals and timing — we will prepare an influencer proposal for the Azerbaijani market. info@blogstar.az</p><a class="btn" href="mailto:info@blogstar.az?subject=Campaign%20in%20Azerbaijan">Send a brief</a></div></main>
<footer><div class="w"><span>© 2016–2026 Blogstar · Influencer marketing agency · Baku, Azerbaijan · online agency</span><span><a href="/en/">Home</a> · <a href="/en/influencer-marketing-azerbaijan/">Influencer marketing in Azerbaijan</a> · <a href="https://www.linkedin.com/company/blogstar-agency/">LinkedIn</a> · <a href="https://www.instagram.com/blogstar.az/">Instagram</a></span></div></footer>
</body></html>"""
p = pathlib.Path("en/international-brands"); p.mkdir(parents=True, exist_ok=True)
(p / "index.html").write_text(doc, encoding="utf-8")
sm = pathlib.Path("sitemap.xml").read_text(encoding="utf-8")
if URL not in sm:
    sm = sm.replace("</urlset>", f"  <url><loc>{URL}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod><priority>0.9</priority></url>\n</urlset>")
    pathlib.Path("sitemap.xml").write_text(sm, encoding="utf-8")
print("international page ok")
