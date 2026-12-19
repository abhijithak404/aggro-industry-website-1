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
          <p class="footer__line">Software for growers, plant licensors and breeders.</p>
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
 "irrigation.html": ("1515150144380-bca9f1650ed9", "Water spraying over young leafy crops", "01", "Irrigation, fertigation &amp; health management", "Schedule water and nutrients by block, read soil and climate sensors, and log scouting and spray records in one place."),
 "royalty.html": ("1601004890684-d8cbf643f5f2", "A single ripe strawberry", "02", "Plant royalty management", "Track licensed varieties, growers and plant counts, then calculate and invoice royalties per contract and per season."),
 "breeding.html": ("1530836369250-ef72a3f5cda8", "Hand planting seedlings in a propagation tray", "03", "Breeding management", "Plan crosses, record pedigrees, score selections in trials and move the best lines toward commercial release."),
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

def farm_map():
    cols = ["#2f8f4e", "#2f8f4e", "#4aa7d8", "#2f8f4e", "#e0a33b", "#2f8f4e", "#4aa7d8", "#2f8f4e", "#2f8f4e", "#c8553d", "#2f8f4e", "#4aa7d8"]
    names = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "C1", "C2", "C3", "C4"]
    out = ['<rect width="300" height="150" rx="10" fill="#e4ecd9"/><path d="M0 104 C80 92 140 120 300 96" stroke="#b8d2e6" stroke-width="7" fill="none"/>']
    for i, (c, n) in enumerate(zip(cols, names)):
        x = 14 + (i % 4) * 70; y = 12 + (i // 4) * 44
        if y > 90: y += 14
        out.append(f'<g class="pop" style="--d:{.25 + i * .06:.2f}s"><rect x="{x}" y="{y}" width="62" height="34" rx="6" fill="{c}" opacity=".85"/><text x="{x + 31}" y="{y + 21}" font-size="11" font-weight="600" text-anchor="middle" fill="#fff">{n}</text></g>')
    return f'<svg viewBox="0 0 300 166" preserveAspectRatio="xMidYMid meet">{"".join(out)}</svg>'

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
  "Managers plan and report on the desktop. Field teams record water, sprays and trial scores on their phones, even without signal.",
  laptop(["Overview", "Irrigation", "Crop health", "Royalties", "Breeding", "Reports"], "Overview", "Good morning", "Overview across all three systems", "Season 2026",
    [("Blocks irrigated today", "24 / 26", "On plan", 0), ("Declarations received", "38 / 42", "4 due", 1), ("Trial plots scored", "1,120", "+86 this week", 0), ("Open health alerts", "3", "Check B4", 1)],
    '<h5>Water applied this week <small>m³ per day</small></h5>' + bars([62, 70, 58, 81, 76, 88, 66], ["M", "T", "W", "T", "F", "S", "S"]),
    '<h5>Today <small>3 teams</small></h5>' + lst([("b", "Irrigate B4 · Valve 3", "06:00"), ("w", "Scout C2 for aphids", "09:00"), ("", "Score Trial A, row 12", "10:30"), ("", "Invoice Grower 0142", "14:00")])),
  phone('<div class="p-head"><b>Today</b><small>Field app</small></div>'
        f'<div class="p-photo"><img loading="lazy" src="{img("1586771107445-d3ca888129ff", 500)}" alt=""></div>'
        '<div class="p-card"><b>Irrigate block B4</b><small>Valve 3 · 18 min · 06:00</small></div>'
        '<div class="p-card"><b>Scout block C2</b><small>Aphid check · 09:00</small></div>'
        '<div class="p-card"><b>Score Trial A</b><small>Row 12 · 24 plots left</small></div>'
        '<div class="p-btn">Start next task</div>'))

MOCK_IRR = mock("section--dark mock--dark", "On desktop and in the field", "Plan from the office, record from the block.",
  "The farm map shows every block's status at a glance. In the field, the team logs scouting and sprays on their phones.",
  laptop(["Farm map", "Irrigation", "Fertigation", "Scouting", "Spray log", "Sensors", "Reports"], "Farm map", "North farm · 12 blocks", "Status by block, updated every 15 minutes", "Today",
    [("Soil moisture avg", "33%", "In range", 0), ("Water today", "412 m³", "−6% vs plan", 0), ("EC avg", "2.3", "On target", 0), ("Alerts", "2", "B1, C2", 1)],
    '<h5>Blocks <small>moisture status</small></h5>' + farm_map(),
    '<h5>Alerts &amp; tasks <small>today</small></h5>' + lst([("r", "C2 · aphids above threshold", "Spray"), ("w", "B1 · moisture low", "Irrigate"), ("b", "A3 · fertigation F2", "11:30"), ("", "B4 · PHI clear", "Pick ok")])),
  phone('<div class="p-head"><b>New scouting record</b><small>C2</small></div>'
        f'<div class="p-photo"><img loading="lazy" src="{img("1592982537447-7440770cbfc9", 500)}" alt=""></div>'
        '<div class="p-field"><label>Pest or disease</label><div>Aphids <span>▾</span></div></div>'
        '<div class="p-field"><label>Severity</label><div class="p-seg"><span>Low</span><span class="on">Medium</span><span>High</span></div></div>'
        '<div class="p-field"><label>Location</label><div>Row 8–14 <span>📍</span></div></div>'
        '<div class="p-btn">Save record</div>'))

MOCK_ROY = mock("section--dark mock--dark", "On desktop and in the grower portal", "Royalties in the office, declarations from every grower.",
  "The licensing team follows royalties by variety and territory. Growers and nurseries declare their plants from their own phone.",
  laptop(["Dashboard", "Varieties", "Contracts", "Licensees", "Declarations", "Invoices", "Reports"], "Dashboard", "Season 2026 royalties", "All territories · all varieties", "EUR",
    [("Invoiced", "€ 486k", "+12% vs 2025", 0), ("Paid", "€ 391k", "80% of invoiced", 0), ("Declarations", "38 / 42", "4 due", 1), ("Licensees", "42", "6 territories", 0)],
    '<h5>Royalties by variety <small>€ thousands</small></h5>' + hbars([("Strawberry SB-7", 92, "€ 168k"), ("Blueberry BL-3", 64, "€ 117k"), ("Strawberry SB-9", 48, "€ 88k"), ("Raspberry RS-2", 36, "€ 66k"), ("Blackberry BK-1", 26, "€ 47k")]),
    '<h5>Latest invoices <small>this week</small></h5>' + lst([("", "Grower 0142 · SB-7", "Paid"), ("", "Grower 0217 · BL-3", "Paid"), ("w", "Nursery 0031 · RS-2", "Sent"), ("r", "Grower 0388 · SB-9", "Overdue")])),
  phone('<div class="p-head"><b>Declare plants</b><small>2026</small></div>'
        f'<div class="p-photo"><img loading="lazy" src="{img("1464965911861-746a04b4bca6", 500)}" alt=""></div>'
        '<div class="p-field"><label>Variety</label><div>Strawberry SB-7 <span>▾</span></div></div>'
        '<div class="p-field"><label>Plants planted</label><div>120,000</div></div>'
        '<div class="p-field"><label>Planting date</label><div>12 Mar 2026</div></div>'
        '<div class="p-btn">Submit declaration</div>'))

MOCK_BRD = mock("section--dark mock--dark", "On desktop and in the trial field", "Compare lines on screen, score plots in the field.",
  "Breeders see every plot of a trial as a heatmap and pick the lines to advance. Scorers rate traits plot by plot on a phone.",
  laptop(["Programmes", "Crosses", "Seedlings", "Trials", "Selections", "Pedigree", "Releases"], "Trials", "Trial A · Strawberry 2026", "72 plots · 3 reps · scored 18 May", "Site North",
    [("Plots scored", "72 / 72", "Complete", 0), ("Lines in trial", "24", "3 reps each", 0), ("Top yield", "8.6", "SB-24-118", 0), ("To review", "5", "Stage 3", 1)],
    '<h5>Overall score by plot <small>darker = higher</small></h5>' + heatmap(),
    '<h5>Top lines <small>avg score</small></h5>' + lst([("", "SB-24-118", "8.6"), ("", "SB-24-073", "8.3"), ("", "SB-23-210", "8.1"), ("w", "SB-24-009", "7.4")])),
  phone('<div class="p-head"><b>Plot A-12-3</b><small>SB-24-118</small></div>'
        f'<div class="p-photo"><img loading="lazy" src="{img("1530836369250-ef72a3f5cda8", 500)}" alt=""></div>'
        '<div class="p-card">'
        '<div class="p-rate"><span>Yield</span><i><s class="on"></s><s class="on"></s><s class="on"></s><s class="on"></s><s></s></i></div>'
        '<div class="p-rate"><span>Firmness</span><i><s class="on"></s><s class="on"></s><s class="on"></s><s></s><s></s></i></div>'
        '<div class="p-rate"><span>Flavour</span><i><s class="on"></s><s class="on"></s><s class="on"></s><s class="on"></s><s class="on"></s></i></div>'
        '<div class="p-rate"><span>Disease</span><i><s class="on"></s><s class="on"></s><s class="on"></s><s class="on"></s><s></s></i></div>'
        '</div>'
        '<div class="p-field"><label>Note</label><div>Large, glossy fruit</div></div>'
        '<div class="p-btn">Save &amp; next plot</div>'))

# Home: one tab per product, each showing that product's laptop + phone screens
def home_tabs():
    # Scroll-driven: the section pins while scrolling and steps through the four mockups.
    items = [("irr", "Irrigation &amp; health", "Farm map, valves and scouting", "irrigation.html", "See irrigation &amp; health", PARTS[1]),
             ("roy", "Plant royalties", "Royalties and grower declarations", "royalty.html", "See plant royalties", PARTS[2]),
             ("brd", "Breeding", "Trials, pedigrees and plot scoring", "breeding.html", "See breeding management", PARTS[3]),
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
home = head("AgroSuite — Farm management software for growers, licensors and breeders",
            "Three connected systems for agriculture: irrigation, fertigation and crop health; plant royalty management; and breeding management.",
            "1495107334309-fcf20504a5ab") + header("index.html") + f'''
  <main id="main">
    <section class="hero" data-enter>
      <img class="hero__img" src="{img('1495107334309-fcf20504a5ab', 2400)}" alt="Green crop field at sunrise under a tree canopy" fetchpriority="high">
      <div class="hero__shade"></div>
      <div class="wrap hero__in">
        <p class="eyebrow eyebrow--light">Software for open field, greenhouse and nursery</p>
        <h1>Farm management software for growers, plant licensors and breeders.</h1>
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
        <ul><li>Irrigation scheduling</li><li>Fertigation recipes</li><li>Soil &amp; climate sensors</li><li>Crop scouting</li><li>Spray records</li><li>Variety register</li><li>Licence contracts</li><li>Royalty invoicing</li><li>Cross planning</li><li>Pedigree tracking</li><li>Trial scoring</li></ul>
        <ul aria-hidden="true"><li>Irrigation scheduling</li><li>Fertigation recipes</li><li>Soil &amp; climate sensors</li><li>Crop scouting</li><li>Spray records</li><li>Variety register</li><li>Licence contracts</li><li>Royalty invoicing</li><li>Cross planning</li><li>Pedigree tracking</li><li>Trial scoring</li></ul>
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
            <li><b>Open API</b> for sensors, ERP and accounting.</li>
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
          <figure class="pc"><img loading="lazy" src="{img('1530507629858-e4977d30e9e0', 800)}" alt="Woman harvesting leafy greens in a field"><div class="pc__t"><h3>Growers &amp; farms</h3><p>Irrigation, fertigation and spray records.</p></div></figure>
          <figure class="pc"><img loading="lazy" src="{img('1589923188900-85dae523342b', 800)}" alt="Grower planting young plants through mulch film"><div class="pc__t"><h3>Nurseries</h3><p>Plant counts, licences and declarations.</p></div></figure>
          <figure class="pc"><img loading="lazy" src="{img('1622383563227-04401ab4e5ea', 800)}" alt="Gloved hands holding a young plant with its soil"><div class="pc__t"><h3>Breeders</h3><p>Crosses, pedigrees and trial scores.</p></div></figure>
          <figure class="pc"><img loading="lazy" src="{img('1605000797499-95a51c5269ae', 800)}" alt="Team of workers carrying crates across a field"><div class="pc__t"><h3>Cooperatives</h3><p>Many members, one shared view.</p></div></figure>
        </div>
      </div>
    </section>
{cta("1625246333195-78d9c38ad449", "Rows of young maize plants seen from ground level", "See the systems with your own crops and varieties.", "A 30-minute walkthrough set up with your crops, varieties or trial data.")}
  </main>
''' + FOOT
write("index.html", home)

# ---------------- IRRIGATION ----------------
irr_app = app("Farm view · Today", ["Overview", "Blocks", "Irrigation", "Fertigation", "Scouting", "Spray log", "Reports"], "Irrigation", '''                <div class="app__title"><b>Block B4 · Tomato</b><small>Crop stage: flowering</small></div>
                <div class="kpis">
                  <div><small>Soil moisture</small><b>31%</b><i class="ok">In range</i></div>
                  <div><small>EC</small><b>2.4</b><i class="ok">Target 2.2–2.6</i></div>
                  <div><small>pH</small><b>6.9</b><i class="warn">Above 6.5</i></div>
                </div>
                <div class="sched">
                  <div class="sched__row"><span>06:00</span><div class="bar" style="--w:42%"></div><em>Valve 3 · 18 min</em></div>
                  <div class="sched__row"><span>11:30</span><div class="bar bar--n" style="--w:64%"></div><em>Recipe F2 · 26 min</em></div>
                  <div class="sched__row"><span>16:00</span><div class="bar" style="--w:30%"></div><em>Valve 3 · 12 min</em></div>
                </div>
                <div class="alert"><span aria-hidden="true">⚠</span><div><b>pH above target in B4</b>Check acid dosing before the 11:30 fertigation.</div></div>''')

irr = head("Irrigation, fertigation & crop health management — AgroSuite",
           "Schedule irrigation and fertigation by block, read soil and climate sensors, and keep scouting and spray records for audits.",
           "1586771107445-d3ca888129ff") + header("irrigation.html") + '\n  <main id="main">' + page_hero(
    "1586771107445-d3ca888129ff", "Rows of young crops growing in dark soil", "Irrigation &amp; health",
    "Product 01", "Irrigation, fertigation and crop health management.",
    "Give every block the water and nutrients it needs, and keep a full record of scouting and sprays for audits and buyers.",
    "See the features") + overview(
    "Daily view", "Every block on the farm, on one screen.",
    "Growers see what each block needs today, the valves run to plan, and the team is warned the moment a reading leaves its range.",
    [("Plan by block,", "valve and crop stage."), ("Live readings", "from soil, water and climate sensors."), ("Warnings", "before a problem reaches the crop.")],
    irr_app) + features("Features", "Everything the farm team needs to water, feed and protect the crop.", [
    ("drop", "Irrigation scheduling", "Plan runs by block, valve and crop stage. Adjust automatically for soil moisture and the weather forecast."),
    ("flask", "Fertigation recipes", "Set EC and pH targets per crop stage, build tank mixes and keep a log of every batch applied."),
    ("signal", "Sensors &amp; weather", "Bring in soil-moisture probes, flow meters and weather stations through the open API."),
    ("leaf", "Scouting &amp; crop health", "Record pests, disease and plant condition on a phone in the field, with photos and map pins."),
    ("shield", "Spray &amp; PHI compliance", "Log every spray with product, dose and operator. Pre-harvest intervals are checked before picking."),
    ("bell", "Alerts &amp; reports", "Get warned when moisture, EC or pH leave their range, and export records for audits and buyers."),
]) + MOCK_IRR + photos("Made for the people who work the crop every day.", [
    ("1628352081506-83c43123ed6d", "Farmer spraying a green paddy field"),
    ("1563514227147-6d2ff665a6a0", "Long rows of green crops across rolling fields"),
    ("1416879595882-3373a0480b5b", "Trowel and fresh potting soil"),
]) + steps("From field map to daily routine in three steps.", [
    ("Map your farm", "Add blocks, crops, valves and sensors. Import field boundaries or draw them on the map."),
    ("Plan the season", "Set irrigation programmes and fertigation recipes for each crop stage."),
    ("Run and record", "The team follows the daily plan in the field app. Every action is logged for audits."),
]) + others("irrigation.html") + cta("1592982537447-7440770cbfc9", "Dense green crop beside a ripening field",
    "See irrigation and crop health with your own blocks.", "We set up a demo farm with your crops and walk your team through a typical day.") + "  </main>\n" + FOOT
write("irrigation.html", irr)

# ---------------- ROYALTY ----------------
roy_app = app("Royalties · Season 2026", ["Dashboard", "Varieties", "Contracts", "Licensees", "Declarations", "Invoices", "Reports"], "Declarations", '''                <div class="app__title"><b>Declarations · Season 2026</b><small>Strawberry, blueberry, raspberry</small></div>
                <div class="chips"><span class="chip"><b>42</b> licensees</span><span class="chip"><b>9</b> varieties</span><span class="chip"><b>6</b> territories</span></div>
                <table class="tbl">
                  <thead><tr><th>Licensee</th><th>Variety</th><th>Plants</th><th>Status</th></tr></thead>
                  <tbody>
                    <tr><td>Grower 0142</td><td>Strawberry SB-7</td><td>120,000</td><td><i class="ok">Invoiced</i></td></tr>
                    <tr><td>Grower 0217</td><td>Blueberry BL-3</td><td>18,500</td><td><i class="ok">Paid</i></td></tr>
                    <tr><td>Nursery 0031</td><td>Raspberry RS-2</td><td>64,000</td><td><i class="warn">Declared</i></td></tr>
                    <tr><td>Grower 0388</td><td>Strawberry SB-9</td><td>45,000</td><td><i class="warn">Due</i></td></tr>
                  </tbody>
                </table>
                <div class="alert alert--ok"><span aria-hidden="true">✓</span><div><b>Invoices ready</b>12 declarations checked against contract rates.</div></div>''')

roy = head("Plant royalty management — AgroSuite",
           "Manage licensed plant varieties, grower contracts and declarations, and calculate and invoice royalties per season.",
           "1464965911861-746a04b4bca6") + header("royalty.html") + '\n  <main id="main">' + page_hero(
    "1464965911861-746a04b4bca6", "Freshly harvested strawberries", "Plant royalties",
    "Product 02", "Plant royalty management for licensed varieties.",
    "For breeders, nurseries and variety owners who license plants to growers in many countries. Every plant counted, every royalty invoiced.",
    "See the features") + overview(
    "Season view", "Contracts, declarations and invoices in one place.",
    "See which licensees have declared, what each owes under their contract, and which invoices are paid, for every variety and territory.",
    [("One register", "of varieties, licences and territories."), ("Online declarations", "from growers and nurseries."), ("Invoices", "calculated from each contract's rates.")],
    roy_app, rev=True) + features("Features", "Everything a variety owner needs to license plants and collect royalties.", [
    ("book", "Variety register", "Keep each variety's protection status, trade names, territories and the documents that go with it."),
    ("doc", "Licence contracts", "Record rates per plant, hectare or tonne, minimums, terms and renewal dates for every licensee."),
    ("users", "Grower portal", "Licensees declare plants, hectares or production online, so nothing arrives as a spreadsheet."),
    ("calc", "Royalty calculation", "Royalties are worked out from each contract's rules, per season, variety and territory."),
    ("coins", "Invoicing &amp; currencies", "Issue invoices in each licensee's currency and follow payment status to the end of the season."),
    ("chart", "Audit &amp; reports", "Compare declarations with nursery sales and past seasons, and export reports for owners and partners."),
]) + MOCK_ROY + photos("From the nursery to the grower's field and the market.", [
    ("1488459716781-31db52582fe9", "Market stall stacked with fresh fruit and vegetables"),
    ("1559181567-c3190ca9959b", "Two red cherries on a teal background"),
    ("1471193945509-9ad0617afabf", "Leeks and carrots on display at a market"),
]) + steps("From a new variety to paid royalties in three steps.", [
    ("Register varieties and contracts", "Add each variety, its territories and the licence terms agreed with every grower or nursery."),
    ("Collect declarations", "Licensees declare their plants or production in the portal at the times set in their contract."),
    ("Calculate and invoice", "Royalties are calculated, invoices issued and payments followed until the season closes."),
]) + others("royalty.html") + cta("1498408040764-ab6eb772a145", "Close-up of a green wheat field at sunset",
    "See royalty management with your own varieties.", "We load a sample of your varieties and contracts and show a full season, from declaration to invoice.") + "  </main>\n" + FOOT
write("royalty.html", roy)

# ---------------- BREEDING ----------------
br_app = app("Breeding · Programme 2026", ["Programmes", "Crosses", "Seedlings", "Pedigree", "Trials", "Selections", "Releases"], "Pedigree", '''                <div class="app__title"><b>Line SB-24-118</b><small>Strawberry · Selection stage 3</small></div>
                <svg class="tree" viewBox="0 0 320 130" role="img" aria-label="Pedigree tree with two parents and two trial results">
                  <g class="tree__lines"><path class="draw" d="M60 22v16h100v20M260 22v16H160M60 92v-16h100v-18M260 92v-16H160"/></g>
                  <g class="tree__nodes">
                    <rect x="20" y="6" width="80" height="22" rx="6"/><text x="60" y="21">SB-19-04</text>
                    <rect x="220" y="6" width="80" height="22" rx="6"/><text x="260" y="21">SB-20-77</text>
                    <rect class="hl" x="110" y="47" width="100" height="24" rx="6"/><text class="hl" x="160" y="63">SB-24-118</text>
                    <rect x="20" y="88" width="80" height="22" rx="6"/><text x="60" y="103">Trial A · 8.4</text>
                    <rect x="220" y="88" width="80" height="22" rx="6"/><text x="260" y="103">Trial C · 7.9</text>
                  </g>
                </svg>
                <div class="chips"><span class="chip">Yield <b>8.6</b></span><span class="chip">Firmness <b>7.9</b></span><span class="chip">Flavour <b>8.8</b></span><span class="chip">Disease <b>R</b></span></div>''')

br = head("Breeding management — AgroSuite",
          "Plan crosses, track pedigrees, score field trials and move the best plant lines toward commercial release.",
          "1523348837708-15d4a09cfac2") + header("breeding.html") + '\n  <main id="main">' + page_hero(
    "1523348837708-15d4a09cfac2", "Seedlings growing in black nursery pots", "Breeding",
    "Product 03", "Breeding management from first cross to new variety.",
    "Breeders plan the season's crosses, follow every seedling through selection, and compare lines across trial sites.",
    "See the features") + overview(
    "Line view", "Every line with its parents, scores and next step.",
    "Open any seedling or selection to see where it came from, how it scored at each trial site, and what stage of the pipeline it has reached.",
    [("Full pedigree", "back through every ancestor."), ("Trial scores", "from every site and season."), ("Selection stage", "and the decision behind it.")],
    br_app) + features("Features", "Everything a breeding programme needs, from the glasshouse to the trial field.", [
    ("dna", "Cross planning", "Choose parent lines against breeding targets and keep a log of pollinations and seed harvested."),
    ("tree", "Pedigree tracking", "Trace every seedling and selection back through its parents and grandparents."),
    ("tag", "Labels &amp; IDs", "Give every seedling, plot and sample its own ID and print barcode labels for the field."),
    ("clip", "Trial design &amp; scoring", "Lay out trials across sites and score traits on a phone or tablet, offline when needed."),
    ("funnel", "Selection pipeline", "Move lines through each selection stage, with scores and notes for every decision."),
    ("rocket", "Release to licensing", "Send a released variety straight into the royalty system, ready for its first licences."),
]) + MOCK_BRD + photos("From the lab bench to the trial plot.", [
    ("1582719471384-894fbb16e074", "Scientist working at a microscope in a laboratory"),
    ("1458014854819-1a40aa70211c", "A single green sprout growing from soil"),
    ("1597916829826-02e5bb4a54e0", "Young onion plant being lifted from the soil"),
]) + steps("From the first cross to a released variety in three steps.", [
    ("Plan the crosses", "Choose parents against your targets and record every pollination and seed lot."),
    ("Score the trials", "Plant seedlings and selections across sites and score them in the field app."),
    ("Select and release", "Advance the best lines stage by stage and release the winner to licensing."),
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
            <label class="check"><input type="checkbox" name="system" value="Irrigation, fertigation &amp; health"> Irrigation, fertigation &amp; health</label>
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
