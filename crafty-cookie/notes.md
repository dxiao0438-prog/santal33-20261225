# The Crafty Cookie — website design concept · notes

## The one original idea
The whole site is built around Jennifer's real rhythm — **"The Friday Board"**: because she bakes to order, hands everything over in person on Fridays, and is closed Saturday, the homepage is a chalkboard week planner with Friday lit up and a live countdown to the next pickup Friday, instead of a generic bakery template.

## Sources used (all public, verified 2027-01-01)
- Bakesy storefront: https://bakesy.shop/b/the-crafty-cookie — product names, prices, house rules, owner intro ("Mother, wife, Mimi, sugar artist…"), banner (decorated sugar cookies closed, printed only), 245 reviews.
- Real product photos (Bakesy image CDN, hotlinked, not redrawn or AI-generated):
  1. 12" Cookie Cakes — https://static-production.bakesy.app/iwccirpe2k063eokekqgcqnet2ic (product page: /products/12-in-cookie-cakes-1)
  2. Cake Pops by the dozen — https://static-production.bakesy.app/0f69jxbi7yv25f40qfj28afpqyxm (/products/cake-pops-by-dozen)
  3. Cinnamon Rolls by the dozen — https://static-production.bakesy.app/xkan2lh6dr1zye682slo02gw6m32 (/products/cinnamon-rolls-by-dozen)
  4. Pepperoni Rolls by the dozen — https://static-production.bakesy.app/7y6unnk5hq6yny8y9yiu08pdfhok (/products/pepperoni-rolls-by-the-dozen)
  5. Biscoff Cookie Butter Cupcakes — https://static-production.bakesy.app/lg61bacac4mar220poaypiwognnt (/products/biscoff-cookie-butter-cupcakes)
- Social profiles: Instagram https://www.instagram.com/thecraftycokie72 (286 followers), Facebook https://www.facebook.com/thecraftycookie72, TikTok https://www.tiktok.com/@thecraftycookie72.

## Design decisions and why they fit this bakery
- **Photos first, full-bleed**: the hero is a wall of her five real product photos with prices — the cakes are literally the first thing a visitor sees. No illustrated cookie, no left-text/right-image hero, no cream background, no classic serif headline, no rows of rounded cards.
- **West Virginia country-market / order-book aesthetic**: dark wood-plank background, chalkboard green Friday board, hand-written accents (Caveat), stamped mono labels (Space Mono), heavy grotesque wordmark (Archivo Black weight). It reads like the board outside a roadside bakery, not a SaaS template.
- **The Friday Board**: a seven-day chalk week with Friday highlighted, Saturday/Sunday marked closed, and a JavaScript countdown to the next pickup Friday — built from her actual rules (pickup typically Friday, not open Saturday, no delivery ever).
- **Chalk menu with dotted leaders**: every price copied from the storefront; items with known product pages link straight to them.
- **House Rules & FAQ** quote her real policies (48-hour deposit, balance one week before pickup, $10 rush fee inside two weeks, +4% card fee, printed cookies only) so the site pre-answers the questions she currently fields by message.
- **Bakesy stays the till**: every order button goes to the matching Bakesy product page or the storefront; no checkout, no forms, no data collection. `noindex` meta and the visible "Unofficial design concept. Not affiliated with The Crafty Cookie." note are in place.
- Responsive: photo wall and menu collapse cleanly on phones; tap targets and type sizes checked at 390px width.

## Assets needing permission before commercial publication
- All five product photographs and the business name (property of The Crafty Cookie / Jennifer) — used here for demonstration only.
- Prices, policies and the owner introduction text (from her Bakesy storefront).

## Could not verify / honest gaps
- **Logo**: the storefront logo loads as a CSS background and no direct image URL could be obtained through normal access, so no logo file is included; the site uses a typeset wordmark ("the Crafty Cookie") instead of a fabricated logo. If Jennifer supplies the logo file it drops into the hero/footer wordmark slots.
- **Photo hotlinks**: the Bakesy image CDN bot-blocks automated requests from the build environment (403/404 to curl), so the five photo URLs could not be machine-verified from here; they were taken from the live storefront pages. The page includes a graceful fallback (chalkboard panel with the product name and a link to Bakesy) if any photo fails to load, so the layout never breaks. Worth one visual check in a real browser before submitting.
- No customer review text is quoted (only the 245-review count from the storefront), no street address or phone number is shown (none verified), and no availability calendar URL was found — availability buttons therefore point to the Bakesy storefront.

## Third-party material
- Fonts: Archivo, Caveat, Space Mono via Google Fonts (SIL Open Font License, commercial use allowed).
- No stock photos, no AI-generated food imagery, no other third-party assets. All layout/code is original.

I accept section 9
