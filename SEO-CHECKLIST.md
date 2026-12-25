# SEO checklist — every new TOUGH G post (added 2026-12-25, gringo request)
Run before publish/push: `python3 ~/workspace/tools/seo-preflight/seo_preflight.py`
Fix every FAIL, re-run until 0 FAIL. Title-length WARN is acceptable, never butcher keywords to silence it.
- build.py page() enforces: meta 110–165 via seo_desc(), `| TOUGH G` title suffix, og:type=article on posts, twitter title/description/image, default og:image. Do not bypass it for hand-built posts — copy the same head block.
- Canonical = own URL, one H1, sections H2, cards H3 under an H2, no heading skips.
- Hero img loading=eager fetchpriority=high; others loading=lazy; all decoding=async + alt + honest AI-assisted label. og:image real hosted file, never data-URI.
- Internal links: category pillar + related guides, descriptive anchors, zero broken/orphans; sitemap + homepage/category cards updated. Builder only knows part of the posts — never push its shrunken sitemap/categories.
- NEVER remove fo-verify + google-site-verification tags (exactly once per page). Kit footer once. No fake quotes/reviews/credentials; paraphrase + attribution for book rules.
- Buyer guides: expand to 900+ words + real source citations before affiliate links.
- AdSense readiness (2026-12-25, site NOT submitted — crochet first): privacy+cookie pages carry conditional Google third-party-vendor/personalized-ads/opt-out disclosure. No "coming soon"/placeholder wording anywhere (shop page points to free checklist). Pillars/buyer guides 900+ words before any affiliate links; disclosure page + on-page affiliate disclosure when links go live. No fake reviews, no medical/financial promises, educational disclaimers stay. Add ads.txt only when gringo approves submitting TOUGH G.
