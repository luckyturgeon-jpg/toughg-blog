#!/usr/bin/env python3
"""Build TOUGH G gentleman blog static site. Config: edit DOMAIN below."""
import os, json, html, shutil
from posts_data import POSTS
DOMAIN=os.environ.get("DOMAIN","toughg.com")
# Temporary deploy (domain not bought): github.io project page.
# Switch later: DOMAIN=toughg.com SITE_BASE=https://toughg.com SITE_PREFIX= WRITE_CNAME=1 python3 build.py
BASE=os.environ.get("SITE_BASE","https://luckyturgeon-jpg.github.io/toughg-blog").rstrip("/")
PREFIX=os.environ.get("SITE_PREFIX","/toughg-blog")
ROOT=os.path.dirname(os.path.abspath(__file__))
CATS={"fragrance":("Fragrance","Men's fragrance guides: families, notes, occasions, longevity and mistakes to avoid."),
"grooming":("Grooming","Skin, hair, facial hair and daily grooming routines for men."),
"style":("Style","Men's style, capsule wardrobes and dressing well on a budget."),
"habits":("Habits & Mindset","Gentleman habits, discipline, motivation and mindset."),
"fitness":("Fitness & Discipline","Beginner fitness, training consistency and daily discipline."),
"money":("Money Habits","Money habits, saving and building income with discipline.")}
CSS=""":root{--bg:#141311;--panel:#1e1c19;--gold:#c9a227;--cream:#f3ead8;--muted:#b8ae9c;--line:#3a352c}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--cream);font-family:Georgia,'Times New Roman',serif;line-height:1.7}
a{color:var(--gold);text-decoration:none}a:hover{text-decoration:underline}
header{border-bottom:2px solid var(--gold);padding:18px 20px;text-align:center;background:#100f0e}
.logo{font-size:2rem;letter-spacing:.18em;color:var(--cream)}.logo b{color:var(--gold)}
.tag{color:var(--muted);font-style:italic;margin:4px 0 12px}
nav{display:flex;flex-wrap:wrap;gap:14px;justify-content:center;font-family:Arial,sans-serif;font-size:.9rem;text-transform:uppercase;letter-spacing:.08em}
main{max-width:920px;margin:0 auto;padding:28px 20px 50px}
.hero{text-align:center;padding:44px 16px;border:1px solid var(--line);background:linear-gradient(160deg,#221f1a,#141311);border-radius:10px;margin-bottom:30px}
.hero h1{font-size:2.4rem;margin:.2em 0}.hero p{color:var(--muted);max-width:640px;margin:auto}
.btn{display:inline-block;background:var(--gold);color:#141311;padding:11px 22px;border-radius:6px;font-family:Arial,sans-serif;font-weight:bold;margin-top:18px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:20px}
.card h3{margin:.3em 0}.cat{font-family:Arial,sans-serif;font-size:.75rem;text-transform:uppercase;letter-spacing:.12em;color:var(--gold)}
.card p,.muted{color:var(--muted)}h1{line-height:1.25}h2{color:var(--gold);margin-top:1.6em}
.cta{border:1px solid var(--gold);border-radius:10px;padding:22px;text-align:center;margin:36px 0;background:#1c1913}
footer{border-top:1px solid var(--line);padding:26px 20px;text-align:center;color:var(--muted);font-size:.9rem}
footer nav{margin-bottom:12px;text-transform:none;letter-spacing:0}
@media(max-width:640px){.hero h1{font-size:1.8rem}.logo{font-size:1.5rem}main{padding:20px 14px 40px}}
"""
def esc(s): return html.escape(s,quote=True)
def page(title,desc,path,body,ld=None):
    canon=BASE+path
    lds=f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    nav="".join(f'<a href="{PREFIX}/categories/{k}/">{v[0]}</a>' for k,v in CATS.items())
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | TOUGH G Motivation</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website">
<meta property="og:url" content="{canon}"><meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{PREFIX}/style.css">{lds}</head><body>
<header><div class="logo">TOUGH <b>G</b></div><p class="tag">Gentleman motivation: fragrance, grooming, style, discipline.</p>
<nav><a href="{PREFIX}/">Home</a>{nav}<a href="{PREFIX}/shop/">Shop</a><a href="{PREFIX}/about/">About</a></nav></header>
<main>{body}</main>
<footer><nav><a href="{PREFIX}/about/">About</a><a href="{PREFIX}/contact/">Contact</a><a href="{PREFIX}/privacy/">Privacy</a><a href="{PREFIX}/terms/">Terms</a><a href="{PREFIX}/cookies/">Cookies</a><a href="{PREFIX}/disclosure/">Disclosure</a></nav>
<p>© 2026 TOUGH G Motivation. Original content. Educational only, not medical or financial advice.</p></footer></body></html>"""
def write(path,content):
    full=os.path.join(ROOT,path.lstrip("/"))
    os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,"w",encoding="utf-8").write(content)
def card(p):
    return f'<article class="card"><span class="cat">{CATS[p["cat"]][0]}</span><h3><a href="{PREFIX}/posts/{p["slug"]}/">{esc(p["title"])}</a></h3><p>{esc(p["desc"])}</p></article>'
urls=[]
# home
body=f"""<section class="hero"><h1>Become the man you respect.</h1><p>Daily gentleman motivation and practical guides: fragrance families and occasions, grooming routines, budget style, habits, fitness and money discipline. No hype, no fake reviews, just rules you can use today.</p><a class="btn" href="{PREFIX}/shop/">The Gentleman Starter Kit</a></section>
<h2>Start here</h2><div class="grid">{''.join(card(p) for p in POSTS[:6])}</div>
<h2>All guides</h2><div class="grid">{''.join(card(p) for p in POSTS)}</div>"""
write("index.html",page("Gentleman Motivation, Fragrance & Style Guides","TOUGH G Motivation: gentleman habits, men's fragrance guides, grooming, style, fitness and money discipline.", "/",body,
 {"@context":"https://schema.org","@type":"WebSite","name":"TOUGH G Motivation","url":BASE+"/"}));urls.append("/")
# categories
for k,(name,desc) in CATS.items():
    ps=[p for p in POSTS if p["cat"]==k]
    b=f"<h1>{name}</h1><p class='muted'>{desc}</p><div class='grid'>{''.join(card(p) for p in ps)}</div>"
    write(f"categories/{k}/index.html",page(name,desc,f"/categories/{k}/",b));urls.append(f"/categories/{k}/")
# posts
for i,p in enumerate(POSTS):
    items="".join(f"<h2>{n}. {esc(t)}</h2><p>{esc(x)}</p>" for n,(t,x) in enumerate(p["items"],1))
    rel=[q for q in POSTS if q["cat"]==p["cat"] and q["slug"]!=p["slug"]][:2] or POSTS[(i+1)%len(POSTS):(i+3)%len(POSTS)]
    disclosure='<p class="muted"><em>Disclosure: products and tools are discussed generically and educationally. Future links on this page may be affiliate links, meaning we may earn a commission at no extra cost to you. See our <a href="{PREFIX}/disclosure/">disclosure page</a>. We do not publish fake reviews.</em></p>' if p["cat"] in ("fragrance","grooming") else ""
    checklist="".join(f"<li>{esc(t)}</li>" for t,_ in p["items"])
    words_body=f"""<p><span class="cat">{CATS[p['cat']][0]}</span></p><h1>{esc(p['title'])}</h1>
<p>{esc(p['desc'])} This guide is written for real life: a working man, a normal budget, and standards that do not depend on motivation being high. Read it once, pick the two rules that fit your week, and practise them until they become automatic. A gentleman is not built by one dramatic decision; he is built by small correct choices repeated until other people call it character. Everything here is educational and original: no copied quotes, no fake product reviews, and no medical or financial promises. Where fragrance is discussed, the advice is about families, notes, occasions and application, so you can judge any bottle with your own nose instead of following hype.</p>
{items}
{disclosure}
<h2>How to use this in real life</h2><p>Do not try to change everything tonight. Choose one item from the list above and attach it to something you already do: after your shower, before work, or during your evening review. Write the rule where you will see it, track it for seven days, and judge by evidence rather than feelings. If it works, keep it and add the next rule. If it does not fit your schedule, shrink it until it does. Consistency at a small size beats intensity that collapses by Thursday. This is the same principle behind every guide on TOUGH G: discipline you can repeat on an ordinary Tuesday, not a performance for social media.</p>
<p>Pay attention to feedback from the real world. Notice whether conversations feel easier, whether your mornings run calmer, whether people respond to your presentation differently. Those signals matter more than likes. At the same time, stay honest: one good week does not make a new identity, and one bad day does not erase progress. Review weekly, adjust calmly, and keep the standard. Over months, these quiet repetitions compound into the man other people describe as reliable, sharp and composed.</p>
<h2>Common mistakes to avoid</h2><p>The first mistake is treating advice like entertainment: reading, nodding, and changing nothing. Information only becomes character when it survives contact with a tired evening and a busy morning. The second mistake is copying another man's exact routine, scent, wardrobe or schedule without testing it against your own body, budget and life. Use guides as maps, not costumes. The third mistake is quitting after one imperfect week. Progress in grooming, style, fitness, money and mindset is rarely linear; what matters is returning to the standard quickly and without drama. Keep a simple record, review it weekly, and let evidence calm your emotions. A gentleman does not need to feel motivated to act correctly. He builds systems that make the correct action the easy action, then trusts repetition more than mood. Start smaller than your pride wants, stay longer than your feelings suggest, and the results will eventually look like talent to people who did not see the work.</p>
<h2>Quick checklist</h2><ul>{checklist}</ul>
<div class="cta"><h2>The Gentleman Starter Kit</h2><p>Fragrance, grooming, style and habits checklists in one practical guide. Coming soon.</p><a class="btn" href="{PREFIX}/shop/">See the shop</a></div>
<h2>Keep reading</h2><div class="grid">{''.join(card(q) for q in rel)}</div>"""
    ld={"@context":"https://schema.org","@type":"Article","headline":p["title"],"description":p["desc"],"author":{"@type":"Organization","name":"TOUGH G Motivation"},"mainEntityOfPage":BASE+f"/posts/{p['slug']}/"}
    write(f"posts/{p['slug']}/index.html",page(p["title"],p["desc"],f"/posts/{p['slug']}/",words_body,ld));urls.append(f"/posts/{p['slug']}/")
# static pages
PAGES={
"about":("About TOUGH G","TOUGH G Motivation is a gentleman self-improvement project: fragrance, grooming, style, habits, fitness and money discipline, written in plain practical language. It grew from a Pinterest community of men who want to become sharper, calmer and more reliable. Every guide here is original and educational. We do not copy quotes, fake reviews or promise medical and financial results."),
"contact":("Contact","Questions, corrections or business enquiries: contact TOUGH G Motivation through the Pinterest profile @aissamsiabbou. Please do not send passwords or payment details by message. We read genuine feedback and correct errors when they are shown to us."),
"privacy":("Privacy Policy","This site is a static website. It does not require accounts. If analytics are enabled after launch, they will be used to understand which guides help readers, in aggregate. We do not sell personal data. External links lead to other websites with their own privacy policies. Contact us through Pinterest for privacy questions."),
"terms":("Terms of Use","Content on this site is educational and provided as-is. It is not medical, financial or professional advice. Apply judgement to your own situation, test fragrance on your own skin, and consult qualified professionals for health or money decisions. Original text and design belong to TOUGH G Motivation."),
"cookies":("Cookie Policy","This static site sets no cookies by itself. If analytics or advertising are added later, this page and the privacy policy will be updated before they are enabled, and consent tools will be used where required."),
"disclosure":("Affiliate & Content Disclosure","Some future links on this site may be affiliate links, meaning we may earn a commission if you buy through them, at no extra cost to you. Such links will be disclosed on the page where they appear. We only recommend categories we can explain honestly, we do not publish fake reviews of products we have not used, and fragrance content is educational about families, notes and occasions."),
"shop":("Shop: The Gentleman Starter Kit","The Gentleman Starter Kit is coming soon: a practical PDF with fragrance family and occasion charts, a 10-minute grooming routine, a 9-piece capsule wardrobe plan, gentleman habits checklists and a 30-day discipline tracker. It will be sold through Gumroad. Gumroad link placeholder: to be added at launch. No payment is taken on this site."),
}
for slug,(t,txt) in PAGES.items():
    extra=f'<p><a class="btn" href="{PREFIX}/">Read the guides</a></p>' if slug=="shop" else ""
    write(f"{slug}/index.html",page(t,txt[:150],f"/{slug}/",f"<h1>{t}</h1><p>{txt}</p>{extra}"));urls.append(f"/{slug}/")
write("style.css",CSS)
write("robots.txt",f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
if os.environ.get("WRITE_CNAME")=="1": write("CNAME",DOMAIN+"\n")
elif os.path.exists(os.path.join(ROOT,"CNAME")): os.remove(os.path.join(ROOT,"CNAME"))
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in urls)+"</urlset>\n"
write("sitemap.xml",sm)
# pin mapping
revival=[("01-gentleman-habits.png","gentleman-habits-that-cost-nothing"),("02-discipline-quote.png","motivation-quotes-to-read-before-work"),("03-fragrance-families.png","fragrance-families-every-man-should-know"),("04-fragrance-occasions.png","fragrances-date-night-office-gym"),("05-fragrance-longevity.png","make-cologne-last-all-day"),("06-quiet-confidence.png","signs-youre-becoming-a-gentleman"),("07-morning-routine.png","grooming-basics-10-minute-morning-routine"),("08-fragrance-notes.png","fragrance-families-every-man-should-know"),("09-hard-thing-first.png","30-day-discipline-challenge"),("10-fragrance-mistakes.png","cologne-mistakes-that-make-you-smell-cheap")]
md="# Pin-to-post mapping\n\nBase: "+BASE+" (temporary github.io until toughg.com bought; then rebuild with SITE_BASE=https://toughg.com SITE_PREFIX= WRITE_CNAME=1). Pin destination = post URL below. Board per pins.md in revival pack.\n\n## 10 revival pins\n"
for f,s in revival: md+=f"- {f} -> {BASE}/posts/{s}/\n"
md+=f"\n## {len(POSTS)} post pins (titles to publish)\n"
for p in POSTS: md+=f"- {p['pin']} -> {BASE}/posts/{p['slug']}/ (board: {CATS[p['cat']][0]})\n"
new=[p for p in POSTS if p.get("pin_desc")]
if new:
    md+="\n## 10 new pins: fragrance + grooming appliances for men over 23 (titles + descriptions)\n"
    for p in new: md+=f"- {p['pin']} -> {BASE}/posts/{p['slug']}/ (board: {CATS[p['cat']][0]})\n  Description: {p['pin_desc']}\n"
write("PIN-MAPPING.md",md)
print(f"pages={len(urls)} posts={len(POSTS)} categories={len(CATS)}")
for u in urls: print(u)
