# eMPHaSICCE 2027 — V5 cinematic premium Django fest site

**The supplied images are not included or used.** They served only as theme and stylized title reference. This design uses original CSS visuals: dark cinematic atmosphere, red glow orb, orbital rings, light streaks, metallic-gradient title, grid and grain, moving ticker, reveal animations and responsive event cards.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```
Open http://127.0.0.1:8000

## V3 additions\n- Cinematic branded intro overlay, shown once per browser session with skip control.\n- Search and category filters for event cards.\n- Extra responsive interactive styling.\n\n## Pages
Home, event directory, a separate page for each event, About, Schedule and Contact.

## Cloudflare Pages
Cloudflare Pages is static hosting and does not run conventional Django servers. Generate a static export:
```bash
pip install -r requirements.txt
python export_static.py
```
Deploy `cloudflare_dist/` to Cloudflare Pages. For connected builds, use `python export_static.py` as build command and `cloudflare_dist` as output directory. Static export does not provide Django admin, database, dynamic registration or payment processing. Use a secure separate backend for those features.

Event names, fees/prizes and coordinator contacts are based on the supplied poster. Timings and detailed rules were not supplied; confirm information before public launch.

## V4 design/function upgrades
- Cinematic hero arrival animation and metallic logo light sweep.
- Animated intro is limited to the homepage and has skip control.
- Homepage festival status strip and event-count callouts.
- Refined event card hover movement and category/search filtering with live result count.
- Accessible mobile menu state and reduced-motion support.
- SEO description, theme metadata, font preconnects.
- CSS/JS remain local static assets; external Google Fonts are progressive enhancement.

## V5 premium visual upgrade
- Logo recreated as stylized text using high-contrast italic serif typography and a metallic chrome gradient; the reference image itself is not embedded.
- Cinematic page-transition curtain between internal pages.
- Persistent scroll-progress line.
- Homepage orbital geometry and subtle animated light sweep.
- Event/detail pages gain chrome typography, animated orbit accents and premium card sheen.
- Reduced-motion fallback retained.

## V6 Immersive Cinematic Edition
- Integrates the supplied eMPHaSICCE logo artwork in the intro overlay.
- Full-screen animated particle atmosphere and cinematic vignette depth.
- Sweeping light effect, layered glass event cards, hover lift and glow.
- Native canvas animation; no heavy 3D package or backend dependency.

## V7 logo and visual refinement
- Uses the exact supplied transparent eMPHaSICCE logo artwork for intro, navigation and footer.
- Fixes logo static asset 404 by including it in Django and exported static asset paths.
- Removes background scan lines and rotating/canvas sweep animation.
- Adds soft cinematic aura, metallic logo reveal, elegant hover motion and layered crimson atmosphere.
- Static export pages updated and cache-busted to V7.
