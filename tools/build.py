"""Turn the design file (Main.dc.html) into the static public page.

usage: python3 build.py <Main.dc.html> <out index.html>
Checkout links: checkout-links.json in the repo root maps "crimson-navy-marigold"
quantities to a checkout URL, e.g. {"1-0-0": "https://...", "1-1-1": "https://..."}.
env BUY_LINKS (same JSON) overrides it. No links: checkout stays off.
"""
import re, sys, json, hashlib, os

src = open(sys.argv[1], encoding='utf-8').read()
out_path = sys.argv[2]
_links_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'checkout-links.json')
if os.environ.get('BUY_LINKS'):
    LINKS = json.loads(os.environ['BUY_LINKS'])
elif os.path.exists(_links_file):
    LINKS = json.load(open(_links_file))
else:
    LINKS = {}

body = src.split('<x-dc>', 1)[1].split('</x-dc>', 1)[0]
helmet = body.split('<helmet>', 1)[1].split('</helmet>', 1)[0].strip()
body = body.split('</helmet>', 1)[1].strip()
props = json.loads(re.search(r"data-props='([^']*)'", src).group(1).replace('&amp;', '&').replace('&#39;', "'"))
body = body.replace('{{accent}}', props['accent']['default'])

# picture that follows the chosen color
body = re.sub(r'<sc-if value="\{\{ viewAll \}\}"[^>]*>', '<div data-view="All" style="display: contents">', body)
body = re.sub(r'<sc-if value="\{\{ view(Crimson|Navy|Marigold) \}\}"[^>]*>', r'<div data-view="\1" style="display: none">', body)
# email list
body = re.sub(r'<sc-if value="\{\{ asking \}\}"[^>]*>', '<div id="ask" style="display: contents">', body)
body = re.sub(r'<sc-if value="\{\{ joined \}\}"[^>]*>', '<div id="done" style="display: none">', body)
body = body.replace('</sc-if>', '</div>')
body = body.replace(' onSubmit="{{ join }}"', ' id="list-form"')
body = body.replace("You're on the list. See you at the next drop.", "Sign-ups open soon. Please check back before the next drop.")

# order controls
body = re.sub(r' onClick="\{\{ show(All|Crimson|Navy|Marigold) \}\}"', r' data-show="\1"', body)
body = re.sub(r' onClick="\{\{ inc(Crimson|Navy|Marigold) \}\}"', r' data-inc="\1"', body)
body = re.sub(r' onClick="\{\{ dec(Crimson|Navy|Marigold) \}\}"', r' data-dec="\1"', body)
body = body.replace(' onClick="{{ addEach }}"', ' data-each="1"')
body = body.replace('{{ bAll }}', '#17201B')
body = re.sub(r'\{\{ b(Crimson|Navy|Marigold) \}\}', '#D5DBD4', body)
body = re.sub(r'\{\{ m(Crimson|Navy|Marigold) \}\}', '0.35', body)
body = body.replace('{{ plus }}', '1')
body = re.sub(r'\{\{ q(Crimson|Navy|Marigold) \}\}', '0', body)
body = body.replace('{{ summary }}', 'Choose up to 3 scarves')
body = body.replace('Bag ({{ count }})', 'Bag (<span id="bag-count">0</span>)')

# checkout: only live when real checkout links exist
m = re.search(r'<button id="checkout" type="button" style="([^"]*)">Checkout</button>', body)
assert m, 'checkout button not found'
if LINKS:
    new = m.group(0).replace(' type="button"', ' type="button" disabled').replace('style="', 'style="opacity: 0.35; ')
else:
    new = '<button id="checkout" type="button" disabled style="' + m.group(1) + '; opacity: 0.45; cursor: default">Checkout opens soon</button>'
body = body.replace(m.group(0), new)

body = body.replace(' data-picture-slot', '')
_shot = '<section id="shop" class="pad g2" style="display: grid; gap: 28px 48px; align-items: start; padding-bottom: 80px">\n<div>'
assert body.count(_shot) == 1, 'photo column not found'
body = body.replace(_shot, _shot[:-5] + '<div id="shot" style="scroll-margin-top: 12px">')
BLOBS = {'b1ed758ee17671e01d9c23be05288aa4': 'about','32d1f1d4e3eff14c02b75c78bd2769e8': 'scarf-crimson',
         '537049c2414524591e1397dd5b1038fc': 'scarf-navy', '15c44de9ee9f107f736b686cebe4e9a7': 'scarf-marigold',
         'b1a10e4b7b84fc5d90f177f1d9418f2d': 'winter-2026', 'd869c0c148b779debf343bbe4a0d79fb': 'logo'}
for k, v in BLOBS.items():
    body = body.replace('/_blob/' + k, 'img/' + v + '.avif')
assert '/_blob/' not in body
assert '[' not in body, 'placeholder left in public page'
assert '{{' not in body and '<sc-' not in body and 'onClick' not in body and 'onSubmit' not in body, 'unresolved template syntax'

html = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Maison Alexandre</title>
<meta name="description" content="Maison Alexandre. Seasonal Drops: one new accessory every season.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#17201B">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
__HELMET__
<style>html{scroll-behavior:smooth}@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}button:disabled{cursor:default}</style>
</head>
<body>
__BODY__
<script>
(function () {
  var MAX = 3, PRICE = 69, LINKS = __LINKS__;
  var q = { Crimson: 0, Navy: 0, Marigold: 0 }, view = 'All';
  var hasLinks = Object.keys(LINKS).length > 0;
  function all(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }
  function total() { return q.Crimson + q.Navy + q.Marigold; }
  function render() {
    var t = total();
    all('[data-view]').forEach(function (el) { el.style.display = el.getAttribute('data-view') === view ? 'contents' : 'none'; });
    all('[data-row]').forEach(function (el) { el.style.borderColor = el.getAttribute('data-row') === view ? '#17201B' : '#D5DBD4'; });
    all('[data-q]').forEach(function (el) { el.textContent = q[el.getAttribute('data-q')]; });
    all('[data-inc]').forEach(function (b) { b.disabled = t >= MAX; b.style.opacity = t >= MAX ? 0.35 : 1; });
    all('[data-dec]').forEach(function (b) { var none = q[b.getAttribute('data-dec')] === 0; b.disabled = none; b.style.opacity = none ? 0.35 : 1; });
    document.getElementById('order-summary').textContent = t === 0 ? 'Choose up to 3 scarves' : t + ' of 3 scarves \\u00b7 $' + (t * PRICE) + ', shipping included';
    document.getElementById('bag-count').textContent = t;
    if (hasLinks) {
      var btn = document.getElementById('checkout');
      var url = LINKS[q.Crimson + '-' + q.Navy + '-' + q.Marigold];
      btn.disabled = !url;
      btn.style.opacity = url ? 1 : 0.35;
    }
  }
  function step(name, d) {
    var next = q[name] + d;
    if (next < 0 || (d > 0 && total() >= MAX)) return;
    q[name] = next;
    if (d > 0) view = name;
    render();
  }
  all('[data-show]').forEach(function (b) { b.addEventListener('click', function () {
    view = b.getAttribute('data-show'); render();
    // on a phone the large photo sits above the list, so bring it into view
    var shot = document.getElementById('shot');
    if (shot && window.matchMedia('(max-width: 900px)').matches) {
      var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      shot.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'start' });
    }
  }); });
  all('[data-inc]').forEach(function (b) { b.addEventListener('click', function () { step(b.getAttribute('data-inc'), 1); }); });
  all('[data-dec]').forEach(function (b) { b.addEventListener('click', function () { step(b.getAttribute('data-dec'), -1); }); });
  all('[data-each]').forEach(function (b) { b.addEventListener('click', function () { q = { Crimson: 1, Navy: 1, Marigold: 1 }; view = 'All'; render(); }); });
  if (hasLinks) {
    document.getElementById('checkout').addEventListener('click', function () {
      var url = LINKS[q.Crimson + '-' + q.Navy + '-' + q.Marigold];
      if (url) window.location.href = url;
    });
  }
  render();

  var form = document.getElementById('list-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      document.getElementById('ask').style.display = 'none';
      document.getElementById('done').style.display = 'block';
    });
  }
})();
</script>
</body>
</html>
'''
html = html.replace('__HELMET__', helmet).replace('__BODY__', body).replace('__LINKS__', json.dumps(LINKS))
open(out_path, 'w', encoding='utf-8').write(html)
print(len(html.encode()), hashlib.sha1(html.encode()).hexdigest())
