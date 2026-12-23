# Regenerates all HTML pages (shared header/footer). Usage: python3 tools/build_pages.py .
# Note: overwrites the .html files - edit page text here, not in the HTML.
import sys, os
OUT = sys.argv[1]
U = "https://images.unsplash.com/photo-"
def img(pid, w=1200): return f"{U}{pid}?w={w}&q=75&auto=format"

LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="currentColor"/><path d="M16 25c0-7 3-12 9-14-1 7-4 11-9 14Zm0 0c0-6-3-10-8-11 1 6 3 9 8 11Z" fill="#9fd36a"/></svg>'
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%230f3d2e'/%3E%3Cpath d='M16 25c0-7 3-12 9-14-1 7-4 11-9 14Zm0 0c0-6-3-10-8-11 1 6 3 9 8 11Z' fill='%239fd36a'/%3E%3C/svg%3E"

NAV = [("irrigation.html", "Irrigation &amp; health"), ("royalty.html", "Plant royalties"),
       ("breeding.html", "Breeding"), ("about.html", "About us"), ("contact.html", "Contact")]

def head(title, desc, og):
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:image" content="{U}{og}?w=1200&h=630&fit=crop&q=80">
  <meta name="theme-color" content="#0f3d2e">
  <link rel="icon" href="{FAV}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
  <script>document.documentElement.className = "js" + (sessionStorage.getItem("agro-seen") ? " skip-loader" : "");</script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <div class="loader" aria-hidden="true">
    <div class="loader__in">
      <svg class="loader__mark" viewBox="0 0 64 64"><rect class="loader__box" x="2" y="2" width="60" height="60" rx="16"/><path class="loader__leaf" d="M32 50c0-14 6-24 18-28-2 14-8 22-18 28Z"/><path class="loader__leaf l2" d="M32 50c0-12-6-20-16-22 2 12 6 18 16 22Z"/></svg>
      <span class="loader__name">AgroSuite</span>
      <span class="loader__bar"><i></i></span>
    </div>
  </div>
  <div class="progress" aria-hidden="true"></div>
'''

AC = ' aria-current="page"'
ON = ' class="on"'
def header(cur):
    def links(): return "\n".join(
        f'        <a href="{h}"{AC if h == cur else ""}>{t}</a>' for h, t in NAV)
    return f'''
  <header class="nav" id="top">
    <div class="wrap nav__in">
      <a class="logo" href="index.html" aria-label="AgroSuite home">
        {LOGO}
        <span>AgroSuite</span>
      </a>
      <nav class="nav__links" aria-label="Main">
{links()}
      </nav>
      <a class="btn btn--primary nav__cta" href="contact.html">Book a demo</a>
      <button class="nav__toggle" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span><span></span></button>
    </div>
    <div class="menu" id="menu" hidden>
        <a href="index.html"{AC if cur == "index.html" else ""}>Home</a>
{links()}
      <a class="btn btn--primary" href="contact.html">Book a demo</a>
    </div>
  </header>
'''

FOOT = f'''
  <footer class="footer">
    <div class="wrap">
      <div class="footer__top">
        <div>
          <a class="logo logo--light" href="index.html" aria-label="AgroSuite home">
            <svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#1d5a43"/><path d="M16 25c0-7 3-12 9-14-1 7-4 11-9 14Zm0 0c0-6-3-10-8-11 1 6 3 9 8 11Z" fill="#9fd36a"/></svg>
            <span>AgroSuite</span>
          </a>
          <p class="footer__line">Software for breeders, plant licensors and growers.</p>
        </div>
        <div class="footer__cols">
          <div><h4>Products</h4><a href="irrigation.html">Irrigation &amp; health</a><a href="royalty.html">Plant royalties</a><a href="breeding.html">Breeding</a></div>
          <div><h4>Company</h4><a href="about.html">About us</a><a href="index.html#platform">Platform</a><a href="index.html#customers">Who we serve</a><a href="contact.html">Contact</a></div>
        </div>
      </div>
      <div class="footer__bottom">
        <span>© 2026 AgroSuite</span>
        <span>Photography via Unsplash</span>
      </div>
    </div>
  </footer>

  <script src="js/main.js"></script>
</body>
</html>
'''

def page_hero(pid, alt, crumb, eyebrow, h1, lead, second):
    return f'''
    <section class="hero hero--page" data-enter>
      <img class="hero__img" src="{img(pid, 2400)}" alt="{alt}" fetchpriority="high">
      <div class="hero__shade"></div>
      <div class="wrap hero__in">
        <p class="crumbs"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>{crumb}</span></p>
        <p class="eyebrow eyebrow--light">{eyebrow}</p>
        <h1>{h1}</h1>
        <p class="lead">{lead}</p>
        <div class="hero__actions">
          <a class="btn btn--light" href="contact.html">Book a demo</a>
          <a class="btn btn--ghost" href="#features">{second}</a>
        </div>
      </div>
    </section>
'''

ICONS = {
 "play": '<circle cx="12" cy="12" r="9"/><path d="m10 8.5 5.5 3.5-5.5 3.5v-7Z"/>',
 "spark": '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3Z"/><path d="M19 16v4M17 18h4"/>',
 "box": '<path d="M12 3 4 7v10l8 4 8-4V7l-8-4Z"/><path d="m4 7 8 4 8-4M12 11v10"/>',
 "pin": '<path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11Z"/><circle cx="12" cy="10" r="2.5"/>',
 "mobile": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>',
 "home": '<path d="M4 11 12 4l8 7v9H4v-9Z"/><path d="M10 20v-5h4v5"/>',
 "warn": '<path d="M12 4 3 19h18L12 4Z"/><path d="M12 10v4M12 16.6v.1"/>',
 "scan": '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3"/><path d="M8 9h8M8 12h8M8 15h5"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3M12 15v2"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
 "drop": '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11Z"/>',
 "flask": '<path d="M9 3h6M10 3v6L4.5 19a1.5 1.5 0 0 0 1.3 2h12.4a1.5 1.5 0 0 0 1.3-2L14 9V3"/><path d="M7 15h10"/>',
 "signal": '<path d="M5 12a7 7 0 0 1 14 0M8 12a4 4 0 0 1 8 0"/><circle cx="12" cy="12" r="1.5"/><path d="M12 14v7"/>',
 "leaf": '<path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19 13 11"/>',
 "shield": '<path d="M12 3 5 6v6c0 4.5 3 7.5 7 9 4-1.5 7-4.5 7-9V6l-7-3Z"/><path d="m9 12 2 2 4-4"/>',
 "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4l2-2Z"/><path d="M10 21h4"/>',
 "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5Z"/><path d="M8 7h7"/>',
 "doc": '<path d="M7 3h7l5 5v13H7V3Z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>',
 "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 11a3 3 0 1 0 0-6M21 20c0-2.6-1.6-4.8-4-5.6"/>',
 "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/>',
 "coins": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v6c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12v6c0 1.7 3.1 3 7 3s7-1.3 7-3v-6"/>',
 "chart": '<path d="M4 20V4M4 20h16"/><path d="m8 15 4-4 3 3 5-6"/>',
 "dna": '<path d="M7 3c0 6 10 6 10 12s-10 6-10 6M17 3c0 6-10 6-10 12"/><path d="M9 7h6M9 17h6"/>',
 "tree": '<rect x="9" y="3" width="6" height="4" rx="1"/><rect x="3" y="17" width="6" height="4" rx="1"/><rect x="15" y="17" width="6" height="4" rx="1"/><path d="M12 7v5M6 17v-5h12v5"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8L3 12Z"/><circle cx="7.5" cy="8.5" r="1.5"/>',
 "clip": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4h6v3H9zM9 12h6M9 16h4"/>',
 "funnel": '<path d="M3 5h18l-7 8v6l-4 2v-8L3 5Z"/>',
 "rocket": '<path d="M12 15l-3-3c1.5-5 5-8 10-8 0 5-3 8.5-8 10Z"/><path d="M9 12H5l2-4h4M12 15v4l4-2v-4"/>',
}
def icon(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[k]}</svg>'

def features(eyebrow, h2, items):
    cards = "\n".join(f'''          <div class="feat"><div class="feat__ic">{icon(i)}</div><h3>{t}</h3><p>{d}</p></div>''' for i, t, d in items)
    return f'''
    <section class="section" id="features">
      <div class="wrap">
        <div class="head">
          <p class="eyebrow">{eyebrow}</p>
          <h2>{h2}</h2>
        </div>
        <div class="features">
{cards}
        </div>
      </div>
    </section>
'''

def photos(h2, items):
    pics = "\n".join(f'          <div><img loading="lazy" src="{img(p, 1000)}" alt="{a}"></div>' for p, a in items)
    return f'''
    <section class="section section--tint">
      <div class="wrap">
        <div class="head"><p class="eyebrow">In the field</p><h2>{h2}</h2></div>
        <div class="photos3">
{pics}
        </div>
      </div>
    </section>
'''

def steps(h2, items):
    s = "\n".join(f'          <div class="step"><h3>{t}</h3><p>{d}</p></div>' for t, d in items)
    return f'''
    <section class="section">
      <div class="wrap">
        <div class="head"><p class="eyebrow">How it works</p><h2>{h2}</h2></div>
        <div class="steps">
{s}
        </div>
      </div>
    </section>
'''

PRODUCTS = {
 "irrigation.html": ("1515150144380-bca9f1650ed9", "Water spraying over young leafy crops", "01", "Irrigation, fertilisation &amp; health management", "Record daily water and soil readings, control fertiliser and pesticide stock, and treat crop problems from first report to safe harvest."),
 "royalty.html": ("1601004890684-d8cbf643f5f2", "A single ripe strawberry", "02", "Plant royalty management", "License plant varieties, track every plant from nursery to field, and collect every R&amp;D fee and royalty owed."),
 "breeding.html": ("1530836369250-ef72a3f5cda8", "Hand planting seedlings in a propagation tray", "03", "Breeding management", "Register germplasm, plan crosses, score trials offline and rank the best material for the next selection stage."),
}
def pcard(href, pid=None, more="View the product"):
    p = PRODUCTS[href]
    return f'''          <a class="pcard" href="{href}">
            <div class="pcard__img"><img loading="lazy" src="{img(pid or p[0], 1000)}" alt="{p[1]}"></div>
            <div class="pcard__body">
              <span class="tag">{p[2]}</span>
              <h3>{p[3]}</h3>
              <p>{p[4]}</p>
              <span class="more">{more} <i aria-hidden="true">→</i></span>
            </div>
          </a>'''

def others(cur):
    cards = "\n".join(pcard(h) for h in PRODUCTS if h != cur)
    return f'''
    <section class="section section--tint">
      <div class="wrap">
        <div class="head"><p class="eyebrow">Works with</p><h2>Connect it to the other AgroSuite systems.</h2></div>
        <div class="cards3 cards3--two">
{cards}
        </div>
      </div>
    </section>
'''

def cta(pid, alt, h2, p):
    return f'''
    <section class="cta">
      <img loading="lazy" src="{img(pid, 2000)}" alt="{alt}">
      <div class="wrap">
        <h2>{h2}</h2>
        <p>{p}</p>
        <div class="hero__actions">
          <a class="btn btn--light" href="contact.html">Book a demo</a>
          <a class="btn btn--ghost" href="index.html#products">See all products</a>
        </div>
      </div>
    </section>
'''

def overview(eyebrow, h2, sub, ticks, app, rev=False):
    t = "\n".join(f"            <li><b>{a}</b> {b}</li>" for a, b in ticks)
    return f'''
    <section class="section section--tint">
      <div class="wrap split split--center{" split--rev" if rev else ""}">
        <div class="split__text">
          <p class="eyebrow">{eyebrow}</p>
          <h2>{h2}</h2>
          <p class="sub">{sub}</p>
          <ul class="ticks">
{t}
          </ul>
        </div>
        <div class="split__media">
{app}
        </div>
      </div>
    </section>
'''

def app(title, side, active, main):
    items = "\n".join(f'              <span{ON if s == active else ""}>{s}</span>' for s in side)
    return f'''          <div class="app app--lg" data-live aria-label="{title} preview">
            <div class="app__bar"><span></span><span></span><span></span><em>{title}</em></div>
            <div class="app__body">
              <div class="app__side">
{items}
              </div>
              <div class="app__main">
{main}
              </div>
            </div>
          </div>'''

def write(name, html):
    with open(os.path.join(OUT, name), "w") as f: f.write(html)


# ---------------- DEVICE MOCKUPS ----------------
def laptop(nav, active, title, sub, pill, kpis, left, right):
    side = "".join(f'<span{ON if n == active else ""}>{n}</span>' for n in nav)
    k = "".join(f'<div><small>{a}</small><b>{b}</b><em{" class=" + chr(34) + "w" + chr(34) if w else ""}>{c}</em></div>' for a, b, c, w in kpis)
    return f"""          <div class="laptop">
            <div class="laptop__screen">
              <div class="screen">
                <div class="s-side"><b><i></i>AgroSuite</b>{side}</div>
                <div class="s-main">
                  <div class="s-top"><div><h4>{title}</h4><small>{sub}</small></div><span class="s-pill">{pill}</span></div>
                  <div class="s-kpis">{k}</div>
                  <div class="s-grid">
                    <div class="s-card">{left}</div>
                    <div class="s-card">{right}</div>
                  </div>
                </div>
              </div>
            </div>
            <div class="laptop__base"></div>
          </div>"""

def phone(body):
    return f"""          <div class="phone"><div class="screen">{body}</div></div>"""

PARTS = []
def mock(cls, eyebrow, h2, sub, lap, ph):
    PARTS.append((lap, ph))
    light = " head--light" if "dark" in cls else ""
    eb = " eyebrow--light" if "dark" in cls else ""
    return f"""
    <section class="section mock {cls}">
      <div class="wrap">
        <div class="head{light}">
          <p class="eyebrow{eb}">{eyebrow}</p>
          <h2>{h2}</h2>
          <p class="sub"{' style="color:rgba(255,255,255,.75)"' if light else ""}>{sub}</p>
        </div>
        <div class="devices" data-tilt data-live role="img" aria-label="{h2} Laptop and phone screens">
{lap}
{ph}
        </div>
      </div>
    </section>
"""

def bars(vals, labels, colour="#4aa7d8"):
    w = 300 / len(vals); out = []
    for i, (v, l) in enumerate(zip(vals, labels)):
        h = v * 1.1; x = i * w + w * .2
        out.append(f'<rect class="gb" style="--d:{.25 + i * .08:.2f}s" x="{x:.0f}" y="{120 - h:.0f}" width="{w * .6:.0f}" height="{h:.0f}" rx="4" fill="{colour}"/><text x="{x + w * .3:.0f}" y="136" font-size="10" text-anchor="middle" fill="#5a6a62">{l}</text>')
    return f'<svg viewBox="0 0 300 140" preserveAspectRatio="xMidYMid meet">{"".join(out)}</svg>'

def hbars(rows):
    out = []
    for i, (l, v, t) in enumerate(rows):
        y = i * 26 + 4
        out.append(f'<text x="0" y="{y + 12}" font-size="10.5" fill="#13221c">{l}</text><rect x="92" y="{y + 2}" width="180" height="12" rx="6" fill="#eef3ec"/><rect class="gl" style="--d:{.3 + i * .1:.2f}s" x="92" y="{y + 2}" width="{v * 1.8:.0f}" height="12" rx="6" fill="#2f8f4e"/><text x="300" y="{y + 12}" font-size="10" text-anchor="end" fill="#5a6a62">{t}</text>')
    return f'<svg viewBox="0 0 300 {len(rows) * 26 + 4}" preserveAspectRatio="xMidYMid meet">{"".join(out)}</svg>'

def heatmap():
    import random
    random.seed(7); out = []
    for r in range(6):
        for c in range(12):
            v = random.random()
            if (r, c) in [(1, 4), (3, 8), (4, 2)]: v = 1
            out.append(f'<rect class="pop" style="--d:{.2 + (r * 12 + c) * .012:.3f}s" x="{c * 25}" y="{r * 22}" width="22" height="19" rx="4" fill="#2f8f4e" fill-opacity="{0.15 + v * 0.85:.2f}"/>')
    return f'<svg viewBox="0 0 298 130" preserveAspectRatio="xMidYMid meet">{"".join(out)}</svg>'

def lst(rows):
    return '<div class="s-list">' + "".join(f'<div><span><i class="s-dot{(" " + d) if d else ""}"></i>{a}</span><small>{b}</small></div>' for d, a, b in rows) + "</div>"

HOME_MOCK = mock("section--tint", "On every screen", "One platform in the office, the trial plot and the field.",
  "Managers follow the day on the desktop. Field teams record readings, crop health and trial scores on their phones, even without signal.",
  laptop(["Overview", "Field readings", "Crop health", "Royalties", "Breeding", "Reports"], "Overview", "Good morning", "Overview across all three systems", "Season 2026",
    [("Fields recorded today", "24 / 26", "2 missing", 1), ("Deliveries verified", "38 / 42", "4 to check", 1), ("Trial plots scored", "1,120", "+86 this week", 0), ("Open health cases", "3", "1 new today", 1)],
    '<h5>Field readings this week <small>per day</small></h5>' + bars([88, 92, 84, 96, 92, 80, 88], ["M", "T", "W", "T", "F", "S", "S"], "#2f8f4e"),
    '<h5>Latest activity <small>today</small></h5>' + lst([("", "North 3 · reading saved", "06:12"), ("w", "South 2 · health case", "08:40"), ("", "Trial A · row 12 scored", "10:30"), ("", "DN-0412 · verified", "11:05")])),
  phone('<div class="p-head"><b>Today</b><small>Field app</small></div>'
        f'<div class="p-photo"><img loading="lazy" src="{img("1586771107445-d3ca888129ff", 500)}" alt=""></div>'
        '<div class="p-card"><b>North 3 · reading</b><small>EC 2.4 · pH 6.3 · moisture 31%</small></div>'
        '<div class="p-card"><b>South 2 · health case</b><small>3 photos sent</small></div>'
        '<div class="p-card"><b>Trial A · scores</b><small>Row 12 · 24 plots left</small></div>'
        '<div class="p-btn">Add a record</div>'))

MOCK_IRR = mock("section--dark mock--dark", "In the office and in the field", "Readings from the field, checked in the office.",
  "Field staff enter the day's readings on an Android phone. The dashboard shows which fields are recorded, which are missing and which values need a second look.",
  laptop(["Dashboard", "Records", "Reports", "Stock", "Suppliers", "Harvest", "Crop clinic"], "Dashboard", "Today · 12 fields", "Submissions, missing fields and data quality", "Today",
    [("Recorded today", "10 / 12", "2 missing", 1), ("Flagged values", "3", "To review", 1), ("Sync conflicts", "1", "To review", 1), ("Open health cases", "4", "1 new today", 0)],
    '<h5>Water EC <small>North 3 · last 7 days</small></h5>' + bars([72, 75, 70, 78, 82, 76, 80], ["M", "T", "W", "T", "F", "S", "S"]),
    '<h5>Needs attention <small>today</small></h5>' + lst([("r", "South 2 · water pH 7.9", "Flagged"), ("w", "East 1 · no reading", "Missing"), ("w", "North 4 · two readings", "Review"), ("r", "South 2 · pre-harvest", "Wait")])),
  phone('<div class="p-head"><b>Daily reading</b><small>Offline</small></div>'
        f'<div class="p-photo"><img loading="lazy" src="{img("1592982537447-7440770cbfc9", 500)}" alt=""></div>'
        '<div class="p-field"><label>Field</label><div>North 3 <span>▾</span></div></div>'
        '<div class="p-field"><label>Water EC</label><div>2.4 <span>✓</span></div></div>'
        '<div class="p-field"><label>Water pH</label><div>6.3 <span>✓</span></div></div>'
        '<div class="p-btn">Save reading</div>'))

MOCK_ROY = mock("section--dark mock--dark", "In the portal and the grower app", "Royalties in the office, plantings confirmed from the field.",
  "The licensor follows charges, deliveries and payments in the web portal. Growers order plants and confirm each planting from their phone.",
  laptop(["Dashboard", "Varieties", "Licences", "Orders", "Deliveries", "Reconciliation", "Finance"], "Dashboard", "Royalties 2026", "All countries · all varieties", "EUR",
    [("Charged", "€ 486k", "+12% vs 2025", 0), ("Collected", "€ 391k", "80% of charged", 0), ("Deliveries verified", "38 / 42", "4 to check", 1), ("Licensed nurseries", "18", "6 countries", 0)],
    '<h5>Royalties by variety <small>€ thousands</small></h5>' + hbars([("Strawberry SB-7", 92, "€ 168k"), ("Blueberry BL-3", 64, "€ 117k"), ("Strawberry SB-9", 48, "€ 88k"), ("Raspberry RS-2", 36, "€ 66k"), ("Blackberry BK-1", 26, "€ 47k")]),
    '<h5>Delivery notes <small>this week</small></h5>' + lst([("", "DN-0412 · SB-7", "Verified"), ("", "DN-0415 · BL-3", "Verified"), ("w", "DN-0418 · RS-2", "To verify"), ("r", "DN-0421 · SB-9", "Query")])),
  phone('<div class="p-head"><b>Confirm planting</b><small>DN-0412</small></div>'
        f'<div class="p-photo"><img loading="lazy" src="{img("1464965911861-746a04b4bca6", 500)}" alt=""></div>'
        '<div class="p-field"><label>Variety</label><div>Strawberry SB-7</div></div>'
        '<div class="p-field"><label>Plants delivered</label><div>120,000</div></div>'
        '<div class="p-field"><label>Field</label><div>North 3 · 4.2 ha <span>▾</span></div></div>'
        '<div class="p-btn">Confirm planting</div>'))

MOCK_BRD = mock("section--dark mock--dark", "In the office and in the trial field", "Set up the trial on screen, score it in the field.",
  "Breeders lay out the trial, review the scores and rank the entries. Technicians score plots on Android or iOS, offline, and see entry numbers only.",
  laptop(["Germplasm", "Crosses", "Pipeline", "Trials", "Analysis", "Plant stock", "Ontology"], "Trials", "Trial A · Strawberry 2026", "72 plots · 3 blocks · 24 entries", "Site North",
    [("Plots scored", "72 / 72", "Complete", 0), ("Entries", "24", "2 are checks", 0), ("Yield heritability", "0.62", "Analysed", 0), ("Outliers", "5", "To review", 1)],
    '<h5>Field map <small>yield by plot</small></h5>' + heatmap(),
    '<h5>Selection index <small>top entries</small></h5>' + lst([("", "SB-24-118", "128"), ("", "SB-24-073", "121"), ("", "SB-23-210", "117"), ("w", "SB-24-009", "104")])),
  phone('<div class="p-head"><b>Plot 27</b><small>Entry 14</small></div>'
        f'<div class="p-photo"><img loading="lazy" src="{img("1530836369250-ef72a3f5cda8", 500)}" alt=""></div>'
        '<div class="p-card">'
        '<div class="p-rate"><span>Yield</span><i><s class="on"></s><s class="on"></s><s class="on"></s><s class="on"></s><s></s></i></div>'
        '<div class="p-rate"><span>Firmness</span><i><s class="on"></s><s class="on"></s><s class="on"></s><s></s><s></s></i></div>'
        '<div class="p-rate"><span>Flavour</span><i><s class="on"></s><s class="on"></s><s class="on"></s><s class="on"></s><s class="on"></s></i></div>'
        '</div>'
        '<div class="p-field"><label>Note</label><div>Large, glossy fruit</div></div>'
        '<div class="p-field"><label>Sync</label><div>Saved offline <span>✓</span></div></div>'
        '<div class="p-btn">Save &amp; next plot</div>'))

# Home: one tab per product, each showing that product's laptop + phone screens
def home_tabs():
    # Scroll-driven: the section pins while scrolling and steps through the four mockups.
    items = [("irr", "Irrigation &amp; health", "Field readings, stock and crop health", "irrigation.html", "See irrigation &amp; health", PARTS[1]),
             ("roy", "Plant royalties", "Licences, deliveries and royalties", "royalty.html", "See plant royalties", PARTS[2]),
             ("brd", "Breeding", "Crosses, trials and selection", "breeding.html", "See breeding management", PARTS[3]),
             ("all", "Overview", "All three systems in one view", "#products", "See all three products", PARTS[0])]
    btns, panels = [], []
    for i, (k, label, desc, href, link, (lap, ph)) in enumerate(items):
        sel = i == 0
        ti = "" if sel else ' tabindex="-1"'
        btns.append(f'<button class="tab" role="tab" id="tab-{k}" aria-controls="panel-{k}" aria-selected="{str(sel).lower()}"{ti} data-href="{href}" data-link="{link}"><span class="tab__bar" aria-hidden="true"><i></i></span><span class="tab__label">{label}</span><small class="tab__desc">{desc}</small></button>')
        panels.append(f"""            <div class="tabpanel{" is-active" if sel else ""}" role="tabpanel" id="panel-{k}" aria-labelledby="tab-{k}">
              <div class="devices" data-tilt data-live>
{lap}
{ph}
              </div>
            </div>""")
    return f"""
    <section class="mock section--tint scrolly" id="screens" style="--n:{len(items)}">
      <div class="scrolly__sticky">
        <div class="wrap scrolly__grid">
          <div class="scrolly__text">
            <p class="eyebrow">See the software</p>
            <h2>Each system on the desktop and in the field.</h2>
            <p class="sub">Scroll to step through the screens managers use in the office and teams use in the field.</p>
            <div class="tabs" role="tablist" aria-label="Choose a product">
              {"".join(btns)}
            </div>
            <a class="textlink scrolly__link" href="{items[0][3]}">{items[0][4]} <i aria-hidden="true">→</i></a>
          </div>
          <div class="scrolly__stage">
{chr(10).join(panels)}
          </div>
        </div>
      </div>
    </section>
"""

# ---------------- HOME ----------------
home = head("AgroSuite — Farm management software for breeders, licensors and growers",
            "Three connected systems for agriculture: irrigation, fertilisation and crop health; plant royalty management; and breeding management.",
            "1495107334309-fcf20504a5ab") + header("index.html") + f'''
  <main id="main">
    <section class="hero" data-enter>
      <img class="hero__img" src="{img('1495107334309-fcf20504a5ab', 2400)}" alt="Green crop field at sunrise under a tree canopy" fetchpriority="high">
      <div class="hero__shade"></div>
      <div class="wrap hero__in">
        <p class="eyebrow eyebrow--light">Software for open field, greenhouse and nursery</p>
        <h1>A one-stop solution for smarter operations—built for breeders, plant licensors, and growers.</h1>
        <p class="lead">Three connected systems: water and crop health on the farm, royalties on every licensed plant, and the breeding trials that create the next variety.</p>
        <div class="hero__actions">
          <a class="btn btn--light" href="contact.html">Book a demo</a>
          <a class="btn btn--ghost" href="#products">See the three systems</a>
        </div>
        <a class="scroll-cue" href="#products" aria-label="Scroll to the products"><span>Scroll</span><i aria-hidden="true"></i></a>
        <ul class="hero__facts" aria-label="At a glance">
          <li><strong>3</strong> systems on one data platform</li>
          <li><strong>Web &amp; mobile</strong> for office and field teams</li>
          <li><strong>Multi-language</strong> for growers in any region</li>
        </ul>
      </div>
    </section>

    <div class="marquee" aria-label="What AgroSuite covers">
      <div class="marquee__track">
        <ul><li>Daily field readings</li><li>Fertiliser stock</li><li>Crop health clinic</li><li>Harvest records</li><li>Offline field apps</li><li>Variety licences</li><li>Delivery tracking</li><li>Royalty invoicing</li><li>Cross planning</li><li>Pedigree tracking</li><li>Trial scoring</li></ul>
        <ul aria-hidden="true"><li>Daily field readings</li><li>Fertiliser stock</li><li>Crop health clinic</li><li>Harvest records</li><li>Offline field apps</li><li>Variety licences</li><li>Delivery tracking</li><li>Royalty invoicing</li><li>Cross planning</li><li>Pedigree tracking</li><li>Trial scoring</li></ul>
      </div>
    </div>

    <section class="section" id="products">
      <div class="wrap">
        <div class="head">
          <p class="eyebrow">Our products</p>
          <h2>Three systems, one record from the breeding plot to the harvest.</h2>
          <p class="sub">Use one on its own or connect all three. Varieties, growers and fields are shared, so nothing is typed twice.</p>
        </div>
        <div class="cards3">
{pcard("irrigation.html")}
{pcard("royalty.html", "1464965911861-746a04b4bca6")}
{pcard("breeding.html", "1523348837708-15d4a09cfac2")}
        </div>
      </div>
    </section>

{home_tabs()}
    <section class="statement" aria-labelledby="st-h">
      <div class="wrap">
        <h2 id="st-h" class="statement__text" data-words>A variety bred in the trial plot is licensed to growers, watered and fed on their farms, and paid for in royalties, all in one record.</h2>
      </div>
    </section>

    <section class="section section--tint" id="platform">
      <div class="wrap split split--center">
        <div class="split__text">
          <p class="eyebrow">The platform</p>
          <h2>One data layer under all three systems.</h2>
          <p class="sub">Varieties, growers, fields and contracts live once. Each system reads and writes the same records, with roles and permissions for every team.</p>
          <ul class="ticks ticks--two">
            <li><b>Cloud hosted</b> and reachable on web and mobile.</li>
            <li><b>Role-based access</b> for growers, agronomists and finance.</li>
            <li><b>Audit log</b> of every change.</li>
            <li><b>Offline field apps</b> that sync on signal.</li>
          </ul>
        </div>
        <div class="split__media">
          <div class="hub hub--white" aria-hidden="true">
            <svg viewBox="0 0 480 400">
              <path class="hub__line" d="M240 200 L90 80"/><path class="hub__line" d="M240 200 L390 80"/><path class="hub__line" d="M240 200 L240 340"/>
              <path class="hub__pulse" d="M240 200 L90 80"/><path class="hub__pulse p2" d="M240 200 L390 80"/><path class="hub__pulse p3" d="M240 200 L240 340"/>
              <circle cx="240" cy="200" r="62" fill="#0f3d2e"/><text x="240" y="196" class="hub__t1">AgroSuite</text><text x="240" y="216" class="hub__t2">shared records</text>
              <g class="hub__node"><rect x="20" y="48" width="140" height="64" rx="14"/><text x="90" y="76">Irrigation</text><text x="90" y="95" class="s">&amp; crop health</text></g>
              <g class="hub__node"><rect x="320" y="48" width="140" height="64" rx="14"/><text x="390" y="76">Plant</text><text x="390" y="95" class="s">royalties</text></g>
              <g class="hub__node"><rect x="170" y="308" width="140" height="64" rx="14"/><text x="240" y="336">Breeding</text><text x="240" y="355" class="s">management</text></g>
            </svg>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--dark" id="customers">
      <div class="wrap">
        <div class="head head--light">
          <p class="eyebrow eyebrow--light">Who we serve</p>
          <h2>Built for the people who grow, license and breed plants.</h2>
        </div>
        <div class="people">
          <figure class="pc"><img loading="lazy" src="{img('1530507629858-e4977d30e9e0', 800)}" alt="Woman harvesting leafy greens in a field"><div class="pc__t"><h3>Growers &amp; farms</h3><p>Field readings, stock and crop health.</p></div></figure>
          <figure class="pc"><img loading="lazy" src="{img('1589923188900-85dae523342b', 800)}" alt="Grower planting young plants through mulch film"><div class="pc__t"><h3>Nurseries</h3><p>Orders, delivery notes and royalties.</p></div></figure>
          <figure class="pc"><img loading="lazy" src="{img('1622383563227-04401ab4e5ea', 800)}" alt="Gloved hands holding a young plant with its soil"><div class="pc__t"><h3>Breeders</h3><p>Crosses, pedigrees and trial scores.</p></div></figure>
          <figure class="pc"><img loading="lazy" src="{img('1605000797499-95a51c5269ae', 800)}" alt="Team of workers carrying crates across a field"><div class="pc__t"><h3>Cooperatives</h3><p>Many members, one shared view.</p></div></figure>
        </div>
      </div>
    </section>
{cta("1625246333195-78d9c38ad449", "Rows of young maize plants seen from ground level", "See the systems with your own crops and varieties.", "A 30-minute walkthrough set up with your crops, varieties or trial data.")}
  </main>
''' + FOOT
write("index.html", home)

# ---------------- ROYALTY ----------------
roy_app = app("Orders &amp; deliveries", ["Dashboard", "Varieties", "Licences", "Orders", "Deliveries", "Reconciliation", "Finance"], "Deliveries", '''                <div class="app__title"><b>Deliveries this week</b><small>Strawberry, blueberry, raspberry</small></div>
                <div class="chips"><span class="chip"><b>42</b> deliveries</span><span class="chip"><b>18</b> nurseries</span><span class="chip"><b>6</b> countries</span></div>
                <table class="tbl">
                  <thead><tr><th>Delivery</th><th>Variety</th><th>Plants</th><th>Royalty</th></tr></thead>
                  <tbody>
                    <tr><td>DN-0412</td><td>Strawberry SB-7</td><td>120,000</td><td><i class="ok">Charged</i></td></tr>
                    <tr><td>DN-0415</td><td>Blueberry BL-3</td><td>18,500</td><td><i class="ok">Paid</i></td></tr>
                    <tr><td>DN-0418</td><td>Raspberry RS-2</td><td>64,000</td><td><i class="warn">To verify</i></td></tr>
                    <tr><td>DN-0421</td><td>Strawberry SB-9</td><td>45,000</td><td><i class="warn">Query</i></td></tr>
                  </tbody>
                </table>
                <div class="alert alert--ok"><span aria-hidden="true">✓</span><div><b>Licence checked</b>The nursery is authorised for SB-7 in this country.</div></div>''')

BENEFITS = [
    ("coins", "Never miss a royalty", "Royalties are charged on the plants actually delivered, and undeclared sales are flagged."),
    ("tree", "Full plant traceability", "Every delivery creates a planting record, linked to its farm and field."),
    ("signal", "Works offline in the field", "Growers and field agents keep working without signal, and the apps sync once they are back online."),
    ("globe", "Multi-country ready", "Currencies such as EUR and INR, tax rules for each country, and three languages."),
]
def benefits(h2, items):
    c = "\n".join(f'          <div class="feat benefit"><div class="feat__ic">{icon(i)}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in items)
    return f'''
    <section class="section">
      <div class="wrap">
        <div class="head"><p class="eyebrow">Key benefits</p><h2>{h2}</h2></div>
        <div class="benefits">
{c}
        </div>
      </div>
    </section>
'''

# Small live visuals shown beside some modules (sample data)
def viz(title, note, body, label):
    return f'''<div class="viz" data-live role="img" aria-label="{label}"><div class="viz__top"><b>{title}</b><small>{note}</small></div>{body}</div>'''
def vrow(a, b, cls=""): return f'<div class="viz__row"><span>{a}</span><em{" class=" + chr(34) + cls + chr(34) if cls else ""}>{b}</em></div>'
VIZ_SIM = viz("Royalty simulator", "120,000 plants",
    vrow("First 50,000 × € 0.10", "€ 5,000") + vrow("Next 50,000 × € 0.08", "€ 4,000") + vrow("Last 20,000 × € 0.06", "€ 1,200") +
    '<div class="viz__total"><span>Royalty</span><b>€ 10,200</b></div>',
    "Example of the royalty simulator: a tiered tariff on 120,000 plants gives a royalty of 10,200 euros.")
VIZ_LIFE = viz("Planting PL-0412", "Strawberry SB-7",
    '<ol class="viz__line"><li><b>Delivered</b><small>12 Mar 2024 · 120,000 plants</small></li><li><b>Replacement</b><small>5 Sep 2024 · 500 plants</small></li><li><b>Field inspection</b><small>20 Jan 2027</small></li><li><b>Lifecycle extended</b><small>Approved to Mar 2028</small></li></ol>',
    "Example history of one planting: delivery, replacement, field inspection and an approved lifecycle extension.")
VIZ_MAP = viz("Field North 3", "4.2 ha",
    '<svg viewBox="0 0 320 190"><rect width="320" height="190" rx="12" fill="#e4ecd9"/><path d="M0 150 C90 130 190 175 320 140" stroke="#b8d2e6" stroke-width="9" fill="none"/>'
    '<path d="M196 28 L296 22 L300 104 L214 112 Z" fill="#fff" fill-opacity=".55" stroke="#8fa396" stroke-width="1.5" stroke-dasharray="5 4"/>'
    '<path class="viz__area pop" style="--d:1.4s" d="M40 40 L170 26 L188 112 L62 126 Z" fill="#2f8f4e" fill-opacity=".28"/>'
    '<path class="draw" d="M40 40 L170 26 L188 112 L62 126 Z" fill="none" stroke="#2f8f4e" stroke-width="3" stroke-linejoin="round"/>'
    + "".join(f'<circle class="pop" style="--d:{.4 + i * .3:.1f}s" cx="{x}" cy="{y}" r="6" fill="#fff" stroke="#0f3d2e" stroke-width="3"/>' for i, (x, y) in enumerate([(40, 40), (170, 26), (188, 112), (62, 126)])) +
    '<text x="114" y="82" text-anchor="middle" font-size="15" font-weight="600" fill="#0f3d2e">North 3</text><text x="254" y="72" text-anchor="middle" font-size="13" fill="#5a6a62">North 4</text></svg>',
    "Example map with the GPS boundary of a field being drawn from four points.")
VIZ_MATCH = viz("Sales report · March", "Nursery 0031",
    vrow("DN-0287 · 24,000 plants", "Matched", "ok") + vrow("DN-0291 · 12,500 plants", "Matched", "ok") + vrow("DN-0295 · not in report", "Unreported delivery", "warn") + vrow("Sale of 6,000 · no delivery", "Undeclared sale", "bad"),
    "Example of a nursery sales report matched against deliveries, with one unreported delivery and one undeclared sale flagged.")

MODULES = [
 ("varieties", "book", "Variety &amp; licensing management", [
   "A catalogue of plant categories and varieties: strawberry, raspberry, blueberry, blackberry and more",
   "Licences per nursery, country and territory: exclusive, semi-exclusive or non-exclusive, with validity periods",
   "Licences are checked automatically on every order, so only authorised nurseries can supply a variety",
   "Each variety has its own lifecycle length and claim period"], None),
 ("agreements", "calc", "Agreements &amp; royalty engine", [
   "Versioned agreements for licensing, propagation, commercial royalties and R&amp;D fees",
   "Six calculation methods: per plant, tiered (graduated or volume), percentage, fixed per transaction, per hectare, and combinations, with optional minimums and maximums",
   "Rules are dated: a new tariff applies from its start date, and past charges are never recalculated",
   "A royalty simulator tests a tariff before it is activated",
   "Every charge records exactly how it was calculated"], VIZ_SIM),
 ("orders", "box", "Ordering &amp; deliveries", [
   "Growers order several varieties from several nurseries in one order",
   "R&amp;D fees are calculated automatically, with online or bank payment",
   "Nurseries accept or reject orders and update production status",
   "Partial deliveries are supported, and royalties are charged on the plants actually delivered",
   "The licensor verifies every delivery note, and double charging is impossible"], None),
 ("genealogy", "tree", "Plant genealogy &amp; lifecycle", [
   "A planting record for every delivery, linked to the farm and field",
   "The full history of each planting: replacements, extensions and discontinuation",
   "Expiry alerts and lifecycle extension requests, approved after a field inspection",
   "Replacement rules decide whether a new royalty applies"], VIZ_LIFE),
 ("fields", "pin", "Field &amp; GPS management", [
   "Farms and fields with GPS boundaries, captured by walking the field or drawing on the map",
   "Automatic area calculation and boundary history",
   "A map of all registered fields, with alerts for possible overlaps"], VIZ_MAP),
 ("verification", "clip", "Field verification app", [
   "Inspections assigned to field agents",
   "Works fully offline: GPS position, boundary capture, geo-tagged photos, checklists and reports",
   "Syncs automatically when back online, including in the background"], None),
 ("grower-app", "mobile", "Grower mobile app", [
   "Self-registration, farms and fields, ordering and payments",
   "Planting confirmation, replacement and extension requests, and claims",
   "Works offline in the field"], None),
 ("nursery", "home", "Nursery portal", [
   "Incoming orders, production updates and delivery notes",
   "Royalty statements, invoices and online payment",
   "Sales report uploads and downloadable reports"], None),
 ("claims", "warn", "Claims &amp; complaints", [
   "Claims for damaged, wrong, late or missing plants",
   "Deadlines per variety, with late claims held for approval",
   "Review, inspection and resolution workflow"], None),
 ("reconciliation", "scan", "Reconciliation &amp; AI document reading", [
   "Imports nursery sales reports from Excel, CSV, PDF, photos or email",
   "AI extraction reads documents and invoices automatically",
   "Every row is checked by a person before use",
   "Matching against recorded deliveries flags undeclared sales and unreported deliveries"], VIZ_MATCH),
 ("finance", "coins", "Finance", [
   "Multi-currency (EUR, INR and more) with exchange rates and per-country tax rules",
   "Invoices, partial payments and outstanding balances",
   "Online payments: Stripe, PayPal and Razorpay (UPI for India)",
   "Corrections only through approved adjustments, with multi-level approval and separation of duties"], None),
 ("reports", "chart", "Dashboards &amp; reports", [
   "Management, financial, operational and reconciliation dashboards with charts",
   "17 reports: royalties, overdue payments, tax, compliance, unauthorised-propagation alerts and more",
   "Export to PDF, Excel or CSV"], None),
 ("notifications", "bell", "Notifications", [
   "In-app, email, push and SMS (WhatsApp ready)",
   "Payment-due and expiry reminders",
   "Editable message templates in English, Italian and Spanish"], None),
 ("security", "lock", "Administration &amp; security", [
   "Configurable roles and permissions, and approval levels",
   "Users, countries, territories, taxes and exchange rates managed from the portal",
   "Each organisation sees only its own data",
   "A tamper-evident audit trail of every change",
   "Light and dark themes, three languages, works on phones"], None),
]
# Left tabs: consecutive modules gathered into groups (icon, name, how many modules)
MOD_GROUPS = [("doc", "Licensing &amp; orders", 3), ("leaf", "Plants &amp; fields", 3), ("users", "Growers &amp; nurseries", 2), ("coins", "Claims &amp; finance", 3), ("shield", "Reports &amp; security", 3)]
def modules(h2, sub, mods, tabs):
    groups, n = [], 0
    for g, (gic, name, size) in enumerate(tabs):
        part = mods[n:n + size]
        links = "".join(f'<a href="#{m[0]}">{m[2]}</a>' for m in part)
        groups.append(f'''            <div class="modtabs__group{" is-open" if g == 0 else ""}">
              <a class="modtabs__head" href="#{part[0][0]}"><i>{icon(gic)}</i><span>{name}</span><small aria-hidden="true">{n + 1}–{n + size}</small></a>
              <div class="modtabs__sub"><div>{links}</div></div>
            </div>''')
        n += size
    assert n == len(mods)
    arts = []
    for i, (k, ic, t, li, v) in enumerate(mods, 1):
        lis = "".join(f"<li>{x}</li>" for x in li)
        arts.append(f'''            <article class="mod{" mod--viz" if v else ""}" id="{k}">
              <div class="mod__head"><div class="feat__ic">{icon(ic)}</div><h3>{t}</h3><span class="mod__n" aria-hidden="true">{i:02d}</span></div>
              <div class="mod__body"><ul class="mod__list">{lis}</ul>{v or ""}</div>
            </article>''')
    nl = chr(10)
    return f'''
    <section class="section" id="features">
      <div class="wrap">
        <div class="head"><p class="eyebrow">Features</p><h2>{h2}</h2><p class="sub">{sub}</p></div>
        <div class="mods">
          <nav class="modtabs" aria-label="Modules">
{nl.join(groups)}
          </nav>
          <div class="mods__list">
{nl.join(arts)}
          </div>
        </div>
      </div>
    </section>
'''

def apps():
    portal = ('<div class="win"><div class="app__bar"><span></span><span></span><span></span><em>Web portal</em></div><div class="win__body">'
      + vrow("Order OR-1042 · 3 varieties", "Accepted", "ok") + vrow("Order OR-1043 · 1 variety", "In production", "warn") + vrow("Delivery DN-0418", "To verify", "warn") + vrow("Invoice INV-0296", "Paid", "ok") + vrow("Claim CL-0017", "In review", "warn") + '</div></div>')
    grower = phone('<div class="p-head"><b>New order</b><small>2 nurseries</small></div>'
      '<div class="p-card"><b>Strawberry SB-7</b><small>Nursery 0031 · 120,000 plants</small></div>'
      '<div class="p-card"><b>Blueberry BL-3</b><small>Nursery 0044 · 18,500 plants</small></div>'
      '<div class="p-field"><label>Deliver to</label><div>North farm <span>▾</span></div></div><div class="p-btn">Place order</div>')
    agent = phone('<div class="p-head"><b>Inspection</b><small>Offline</small></div>'
      f'<div class="p-photo"><img loading="lazy" src="{img("1530836369250-ef72a3f5cda8", 500)}" alt=""></div>'
      '<div class="p-field"><label>GPS position</label><div>Recorded <span>✓</span></div></div>'
      '<div class="p-field"><label>Boundary</label><div>4 points · 4.2 ha</div></div><div class="p-btn">Save report</div>')
    items = [
      ("Web portal", "For the licensor and nurseries. Licences, orders, deliveries, finance and reports in the browser, on a computer or a phone.", portal),
      ("Grower app", "For growers. Register farms and fields, order plants, pay, confirm plantings and send claims. Works offline in the field.", grower),
      ("Field agent app", "For inspectors. Assigned inspections with boundaries, geo-tagged photos and checklists, recorded fully offline.", agent),
    ]
    c = "\n".join(f'          <div class="appcard"><div class="appcard__pic" data-live aria-hidden="true">{pic}</div><div class="appcard__txt"><h3>{t}</h3><p>{d}</p></div></div>' for t, d, pic in items)
    return f'''
    <section class="section section--tint" id="apps">
      <div class="wrap">
        <div class="head"><p class="eyebrow">Apps</p><h2>One portal and two mobile apps.</h2></div>
        <div class="apps">
{c}
        </div>
      </div>
    </section>
'''

roy = head("Plant propagation & royalty management — AgroSuite",
           "License plant varieties, track every plant from nursery to field, and collect every R&D fee and royalty owed, across countries and currencies.",
           "1464965911861-746a04b4bca6") + header("royalty.html") + '\n  <main id="main">' + page_hero(
    "1464965911861-746a04b4bca6", "Freshly harvested strawberries", "Plant royalties",
    "Product 02", "Plant propagation and royalty management.",
    "One platform to license plant varieties, track every plant from nursery to field, and collect every R&amp;D fee and royalty owed, across countries and currencies.",
    "See the features") + benefits("From the licence to the last royalty payment.", BENEFITS) + overview(
    "Orders to royalties", "Every charge starts from a verified delivery.",
    "Growers order from licensed nurseries, nurseries deliver, and the licensor verifies the delivery note. The royalty follows from the agreement in force on that date.",
    [("Licences", "checked automatically on every order."), ("Royalties", "charged on the plants actually delivered."), ("Every charge", "records how it was calculated.")],
    roy_app, rev=True) + modules("Fourteen modules, one record of every plant.",
    "Pick a group, or scroll through them all.", MODULES, MOD_GROUPS) + MOCK_ROY + apps() + photos("From the nursery tray to the field and the market.", [
    ("1530836369250-ef72a3f5cda8", "Hand planting seedlings in a propagation tray"),
    ("1601004890684-d8cbf643f5f2", "A single ripe strawberry"),
    ("1488459716781-31db52582fe9", "Market stall stacked with fresh fruit and vegetables"),
]) + others("royalty.html") + cta("1498408040764-ab6eb772a145", "Close-up of a green wheat field at sunset",
    "See it with your own varieties and nurseries.", "We load a sample of your varieties, licences and tariffs, and follow one order from the nursery to the royalty payment.") + "  </main>\n" + FOOT
write("royalty.html", roy)

# ---------------- IRRIGATION ----------------
irr_app = app("Field records · Today", ["Dashboard", "Records", "Reports", "Stock", "Suppliers", "Harvest", "Crop clinic"], "Records", '''                <div class="app__title"><b>South 2 · Strawberry</b><small>Recorded 06:40</small></div>
                <div class="kpis">
                  <div><small>Water EC</small><b>2.4</b><i class="ok">In range</i></div>
                  <div><small>Moisture</small><b>31%</b><i class="ok">In range</i></div>
                  <div><small>Water pH</small><b>7.9</b><i class="warn">Out of range</i></div>
                </div>
                <table class="tbl">
                  <thead><tr><th>Field</th><th>Recorded by</th><th>Status</th></tr></thead>
                  <tbody>
                    <tr><td>North 3</td><td>Field staff 04</td><td><i class="ok">Complete</i></td></tr>
                    <tr><td>South 2</td><td>Field staff 02</td><td><i class="warn">Flagged</i></td></tr>
                    <tr><td>East 1</td><td>Field staff 07</td><td><i class="warn">Missing</i></td></tr>
                  </tbody>
                </table>
                <div class="alert"><span aria-hidden="true">⚠</span><div><b>South 2 is not safe to harvest yet</b>The pre-harvest interval ends on 25 May.</div></div>''')

IRR_BENEFITS = [
    ("mobile", "Works without signal", "Field staff record readings offline. The app syncs when the signal returns."),
    ("shield", "Mistakes caught early", "Out-of-range, inconsistent and missing values are flagged as they are entered."),
    ("box", "Stock you can trace", "Every receipt, transfer and use of fertiliser and pesticide has a record, down to each field."),
    ("leaf", "Safe to harvest", "Pre-harvest warnings show which treated fields are not ready to pick."),
]

IRR_MODULES = [
 ("field-data", "mobile", "Field data collection app", [
   "An Android app for field staff that works offline and syncs when the signal returns",
   "Daily readings per field: water EC, water pH, maximum, minimum and mean temperature, moisture, soil pH, soil EC and drainage %",
   "Checks values on entry: flags out-of-range readings, inconsistent temperatures and missing values",
   "Staff only see the fields they are allocated to, and the admin sets how far back a reading can be dated",
   "An entry can't be stored twice, and a second reading for the same field and day goes to the admin for review",
   "Data on the phone is encrypted"],
  viz("Daily reading", "South 2", vrow("Water EC · 2.4", "In range", "ok") + vrow("Moisture · 31%", "In range", "ok") + vrow("Water pH · 7.9", "Out of range", "bad") + vrow("Drainage", "Missing", "warn"),
    "Example daily reading with two values in range, one out of range and one missing.")),
 ("dashboard", "chart", "Dashboard &amp; monitoring", [
   "Live overview: submissions today, missing fields, data quality and sync conflicts",
   "Daily submission tracking per field and per field staff member",
   "A data quality summary with the flagged records waiting for review"],
  viz("Today", "12 fields", vrow("Recorded", "10 fields", "ok") + vrow("Missing", "2 fields", "warn") + vrow("Flagged for review", "3 values", "bad"),
    "Example dashboard: ten of twelve fields recorded, two missing and three values flagged.")),
 ("field-reports", "doc", "Reports", [
   "Daily, monthly, per-field and comparison reports",
   "Missing days are highlighted, with averages, highs and lows for each parameter"],
  viz("Water EC", "North 3", bars([72, 75, 70, 0, 82, 76, 80], ["Mon", "Tue", "Wed", "–", "Fri", "Sat", "Sun"], "#4aa7d8") + vrow("Thursday", "Missing day", "warn"),
    "Example weekly chart of water EC with Thursday highlighted as a missing day.")),
 ("corrections", "clip", "Record review &amp; corrections", [
   "The admin corrects a value with a reason, and the old and new values are both kept",
   "Flagged records are marked as reviewed",
   "Duplicate-day conflicts from the phone are applied or discarded"], None),
 ("stock", "box", "Fertiliser &amp; pesticide stock", [
   "One main stockyard, plus stock held at every field",
   "Receipts, transfers (stockyard to field, field to field), returns, usage and stock-count adjustments",
   "Stock can never go negative, and mistakes are voided rather than deleted",
   "A stock card with a running balance, a period statement and low-stock alerts",
   "Products are fertilisers and pesticides, with active ingredient, pre-harvest interval and re-entry interval"],
  viz("Stock card", "Calcium nitrate", vrow("Opening balance", "1,200 kg") + vrow("Receipt", "+ 500 kg") + vrow("Transfer to North 3", "− 300 kg") + '<div class="viz__total"><span>Balance</span><b>1,400 kg</b></div>',
    "Example stock card: 1,200 kilograms, plus a receipt of 500, minus a transfer of 300, leaves 1,400.")),
 ("suppliers", "users", "Supplier management", [
   "Supplier records with contact details, tax ID and currency",
   "Purchase history and spend per supplier",
   "Multi-currency: EUR, USD, INR and others, with a default currency set by the admin",
   "Totals are kept per currency and never mixed"], None),
 ("harvest", "tag", "Harvest recording", [
   "Daily harvest per field, crop and grade, entered on the web or the phone",
   "Crops and varieties are assigned to each field, and the grade list can be configured",
   "Corrections and voids need a reason and are recorded in the audit log",
   "Harvest summary by crop, field, grade and day"],
  viz("Harvest · North 3", "Strawberry", vrow("Grade A", "1,240 kg") + vrow("Grade B", "310 kg") + vrow("Grade C", "90 kg") + '<div class="viz__total"><span>Today</span><b>1,640 kg</b></div>',
    "Example harvest for one field and day: 1,640 kilograms across three grades.")),
 ("clinic", "leaf", "Crop health clinic", [
   "<b>Report:</b> field staff report a disease, pest or deficiency with photos from the phone",
   "<b>Consultation:</b> the agronomist diagnoses from a library of known problems and writes a prescription with product, dose, method, number of sprays and days between them",
   "<b>Pharmacy:</b> treatments are dispensed from the field's own stock, and the storekeeper sees what each field still needs",
   "<b>Monitoring:</b> follow-up visits record progress and photos, then the case is resolved, closed or reopened",
   "<b>Safety:</b> pre-harvest warnings on the web and the phone show which fields are not safe to harvest yet"],
  viz("Case HC-0117", "South 2",
    '<ol class="viz__line"><li><b>Reported</b><small>10 May · 3 photos</small></li><li><b>Prescribed</b><small>11 May · 2 sprays, 7 days apart</small></li><li><b>Dispensed</b><small>11 May · from South 2 stock</small></li><li><b>Follow-up visit</b><small>20 May · improving</small></li></ol>' + vrow("Harvest", "Not safe until 25 May", "bad"),
    "Example health case: reported, prescribed, dispensed and followed up, with harvest not safe until 25 May.")),
 ("roles", "lock", "Users, roles &amp; security", [
   "Five roles: administrator, agronomist, storekeeper, field staff, and dashboard viewer with permissions chosen per person",
   "Each role sees only its own menus and data",
   "A temporary password must be changed at first login",
   "Every change is recorded in the audit log"], None),
 ("administration", "calc", "Administration", [
   "Fields, field staff and allocations",
   "Measurement parameters with their ranges, units and decimals",
   "System settings"], None),
 ("interface", "mobile", "Look &amp; feel", [
   "A modern interface with light and dark themes",
   "Works on desktop and phone screens"], None),
]
IRR_GROUPS = [("signal", "Readings &amp; reports", 4), ("box", "Stock &amp; suppliers", 2), ("leaf", "Harvest &amp; health", 2), ("shield", "Users &amp; settings", 3)]

irr = head("Irrigation, fertilisation & crop health management — AgroSuite",
           "Record daily water and soil readings per field, control fertiliser and pesticide stock, and treat crop health problems from first report to safe harvest.",
           "1586771107445-d3ca888129ff") + header("irrigation.html") + '\n  <main id="main">' + page_hero(
    "1586771107445-d3ca888129ff", "Rows of young crops growing in dark soil", "Irrigation &amp; health",
    "Product 01", "Irrigation, fertilisation and crop health management.",
    "Record water and soil readings in every field, control fertiliser and pesticide stock, and treat crop problems from the first report to a safe harvest.",
    "See the features") + benefits("From the daily reading to a safe harvest.", IRR_BENEFITS) + overview(
    "Daily readings", "Know every field's water and soil, every day.",
    "Field staff record each field once a day. Values are checked as they are entered, so the office sees problems the same day.",
    [("Water and soil:", "EC, pH, moisture, temperature and drainage."), ("Missing fields", "show up on the dashboard."), ("Corrections", "keep both the old and the new value.")],
    irr_app) + modules("Eleven modules, one daily record of every field.",
    "Pick a group, or scroll through them all.", IRR_MODULES, IRR_GROUPS) + MOCK_IRR + photos("Made for the people who work the crop every day.", [
    ("1628352081506-83c43123ed6d", "Farmer spraying a green paddy field"),
    ("1563514227147-6d2ff665a6a0", "Long rows of green crops across rolling fields"),
    ("1416879595882-3373a0480b5b", "Trowel and fresh potting soil"),
]) + others("irrigation.html") + cta("1592982537447-7440770cbfc9", "Dense green crop beside a ripening field",
    "See it with your own fields.", "We set up a sample of your fields, crops and products, and walk your team through a typical day.") + "  </main>\n" + FOOT
write("irrigation.html", irr)

# ---------------- BREEDING ----------------
br_app = app("Breeding · Programme 2026", ["Germplasm", "Crosses", "Pipeline", "Trials", "Analysis", "Plant stock", "Ontology"], "Germplasm", '''                <div class="app__title"><b>Line SB-24-118</b><small>Strawberry · Stage 2</small></div>
                <svg class="tree" viewBox="0 0 320 130" role="img" aria-label="Pedigree of line SB-24-118 with two parents above and two offspring below">
                  <g class="tree__lines"><path class="draw" d="M60 22v16h100v20M260 22v16H160M60 92v-16h100v-18M260 92v-16H160"/></g>
                  <g class="tree__nodes">
                    <rect x="20" y="6" width="80" height="22" rx="6"/><text x="60" y="21">SB-19-04</text>
                    <rect x="220" y="6" width="80" height="22" rx="6"/><text x="260" y="21">SB-20-77</text>
                    <rect class="hl" x="110" y="47" width="100" height="24" rx="6"/><text class="hl" x="160" y="63">SB-24-118</text>
                    <rect x="20" y="88" width="80" height="22" rx="6"/><text x="60" y="103">SB-26-011</text>
                    <rect x="220" y="88" width="80" height="22" rx="6"/><text x="260" y="103">SB-26-034</text>
                  </g>
                </svg>
                <div class="chips"><span class="chip">Yield <b>8.6</b></span><span class="chip">Firmness <b>7.9</b></span><span class="chip">Flavour <b>8.8</b></span><span class="chip">Decision <b>Keep</b></span></div>''')

BR_BENEFITS = [
    ("dna", "One ID for life", "Every line, clone, variety and seedling family keeps a permanent ID, with its names and pedigree."),
    ("mobile", "Score without signal", "Technicians score plots, scan tags and take photos offline, then sync when back in range."),
    ("clip", "Fair comparisons", "Randomised field designs and blind scoring keep opinions out of the data."),
    ("chart", "Decisions on evidence", "Heritability, mixed models and a weighted index show which entries to keep."),
]

def cross_grid():
    # rows = mothers, columns = fathers; filled = planned cross
    on = {(0, 0), (0, 2), (1, 1), (1, 3), (2, 0), (2, 3)}
    out = [f'<text x="{98 + c * 56}" y="12" font-size="10" text-anchor="middle" fill="#5a6a62">{n}</text>' for c, n in enumerate(["SB-19", "SB-20", "SB-22", "SB-23"])]
    for r, n in enumerate(["SB-04", "SB-11", "SB-17"]):
        out.append(f'<text x="0" y="{38 + r * 32}" font-size="10" fill="#5a6a62">{n}</text>')
        for c in range(4):
            hit = (r, c) in on
            out.append(f'<rect class="pop" style="--d:{.2 + (r * 4 + c) * .05:.2f}s" x="{74 + c * 56}" y="{20 + r * 32}" width="48" height="27" rx="7" fill="{"#2f8f4e" if hit else "#fff"}"/>')
    return f'<svg viewBox="0 0 294 114">{"".join(out)}</svg>'

def block_plan():
    # three complete blocks: every entry once per block, two of them checks (C1, C2)
    blocks = [["4", "C1", "2", "6", "1", "C2", "5", "3"], ["C2", "3", "5", "1", "C1", "6", "2", "4"], ["1", "6", "C2", "3", "5", "4", "C1", "2"]]
    out = []
    for r, b in enumerate(blocks):
        for c, e in enumerate(b):
            chk = e.startswith("C"); x, y = c * 37, r * 36
            out.append(f'<g class="pop" style="--d:{.2 + (r * 8 + c) * .03:.2f}s"><rect x="{x}" y="{y}" width="33" height="30" rx="7" fill="{"#0f3d2e" if chk else "#fff"}"/><text x="{x + 16.5}" y="{y + 19}" font-size="11" font-weight="600" text-anchor="middle" fill="{"#9fd36a" if chk else "#13221c"}">{e}</text></g>')
    return f'<svg viewBox="0 0 292 102">{"".join(out)}</svg>'

BR_MODULES = [
 ("germplasm", "dna", "Germplasm &amp; pedigree", [
   "<b>Registry:</b> every line, clone, variety and seedling family gets a permanent ID, names and synonyms, with crop naming rules checked automatically",
   "<b>Pedigree and progeny:</b> see parents, ancestors and offspring, and edit pedigrees for donor material",
   "<b>Bulk import:</b> load existing germplasm from spreadsheets, with checks before anything is saved",
   "<b>Lists:</b> saved sets of material to use as parents or trial entries"],
  viz("SB-24-118", "Strawberry", vrow("Mother", "SB-19-04") + vrow("Father", "SB-20-77") + vrow("Synonym", "Selection 118") + vrow("Naming rule", "Passed", "ok"),
    "Example germplasm record with mother, father, synonym and a passed naming check.")),
 ("crossing", "tree", "Crossing", [
   "<b>Crossing plans:</b> plan crossing blocks as a matrix or as pairs, for each season",
   "<b>Cross tags:</b> print barcoded tags for every planned cross",
   "<b>Pollination and harvest:</b> record dates, success and seed harvested, on the web or in the field app",
   "<b>Generation advance:</b> register the offspring and advance generations in a guided wizard"],
  viz("Crossing plan", "6 crosses", cross_grid(), "Example crossing matrix of three mothers and four fathers with six planned crosses.")),
 ("pipeline", "funnel", "Selection pipeline", [
   "Made for clonal crops",
   "<b>Your own stages:</b> for example Seedlings, Stage 1, Stage 2 and Elite, set for each programme",
   "<b>Stage forms:</b> a checklist per stage with must-pass items, weights, a pass score, photos and notes, with starting templates for each crop",
   "<b>Plant QR tags:</b> scan a plant to open its form and record a keep or discard decision",
   "<b>Promotion:</b> move kept plants on to the next stage in one step"],
  viz("Pipeline", "Strawberry", '<ol class="viz__line"><li><b>Seedlings</b><small>1,200 plants</small></li><li><b>Stage 1</b><small>180 kept</small></li><li><b>Stage 2</b><small>24 kept</small></li><li><b>Elite</b><small>3 kept</small></li></ol>',
    "Example pipeline narrowing from 1,200 seedlings to 180, 24 and finally 3 elite plants.")),
 ("trials", "clip", "Trials &amp; nurseries", [
   "<b>Study set-up:</b> entries, checks, locations, seasons and environments",
   "<b>Field designs:</b> randomised complete blocks, augmented, unreplicated and seedling families, with randomisation",
   "<b>Field maps and plot labels:</b> see and print the layout"],
  viz("Field plan", "3 blocks · 2 checks", block_plan(), "Example randomised plan with three blocks, each holding six entries and two checks.")),
 ("data", "doc", "Data collection", [
   "<b>Observations:</b> a data entry grid that checks every value against the trait's scale",
   "<b>Repeated harvests:</b> traits measured many times are combined automatically",
   "<b>Review:</b> spot outliers and conflicting values, then lock the data when it is approved",
   "<b>Blind scoring:</b> technicians see entry numbers only, and only for the sites they are assigned to"],
  viz("Firmness", "Scale 1–9", vrow("Entry 14 · 7", "Valid", "ok") + vrow("Entry 15 · 42", "Off scale", "bad") + vrow("Entry 16 · 3 and 8", "Conflict", "warn"),
    "Example firmness scores: one valid, one off the scale and one with conflicting values.")),
 ("field-app", "mobile", "Field app for Android &amp; iOS", [
   "<b>Works offline:</b> score plots, take photos and notes, then sync when back in range",
   "<b>In the field:</b> scan plant QR tags, fill in stage forms and record pollinations from cross tags"], None),
 ("analysis", "chart", "Analysis &amp; selection", [
   "<b>Mixed-model analysis:</b> BLUEs, BLUPs and heritability for each trait",
   "<b>Selection index:</b> weighted ranking across traits, with selections saved back to the study"],
  viz("Selection index", "Trial A", vrow("1 · SB-24-118", "128") + vrow("2 · SB-24-073", "121") + vrow("3 · SB-23-210", "117") + '<div class="viz__total"><span>Selected</span><b>3 of 24</b></div>',
    "Example selection index ranking three entries, with three of 24 selected.")),
 ("plant-stock", "box", "Plant stock", [
   "<b>Seed and plant lots:</b> quantities, movements and full history",
   "<b>Propagation and plant health:</b> propagate new lots, track health status and quarantine",
   "<b>Planting from stock:</b> see what a study needs against what is in stock, then take it in one go"],
  viz("Planting from stock", "Trial A", vrow("In stock", "960 plants") + vrow("Trial needs", "720 plants") + '<div class="viz__total"><span>Left after planting</span><b>240</b></div>',
    "Example: 960 plants in stock, 720 needed for a trial, 240 left.")),
 ("ontology", "book", "Traits, methods &amp; scales", [
   "One controlled catalogue of everything you measure",
   "The same trait, method and scale definitions for every study"], None),
 ("workspace", "users", "Administration &amp; customisation", [
   "<b>Workspaces:</b> each breeding company has its own data, users, branding and words",
   "<b>Branding:</b> company name, logo and colour, also printed on labels",
   "<b>Your own terms:</b> rename records everywhere in the app, for example “Trials” instead of “Studies”",
   "<b>Custom fields:</b> on germplasm, studies, lists and crosses",
   "<b>Regional settings:</b> language, time zone, date and number formats",
   "<b>Reference data:</b> programmes, crops, locations and seasons",
   "<b>Users and roles:</b> built-in and custom roles per programme, plus device and sign-in management",
   "<b>Activity log:</b> a full audit trail of who changed what, and when",
   "<b>BrAPI v2:</b> connect standard breeding tools and apps, using personal API tokens"],
  viz("Your workspace", "Settings", vrow("“Studies” shown as", "Trials") + vrow("Language", "English") + vrow("Date format", "31/12/2026") + vrow("Logo on labels", "On", "ok"),
    "Example workspace settings with a renamed record type, language, date format and logo on labels.")),
 ("learning", "play", "Learning &amp; support", [
   "<b>Guided tours:</b> a tour for every module with text and voice, using your workspace's own words, one at a time or as one complete tour",
   "<b>User guide:</b> step-by-step instructions for each module, searchable in the app and printable as a PDF"], None),
]
BR_GROUPS = [("dna", "Crosses &amp; selection", 3), ("clip", "Trials &amp; analysis", 4), ("box", "Stock &amp; traits", 2), ("users", "Workspace &amp; support", 2)]

ADDONS = [
 ("shield", "Pipeline &amp; stage gates", "Go/no-go gate reviews with scorecards and recorded evidence."),
 ("dna", "Advanced breeding", "Backcross programmes towards a recurrent parent, and recurrent selection cycles."),
 ("globe", "Trial networks", "The same trial across many sites and partners, with combined results."),
 ("signal", "Phenomics", "Drone and sensor data per plot, as traits and time series."),
 ("flask", "Genotyping &amp; lab", "Samples, plates, marker panels and lab results linked to germplasm."),
 ("chart", "Analytics Pro", "Multi-environment analysis, stability and G×E across sites and years."),
 ("funnel", "Genomic selection", "Train prediction models and rank untested material by breeding value."),
 ("spark", "AI assistant", "Ask questions about your data in plain language."),
 ("box", "Seed logistics", "Requests and shipments of seed and plants between sites and partners."),
 ("rocket", "Variety portfolio", "From candidate to release: registration, protection and licensing."),
 ("users", "Collaboration", "Tasks, mentions and secure sharing with outside partners."),
 ("lock", "Enterprise Connect", "Single sign-on with your identity provider, and webhooks to your other systems."),
]
def addons():
    c = "\n".join(f'          <li class="addon"><i>{icon(i)}</i><div><h3>{t}</h3><p>{d}</p></div></li>' for i, t, d in ADDONS)
    return f'''
    <section class="section section--tint" id="add-ons">
      <div class="wrap">
        <div class="head"><p class="eyebrow">Add-ons</p><h2>Twelve add-ons for when the programme grows.</h2><p class="sub">Start with the core platform. Each add-on is switched on through your subscription.</p></div>
        <ul class="addons">
{c}
        </ul>
      </div>
    </section>
'''

br = head("Breeding management — AgroSuite",
          "Register germplasm, plan crosses, run and score trials offline, and rank the best material for the next stage.",
          "1523348837708-15d4a09cfac2") + header("breeding.html") + '\n  <main id="main">' + page_hero(
    "1523348837708-15d4a09cfac2", "Seedlings growing in black nursery pots", "Breeding",
    "Product 03", "Breeding management from first cross to elite selection.",
    "Register your germplasm, plan the season's crosses, score trials in the field without signal, and see which entries deserve the next stage.",
    "See the features") + benefits("Better data behind every selection.", BR_BENEFITS) + overview(
    "Line view", "Every line with its parents, offspring and scores.",
    "Open any line, clone or seedling family to see where it came from, what it produced and how it performed.",
    [("Full pedigree:", "parents, ancestors and offspring."), ("Scores", "checked against each trait's scale."), ("Keep or discard,", "recorded at every stage.")],
    br_app) + modules("Eleven modules in every workspace.",
    "Pick a group, or scroll through them all.", BR_MODULES, BR_GROUPS) + addons() + MOCK_BRD + photos("From the lab bench to the trial plot.", [
    ("1582719471384-894fbb16e074", "Scientist working at a microscope in a laboratory"),
    ("1458014854819-1a40aa70211c", "A single green sprout growing from soil"),
    ("1597916829826-02e5bb4a54e0", "Young onion plant being lifted from the soil"),
]) + others("breeding.html") + cta("1500382017468-9049fed747ef", "Golden field at sunset",
    "See breeding management with your own programme.", "We import a sample of your crosses and trial data and show a full selection season.") + "  </main>\n" + FOOT
write("breeding.html", br)

# ---------------- CONTACT ----------------
ct = head("Book a demo — AgroSuite",
          "Book a 30-minute demo of AgroSuite irrigation, plant royalty or breeding management software.",
          "1625246333195-78d9c38ad449") + header("contact.html") + f'''
  <main id="main">
    <section class="hero hero--page hero--short" data-enter>
      <img class="hero__img" src="{img('1625246333195-78d9c38ad449', 2400)}" alt="Rows of young maize plants seen from ground level" fetchpriority="high">
      <div class="hero__shade"></div>
      <div class="wrap hero__in">
        <p class="crumbs"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>Contact</span></p>
        <p class="eyebrow eyebrow--light">Book a demo</p>
        <h1>See AgroSuite with your own crops and varieties.</h1>
        <p class="lead">Tell us which system interests you and we will set up a 30-minute walkthrough with your own data.</p>
      </div>
    </section>

    <section class="section contact" id="contact">
      <div class="wrap split">
        <div class="split__text">
          <p class="eyebrow">What happens next</p>
          <h2>A demo built around your farm or programme.</h2>
          <ul class="next" data-live>
            <li><span>1</span><div><b>We reply within one working day</b><p>To agree a time and learn about your crops, varieties or trials.</p></div></li>
            <li><span>2</span><div><b>We prepare your demo</b><p>Using a sample of your blocks, contracts or breeding data.</p></div></li>
            <li><span>3</span><div><b>We walk your team through it</b><p>30 minutes online, with time for questions.</p></div></li>
          </ul>
          <img class="contact__img" loading="lazy" src="{img('1574943320219-553eb213f72d', 1200)}" alt="Farmers working in a paddy field with a tractor and oxen">
        </div>
        <form class="form" id="demo-form" novalidate>
          <div class="field"><label for="f-name">Full name</label><input id="f-name" name="name" autocomplete="name" required><small class="err" aria-live="polite"></small></div>
          <div class="field"><label for="f-email">Work email</label><input id="f-email" name="email" type="email" autocomplete="email" required><small class="err" aria-live="polite"></small></div>
          <div class="field"><label for="f-org">Company</label><input id="f-org" name="company" autocomplete="organization"></div>
          <div class="field"><label for="f-country">Country</label><input id="f-country" name="country" autocomplete="country-name"></div>
          <fieldset class="field">
            <legend>Systems of interest</legend>
            <label class="check"><input type="checkbox" name="system" value="Irrigation, fertilisation &amp; health"> Irrigation, fertilisation &amp; health</label>
            <label class="check"><input type="checkbox" name="system" value="Plant royalty management"> Plant royalty management</label>
            <label class="check"><input type="checkbox" name="system" value="Breeding management"> Breeding management</label>
          </fieldset>
          <div class="field"><label for="f-msg">What do you grow or breed?</label><textarea id="f-msg" name="message" rows="3"></textarea></div>
          <button class="btn btn--primary btn--full" type="submit"><span class="btn__text">Request a demo</span></button>
          <p class="form__note">Or write to <a href="mailto:hello@agrosuite.example">our sales team</a>.</p>
        </form>
      </div>
    </section>
  </main>
''' + FOOT
write("contact.html", ct)

# ---------------- ABOUT ----------------
ab = head("About us — AgroSuite",
          "AgroSuite builds connected software for the whole life of a plant variety: breeding, licensing and growing.",
          "1620200423727-8127f75d7f53") + header("about.html") + f"""
  <main id="main">
    <section class="hero hero--page" data-enter>
      <img class="hero__img" src="{img('1620200423727-8127f75d7f53', 2400)}" alt="Green crop field stretching to the horizon at dusk" fetchpriority="high">
      <div class="hero__shade"></div>
      <div class="wrap hero__in">
        <p class="crumbs"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>About us</span></p>
        <p class="eyebrow eyebrow--light">About us</p>
        <h1>We build software for the whole life of a plant variety.</h1>
        <p class="lead">From the first cross in a breeding programme, to the licence that puts it in a grower's field, to the water and care it gets every day.</p>
        <div class="hero__actions">
          <a class="btn btn--light" href="contact.html">Talk to our team</a>
          <a class="btn btn--ghost" href="#principles">Read our principles</a>
        </div>
      </div>
    </section>

    <section class="section section--tint">
      <div class="wrap split split--center">
        <div class="split__text">
          <p class="eyebrow">Why we started</p>
          <h2>Agriculture still runs on scattered records.</h2>
          <p class="sub">Breeders keep trial scores in spreadsheets. Variety owners chase royalty declarations by email. Growers note irrigation and sprays in notebooks, then retype them for audits.</p>
          <p class="sub">Each step depends on the one before it, yet the records rarely meet. We set out to connect them: one platform where a variety, its licences and the farms that grow it share the same data.</p>
        </div>
        <div class="split__media">
          <img class="split__img" loading="lazy" src="{img('1594771804886-a933bb2d609b', 1200)}" alt="Tractor baling hay in a summer field">
        </div>
      </div>
    </section>

    <section class="section section--dark">
      <div class="wrap split split--center">
        <div class="split__text">
          <p class="eyebrow eyebrow--light">What changes</p>
          <h2 style="color:#fff">From scattered files to one connected record.</h2>
          <p class="sub" style="color:rgba(255,255,255,.75)">Trial sheets, royalty emails and field notebooks each hold part of the story. AgroSuite brings them into one place, and every system reads from it.</p>
        </div>
        <div class="split__media">
          <div class="connect" data-live role="img" aria-label="Spreadsheets, email threads, paper notebooks and separate apps feed into AgroSuite, which connects breeding, licensing and royalties, and farm and crop health.">
            <svg class="connect__svg" viewBox="0 0 600 360"><path class="c-line draw" d="M180 50 C 222 50, 214 180, 244 180"/><path class="c-flow" style="--d:1.60s" d="M180 50 C 222 50, 214 180, 244 180"/><path class="c-line draw" d="M180 137 C 222 137, 214 180, 244 180"/><path class="c-flow" style="--d:1.95s" d="M180 137 C 222 137, 214 180, 244 180"/><path class="c-line draw" d="M180 224 C 222 224, 214 180, 244 180"/><path class="c-flow" style="--d:2.30s" d="M180 224 C 222 224, 214 180, 244 180"/><path class="c-line draw" d="M180 311 C 222 311, 214 180, 244 180"/><path class="c-flow" style="--d:2.65s" d="M180 311 C 222 311, 214 180, 244 180"/><path class="c-line draw" d="M356 180 C 386 180, 378 82, 420 82"/><path class="c-flow" style="--d:2.00s" d="M356 180 C 386 180, 378 82, 420 82"/><path class="c-line draw" d="M356 180 C 386 180, 378 180, 420 180"/><path class="c-flow" style="--d:2.35s" d="M356 180 C 386 180, 378 180, 420 180"/><path class="c-line draw" d="M356 180 C 386 180, 378 278, 420 278"/><path class="c-flow" style="--d:2.70s" d="M356 180 C 386 180, 378 278, 420 278"/><g class="c-chip" style="--tx:-34px;--ty:-26px;--r:-9deg;--d:0.15s"><rect x="10" y="28" width="170" height="44" rx="12"/><text x="95" y="55">Spreadsheets</text></g><g class="c-chip" style="--tx:26px;--ty:-12px;--r:7deg;--d:0.27s"><rect x="10" y="115" width="170" height="44" rx="12"/><text x="95" y="142">Email threads</text></g><g class="c-chip" style="--tx:-20px;--ty:18px;--r:6deg;--d:0.39s"><rect x="10" y="202" width="170" height="44" rx="12"/><text x="95" y="229">Paper notebooks</text></g><g class="c-chip" style="--tx:30px;--ty:24px;--r:-8deg;--d:0.51s"><rect x="10" y="289" width="170" height="44" rx="12"/><text x="95" y="316">Separate apps</text></g><g class="c-hub"><circle class="c-ring" cx="300" cy="180" r="74"/><circle cx="300" cy="180" r="58"/><text class="c-hub1" x="300" y="177">AgroSuite</text><text class="c-hub2" x="300" y="197">one record</text></g><g class="c-out pop" style="--d:1.30s"><rect x="420" y="58" width="170" height="48" rx="14"/><text x="505" y="87">Breeding</text></g><g class="c-out pop" style="--d:1.45s"><rect x="420" y="156" width="170" height="48" rx="14"/><text x="505" y="185">Licensing &amp; royalties</text></g><g class="c-out pop" style="--d:1.60s"><rect x="420" y="254" width="170" height="48" rx="14"/><text x="505" y="283">Farm &amp; crop health</text></g></svg>
          </div>
        </div>
      </div>
    </section>
""" + features("Our principles", "What guides every product we build.", [
    ("leaf", "Field first", "Our apps are designed for gloves, sunlight and weak signal. If it doesn't work in the field, it isn't finished."),
    ("tree", "One record", "A variety, a grower or a block is entered once and shared by every system, so nothing is typed twice."),
    ("coins", "Fair and transparent", "Royalties are calculated from the contract, in the open, so variety owners and growers see the same numbers."),
    ("shield", "Your data stays yours", "Customers own their data. They can export it at any time, and we never sell it."),
    ("users", "Built with users", "New features start with growers, breeders and licensing teams, and are tested with them before release."),
    ("signal", "Global by design", "Multiple languages, currencies and units, for programmes and growers that work across borders."),
]).replace('id="features"', 'id="principles"') + photos("The farms, nurseries and programmes we build for.", [
    ("1560493676-04071c5f467b", "Rows of young crops running toward the hills"),
    ("1527847263472-aa5338d178b8", "Tractor working a field at sunset"),
    ("1591857177580-dc82b9ac4e1e", "Raised vegetable beds in a green garden"),
]) + f"""
    <section class="section">
      <div class="wrap">
        <div class="head">
          <p class="eyebrow">What we make</p>
          <h2>Three systems, built to work alone or together.</h2>
        </div>
        <div class="cards3">
{pcard("irrigation.html")}
{pcard("royalty.html", "1464965911861-746a04b4bca6")}
{pcard("breeding.html", "1523348837708-15d4a09cfac2")}
        </div>
      </div>
    </section>
""" + cta("1444858291040-58f756a3bdd6", "Red barn beside a green meadow and autumn trees",
    "Talk to the team behind AgroSuite.", "Tell us about your farm, nursery or breeding programme, and we will show you how the systems fit.") + "  </main>\n" + FOOT
write("about.html", ab)

print("built")
