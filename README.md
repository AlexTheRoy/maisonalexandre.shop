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

## Checkout

The selector caps an order at 3 scarves. The Checkout button stays off until
checkout links are supplied. To switch it on, rebuild with a map of
`crimson-navy-marigold` quantities to checkout URLs:

```
BUY_LINKS='{"1-0-0":"https://...","1-1-1":"https://..."}' python3 tools/build.py design/Main.dc.html index.html
```

## Notes

- `index.html` carries `noindex`, so search engines skip the site for now.
- The email sign-up form is not connected to a mailing tool yet.
