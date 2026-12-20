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
CATS={"fragrance":("Fragrance","Image department: men's fragrance guides — families, notes, occasions, longevity and mistakes to avoid."),
"grooming":("Grooming","Image department: skin, hair, facial hair and daily grooming routines for men."),
"style":("Style & Image","Image department: personal image, first impressions, capsule wardrobes and dressing well on a budget."),
"habits":("Habits & Mindset","Psychology department: gentleman habits, behavioural psychology, discipline, motivation and mindset."),
"fitness":("Fitness & Discipline","Physical department: strength, recovery, conditioning, training consistency and daily discipline."),
"money":("Money Habits","Finance department: cashflow, saving, debt control and building income with discipline. Education, not financial advice."),
"professional":("Professional","Intellectual & professional department: communication, negotiation, leadership, skills and career value.")}
CSS=""":root{--bg:#0a0a0b;--panel:#151517;--panel2:#1c1c1f;--gold:#d4a017;--amber:#f0b429;--red:#b91c1c;--red2:#7f1d1d;--cream:#f5f0e6;--muted:#a8a29e;--line:#2e2e33}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--cream);font-family:Georgia,'Times New Roman',serif;line-height:1.75;font-size:17px}
a{color:var(--amber);text-decoration:none}a:hover{color:#ffd25e;text-decoration:underline}
header{border-bottom:3px solid var(--gold);padding:22px 16px 16px;text-align:center;background:linear-gradient(180deg,#000,#111113)}
.logo{font-family:'Arial Black',Arial,sans-serif;font-size:2.6rem;font-weight:900;letter-spacing:.22em;color:var(--cream);line-height:1;text-transform:uppercase}
.logo b{color:var(--gold)}
.tag{color:var(--muted);font-family:Arial,sans-serif;font-size:.82rem;font-weight:bold;letter-spacing:.28em;text-transform:uppercase;margin:10px 0 16px}
nav{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;font-family:Arial,sans-serif;font-size:.85rem;font-weight:bold;text-transform:uppercase;letter-spacing:.1em}
nav a{color:var(--cream);border:1px solid var(--line);padding:8px 14px;background:var(--panel)}
nav a:hover{background:var(--red2);border-color:var(--red);color:#fff;text-decoration:none}
main{max-width:980px;margin:0 auto;padding:30px 18px 56px}
main>p,main>ul{max-width:760px}
a:focus-visible{outline:3px solid var(--amber);outline-offset:3px}
::selection{background:var(--gold);color:#000}
.hero{text-align:left;padding:52px 34px;border:1px solid var(--line);border-left:8px solid var(--red);background:linear-gradient(135deg,#000 0%,#17171a 55%,#2a0d0d 100%);margin-bottom:36px;position:relative}
.hero .kicker{font-family:Arial,sans-serif;font-weight:900;letter-spacing:.34em;text-transform:uppercase;color:var(--gold);font-size:.85rem;margin:0 0 14px}
.hero h1{font-family:'Arial Black',Arial,sans-serif;font-size:3.1rem;line-height:1.05;text-transform:uppercase;letter-spacing:.01em;margin:0 0 18px;color:#fff}
.hero h1 span{color:var(--gold)}
.hero p{color:#d6d0c4;max-width:680px;margin:0;font-size:1.08rem}
.hero .rules{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px;font-family:Arial,sans-serif;font-size:.8rem;font-weight:900;letter-spacing:.18em;text-transform:uppercase}
.hero .rules span{border:1px solid var(--gold);color:var(--amber);padding:8px 12px;background:rgba(0,0,0,.55)}
.btn{display:inline-block;background:var(--gold);color:#000;padding:14px 28px;font-family:Arial,sans-serif;font-weight:900;letter-spacing:.14em;text-transform:uppercase;margin-top:26px;border:2px solid var(--gold)}
.btn:hover{background:transparent;color:var(--amber);text-decoration:none}
.btn.alt{background:transparent;color:var(--cream);border-color:var(--cream);margin-left:10px}
.btn.alt:hover{border-color:var(--red);color:#fff;background:var(--red2)}
h1{font-family:'Arial Black',Arial,sans-serif;text-transform:uppercase;line-height:1.15;color:#fff;font-size:2.2rem}
h2{font-family:Arial,sans-serif;font-weight:900;text-transform:uppercase;letter-spacing:.08em;color:var(--amber);margin-top:1.9em;border-left:5px solid var(--red);padding-left:12px;font-size:1.25rem}
.section-head{font-size:1.6rem;margin:38px 0 18px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:16px}
.segments{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:16px;margin-bottom:10px}
.segment{display:block;background:linear-gradient(150deg,var(--panel2),#0d0d0f);border:1px solid var(--line);border-top:6px solid var(--gold);padding:26px 22px;color:var(--cream)}
.segment:nth-child(even){border-top-color:var(--red)}
.segment:hover{border-color:var(--gold);text-decoration:none;background:linear-gradient(150deg,#232327,#101012)}
.segment .num{font-family:'Arial Black',Arial,sans-serif;color:var(--red);font-size:1rem;letter-spacing:.2em}
.segment h3{font-family:'Arial Black',Arial,sans-serif;text-transform:uppercase;font-size:1.55rem;margin:.25em 0;color:#fff;letter-spacing:.04em}
.segment p{color:var(--muted);margin:.4em 0 14px;font-size:.98rem}
.segment .count{font-family:Arial,sans-serif;font-weight:900;font-size:.78rem;letter-spacing:.22em;text-transform:uppercase;color:var(--amber)}
.card{background:var(--panel);border:1px solid var(--line);border-left:5px solid var(--gold);padding:22px}
.card:hover{border-color:var(--gold);background:var(--panel2)}
.card h3{margin:.35em 0 .5em;font-family:Arial,sans-serif;font-size:1.18rem;line-height:1.35}
.card h3 a{color:#fff}.card h3 a:hover{color:var(--amber);text-decoration:none}
.cat{display:inline-block;font-family:Arial,sans-serif;font-size:.72rem;font-weight:900;text-transform:uppercase;letter-spacing:.2em;color:#000;background:var(--gold);padding:4px 9px}
.card p,.muted{color:var(--muted)}
.read{font-family:Arial,sans-serif;font-weight:900;font-size:.8rem;letter-spacing:.2em;text-transform:uppercase;color:var(--amber)}
.cta{border:2px solid var(--gold);border-left:8px solid var(--red);padding:30px;text-align:center;margin:40px 0;background:linear-gradient(135deg,#000,#1a1408)}
.cta h2{border:0;padding:0;margin-top:0}
ul{padding-left:22px}li{margin:.35em 0}li::marker{color:var(--gold)}
footer{border-top:3px solid var(--gold);padding:28px 18px;text-align:center;color:var(--muted);font-size:.9rem;background:#000}
footer nav{margin-bottom:14px}
footer nav a{border:0;background:transparent;padding:4px 8px;font-size:.8rem}
@media(max-width:640px){body{font-size:16px}.logo{font-size:1.9rem;letter-spacing:.16em}.tag{letter-spacing:.18em;font-size:.72rem}
.hero{padding:36px 20px}.hero h1{font-size:2.05rem}h1{font-size:1.65rem}main{padding:22px 14px 44px}
.btn{display:block;text-align:center}.btn.alt{margin-left:0}.grid,.segments{grid-template-columns:1fr}nav a{padding:8px 10px;font-size:.78rem}}
"""
def esc(s): return html.escape(s,quote=True)
def page(title,desc,path,body,ld=None):
    canon=BASE+path
    lds=f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    nav="".join(f'<a href="{PREFIX}/categories/{k}/">{v[0]}</a>' for k,v in CATS.items())
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="fo-verify" content="66f71c41-a164-4c96-9b77-7649def0cfda" />
<title>{esc(title)} | TOUGH G Motivation</title><meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}"><meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website">
<meta property="og:url" content="{canon}"><meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{PREFIX}/style.css">{lds}</head><body>
<header><div class="logo">TOUGH <b>G</b></div><p class="tag">Image &bull; Money &bull; Mindset &bull; Fitness &bull; Professional</p>
<nav><a href="{PREFIX}/">Home</a>{nav}<a href="{PREFIX}/shop/">Shop</a><a href="{PREFIX}/about/">About</a></nav></header>
<main>{body}</main>
<footer><nav><a href="{PREFIX}/about/">About</a><a href="{PREFIX}/contact/">Contact</a><a href="{PREFIX}/privacy/">Privacy</a><a href="{PREFIX}/terms/">Terms</a><a href="{PREFIX}/cookies/">Cookies</a><a href="{PREFIX}/disclosure/">Disclosure</a></nav>
<p>© 2026 TOUGH G Motivation. Original content. Educational only, not medical or financial advice.</p></footer></body></html>"""
def write(path,content):
    full=os.path.join(ROOT,path.lstrip("/"))
    os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,"w",encoding="utf-8").write(content)
def card(p):
    return f'<article class="card"><span class="cat">{CATS[p["cat"]][0]}</span><h3><a href="{PREFIX}/posts/{p["slug"]}/">{esc(p["title"])}</a></h3><p>{esc(p["desc"])}</p><span class="read">Read the guide &rarr;</span></article>'
urls=[]
# home
SEG=[("fragrance","01","Fragrance","IMAGE — Smell like a man with standards. Families, notes, occasions, longevity."),
("grooming","02","Grooming","IMAGE — Sharp skin, hair and beard. Tools, routines, zero excuses."),
("style","03","Style & Image","IMAGE — First impressions, dress like you mean it, capsule pieces, fit first."),
("money","04","Money","FINANCE — Cashflow, saving, debt control. Build, do not bleed."),
("habits","05","Habits & Mindset","PSYCHOLOGY — Behaviour, thinking traps, gentleman habits, daily reps."),
("fitness","06","Fitness","PHYSICAL — Strength, recovery, conditioning. Systems that survive real life."),
("professional","07","Professional","INTELLECTUAL — Communication, negotiation, skills and career value.")]
segs="".join(f'<a class="segment" href="{PREFIX}/categories/{k}/"><span class="num">{n} /</span><h3>{t}</h3><p>{d}</p><span class="count">{sum(1 for p in POSTS if p["cat"]==k)} guides &rarr;</span></a>' for k,n,t,d in SEG)
body=f"""<section class="hero"><p class="kicker">TOUGH G &mdash; Gentleman Discipline</p><h1>Become the man<br>you <span>respect.</span></h1><p>Image, money, mindset, fitness and professional value &mdash; five departments, practical rules for men who train, work and build. No hype. No fake reviews. Just standards you can use today.</p><div class="rules"><span>Look sharp</span><span>Build money</span><span>Think clear</span><span>Train strong</span><span>Work valuable</span></div><a class="btn" href="{PREFIX}/categories/fragrance/">Start: Fragrance</a><a class="btn alt" href="{PREFIX}/shop/">Starter Kit</a></section>
<h2 class="section-head">Choose your arena</h2><div class="segments">{segs}</div>
<h2 class="section-head">Start here</h2><div class="grid">{''.join(card(p) for p in POSTS[:6])}</div>
<h2 class="section-head">All guides</h2><div class="grid">{''.join(card(p) for p in POSTS)}</div>"""
write("index.html",page("Gentleman Motivation, Fragrance & Style Guides","TOUGH G Motivation: gentleman habits, men's fragrance guides, grooming, style, fitness and money discipline.", "/",body,
 {"@context":"https://schema.org","@type":"WebSite","name":"TOUGH G Motivation","url":BASE+"/"}));urls.append("/")
# categories
for k,(name,desc) in CATS.items():
    ps=[p for p in POSTS if p["cat"]==k]
    b=f"<section class='hero'><p class='kicker'>TOUGH G / Segment</p><h1>{name}</h1><p>{desc}</p><div class='rules'><span>{len(ps)} guides</span><span>No hype</span></div></section><div class='grid'>{''.join(card(p) for p in ps)}</div>"
    write(f"categories/{k}/index.html",page(name,desc,f"/categories/{k}/",b));urls.append(f"/categories/{k}/")
# posts
for i,p in enumerate(POSTS):
    items="".join(f"<h2>{n}. {esc(t)}</h2><p>{esc(x)}</p>" for n,(t,x) in enumerate(p["items"],1))
    rel=[q for q in POSTS if q["cat"]==p["cat"] and q["slug"]!=p["slug"]][:2] or POSTS[(i+1)%len(POSTS):(i+3)%len(POSTS)]
    disclosure=f'<p class="muted"><em>Disclosure: this guide is general education, not medical, financial or professional advice. Products and tools are discussed generically; future links may be affiliate links, meaning we may earn a commission at no extra cost to you. See our <a href="{PREFIX}/disclosure/">disclosure page</a>. We do not publish fake reviews.</em></p>' 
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
"about":("About TOUGH G","TOUGH G Motivation is a gentleman self-improvement project: five departments — personal image (fragrance, grooming, style), financial strategy, behavioural psychology, physical performance and professional development — written in plain practical language. It grew from a Pinterest community of men who want to become sharper, calmer and more reliable. Every guide here is original and educational. We do not copy quotes, fake reviews or promise medical and financial results."),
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
