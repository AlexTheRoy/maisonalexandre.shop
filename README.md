# Maison Alexandre

The Maison Alexandre website: Seasonal Drops, one new accessory each season.
Current drop: Winter 2026, the Stripe Scarf in Crimson, Navy and Marigold.

## What is here

| Path | What it is |
| --- | --- |
| `index.html` | The live page (static HTML, CSS and a small script for the color selector) |
| `img/` | Photos and the logo, compressed as AVIF |
| `build.mjs` | Copies the page and images into `public/` for Vercel |
| `design/` | The design source the page is generated from |
| `tools/build.py` | Turns `design/Main.dc.html` into `index.html` |

## Run it

Open `index.html` in a browser. No install step.

## Deploy (Vercel)

- Build command: `node build.mjs`
- Output directory: `public`
- `vercel.json` sends visitors from lushlootco.com to maisonalexandre.shop

## Checkout

Checkout runs on Stripe payment links in the Maison Alexandre Stripe account.
The selector caps an order at 3 scarves, and `checkout-links.json` maps each
allowed mix (`crimson-navy-marigold` quantities, 19 in all) to its link.
Each link charges $69 per scarf with shipping included, ships to US addresses
only, and has Stripe Tax switched on.

To change the links, edit `checkout-links.json` and rebuild:

```
python3 tools/build.py design/Main.dc.html index.html
```

## Notes

- `index.html` carries `noindex`, so search engines skip the site for now.
- The email sign-up form is not connected to a mailing tool yet.
