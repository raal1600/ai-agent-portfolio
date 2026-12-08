# Rami Halabi · Products

A static product showcase: every product I have built, grouped by area, with one page each: a slideshow of how it works, the problem and idea, what I built myself, the stack, quality evidence and current limits.

**[Open the site](https://portfolio.soher.ai/)**

| Area | Products |
|---|---|
| Data and analysis | Bilingual survey map, Lens |
| Business systems | E-commerce back office, SoherDocs, Coaching portal |
| Simulation and robotics | RobotOps Twin |
| AI agent tooling | SoherAgent, Bounty Scout |
| Design and 3D tooling | Blender Asset Director, Blender Teaching Overlay |
| Architecture | Private AI Datacenter |

The [stack page](https://portfolio.soher.ai/stack.html) lists every tool by layer, with how it is used and the products that use it.

[docs/product-inventory.md](docs/product-inventory.md) lists every repository that was checked, what can be demonstrated, and the evidence behind each claim.

## Rules for content

- Only systems built for a specific use case are products. My own website and agent setup are not.
- No names of clients, employers, universities, funders, partners, shops or people. Products are described by what they do.
- No links to repositories or URLs whose names contain a client name.
- Every product is shown as a slideshow of pictures, one per step. The pictures are drawn by `scripts/make-slides.py` to follow each product's real screens, with made-up data in place of real data. The survey map is public, so its slides use real screens of the live site (kept in `scripts/slide-sources`), with the header and footer that name the partners left out.
- Claims come from source code, test output or the repository history. Anything that cannot be checked is left out.

## Local preview and checks

The site is plain HTML, CSS and JavaScript with no build step, framework or tracking. The checks need Node.js 22+ and an installed Google Chrome.

```sh
npm ci
npm run serve      # http://127.0.0.1:8110
npm run verify
```

The home page and product pages are generated from the product data in `scripts/build-site.py`. Edit the data there, then run `python3 scripts/build-site.py .` and `npm run verify`. The slide pictures come from `scripts/make-slides.py`, which draws each scene with the blocks in `scripts/slidekit.py` (needs Google Chrome and `cwebp`): `python3 scripts/make-slides.py .` for all products, or add product slugs to redraw only those. A product needs one scene per step of its flow.

`npm run verify` opens every page at 1440 px and 390 px, in the dark and light themes, and fails on broken local links or fragments, broken images, horizontal scrolling, console errors, or any axe WCAG 2.2 A/AA violation. It also searches every published file for the names listed in `scripts/verify-portfolio.mjs`. External links are listed in `test-results/verify-report.json` but never opened.

## Source access

SoherAgent, SoherDocs, the back office and RigForge have private source. A supervised review or time-bounded read-only access can be arranged for a technical interviewer.

[LinkedIn](https://www.linkedin.com/in/rami-halabi-2a5573195/) · [GitHub](https://github.com/raal1600)
