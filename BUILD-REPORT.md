# TOUGH G gentleman blog — build report (2026-12-20)

Status: built locally, NOT published, no domain purchased.

## Counts (verified by script)
- 39 HTML pages = homepage + 6 categories + 25 posts + 7 static (About/Contact/Privacy/Terms/Cookies/Disclosure/Shop)
- Sitemap: 39 URLs, matches pages. Robots.txt points to sitemap.
- Broken internal links: 0 (script-checked all hrefs).
- Post word counts (incl. nav): 881–1,129 words each, first 15; +10 new fragrance/appliance posts for men over 23 at 986–1,067 words.
- Viewport meta + canonical on all 39 pages; responsive CSS (grid collapses, mobile padding/type).
- SEO: title/meta description/OG/Twitter/canonical per page; JSON-LD WebSite (home) + Article (posts); internal links (related posts, categories, shop CTA).

## Structure
- Domain placeholder: toughg.com — change DOMAIN in build.py, rerun `python3 build.py` (regenerates canonicals, sitemap, CNAME, PIN-MAPPING).
- Categories: Fragrance, Grooming, Style, Habits & Mindset, Fitness & Discipline, Money Habits.
- Posts: 25 (15 original + 5 advanced fragrance + 5 grooming appliances, men over 23; affiliate disclosure note on fragrance/grooming posts), real /posts/<slug>/ pages, original content, count/list outbound format, no copyrighted quotes, no fake reviews/health claims, generic fragrance education.
- Shop: Gentleman Starter Kit coming soon, Gumroad link placeholder (add real URL at launch).
- PIN-MAPPING.md: 10 revival pins -> post URLs + 25 post-pin titles/boards + 10 new pin titles/descriptions.
- Design: dark charcoal/gold, serif, mobile responsive. No external assets/fonts (fast, no rights issues).

## Deploy steps (when gringo says go)
1. Gringo buys domain himself (recommend toughg.com, ~$11–13/yr Namecheap). SKIP SSL add-on — GitHub Pages HTTPS is free. Do not pay leftover carts.
2. Create GitHub repo (e.g. toughgmotivation), push contents of ~/workspace/tough-g-blog/ (exclude __pycache__; build.py/posts_data.py can stay as source).
3. Repo Settings > Pages: deploy from main branch, root. Custom domain = toughg.com (CNAME file already present), enforce HTTPS after cert issues.
4. Namecheap DNS: A records to GitHub Pages IPs (185.199.108.153, .109.153, .110.153, .111.153) + CNAME www -> <github-user>.github.io.
5. Google Search Console: add domain property, verify via DNS TXT, submit sitemap.xml.
6. GA4: create property, add measurement tag to build.py page() head, rebuild, update Privacy/Cookies pages before enabling.
7. Pinterest @aissamsiabbou: claim website (meta tag or DNS), set profile website link, publish pins per PIN-MAPPING.md (5/week, outbound titles, first-comment question).
8. Gumroad: create Gentleman Starter Kit guide when pin test passes (>500 monthly views), replace shop placeholder link.
9. AdSense only after 2–4 weeks indexed + real traffic.

## Honest limits
- No images/covers yet (text design only); pin graphics exist in revival pack.
- Contact page routes via Pinterest (no email published).
- Availability of toughg.com unverified at registrar.

## Deploy attempt 2026-12-20 (temporary github.io)
- Rebuilt for https://luckyturgeon-jpg.github.io/toughg-blog/ (SITE_PREFIX=/toughg-blog), CNAME removed (toughg.com not bought yet). 39 pages/25 posts, sitemap 39, 0 broken internal links.
- GitHub connector (luckyturgeon-jpg) cannot create repositories: create_repository 403 "Resource not accessible by integration". Repo toughg-blog does not exist yet (search total_count 0).
- Browser step needed: gringo signs into GitHub as luckyturgeon-jpg, creates public repo `toughg-blog` (no README/license/gitignore), then parent uploads 46 files from ~/workspace/tough-g-blog (exclude __pycache__) via browser upload or connector push-files if App access includes new repo, enables Settings > Pages > Deploy from branch main/root.
- Verify: https://luckyturgeon-jpg.github.io/toughg-blog/ , /posts/fragrance-families-every-man-should-know/ , /posts/grooming-appliances-every-man-over-23/ , /sitemap.xml
- Domain switch later: buy toughg.com (skip SSL), rebuild `DOMAIN=toughg.com SITE_BASE=https://toughg.com SITE_PREFIX= WRITE_CNAME=1 python3 build.py`, push, Namecheap DNS A records to GitHub Pages (185.199.108.153, .109.153, .110.153, .111.153) + www CNAME luckyturgeon-jpg.github.io, Pages custom domain toughg.com, enforce HTTPS, Search Console/GA/Pinterest claim.
